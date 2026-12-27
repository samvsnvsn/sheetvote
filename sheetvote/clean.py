"""A second opinion about traces that already exist (GrowPatch, hand-made, any tifxyz).

New tracings are started on the given trace, they vote about it, and the trace is cut where the evidence says that it
changes the sheet.  No vertex is moved: only for the vote, a copy of the trace is laid on the prediction (hand-made and
GrowPatch traces often run a few voxels beside it).  Tall traces are looked at in bands of slices, which overlap by the
longest link, and cut once at the end.
"""
from __future__ import annotations

import json
import os
import time

import numpy as np

from . import cut, tifxyz, tracer
from .atlas import starts_needed, trace_many, widen
from .fields import THIN, UNKNOWN, Fields
from .parallel import forked
from .scrolls import Scroll
from .surface import load_surface
from .volume import Volume
from .votes import LINKS, STEP, Voters, normals

MARGIN = 200                                                     # voxels read around the trace
ROUNDS = 6                                                       # of tracings at most
LAY = 3.0                                                        # voxels, how far the copy may be moved
BAND = 3072                                                      # slices looked at together
OVERLAP = max(max(map(abs, link)) for link in LINKS) * STEP * tracer.NODE + 24   # so that every link is whole in one band
_NOW = {}                                                        # what the forked workers see


def near(nets, counts):
    """Start places on the prediction under these nets (at most 4 voxels off), where few tracings lie so far."""
    x, n, few = [], [], []
    for net, count in zip(nets, counts):
        ok = np.isfinite(net[..., 0])
        x.append(net[ok].astype("f8"))
        n.append(normals(net)[ok].astype("f8"))
        few.append(1.0 / (1 + widen(count, ok.shape)[ok]) ** 2)
    x, n, chance = np.concatenate(x), np.concatenate(n), np.cumsum(np.concatenate(few))
    lift = np.array(sorted(range(-4, 5), key=abs))

    def places(surface, random):
        for _ in range(400):
            i = np.minimum(np.searchsorted(chance, random.random(64) * chance[-1]), len(x) - 1)
            q = np.rint(x[i, None] + lift[None, :, None] * n[i, None]).astype(int)
            ok = ((q > 34) & (q < surface.shape - 34)).all(-1)
            ok[ok] = surface.at(*q[ok].T) > 0
            hit = np.flatnonzero(ok.any(1))[:12]
            if len(hit):
                return q[hit, ok[hit].argmax(1)]
        return None

    return places


def band_of(net, low, high):
    """The rows and columns of a net that reach into slices low .. high (steps that all grids share), None if none do
    or if they are too few to say which way the sheet faces."""
    with np.errstate(invalid="ignore"):
        inside = (net[..., 0] >= low) & (net[..., 0] < high)
    if not inside.any():
        return None
    step = np.lcm(STEP, THIN)
    window = tuple(slice(int(k.min()) // step * step, int(k.max()) + 1) for k in np.nonzero(inside))
    if min(inside[window].shape) < 2:
        return None
    return window, np.where(inside[window][..., None], net[window], np.nan)


def _look(i):
    votes = _NOW["table"].ask(_NOW["nets"][i])
    return i, votes, _NOW["fields"] and _NOW["fields"].climbs(_NOW["nets"][i].astype("f8") + _NOW["origin"])


def _cut(i):
    votes, climbs = _NOW["evidence"][i]
    return cut.pieces(votes, climbs, cut.Evidence(), _NOW["strictness"], tracings=1 if climbs else 3)


def look_at(nets, scroll: Scroll, volume: Volume, tracings, jobs):
    """Trace anew around these nets and ask.  -> [(votes, climbs or None)], number of tracings"""
    c = volume.chunk
    x = np.concatenate([net[np.isfinite(net[..., 0])][::5] for net in nets])
    sides = (np.array(list(np.ndindex(3, 3, 3))) - 1) * MARGIN
    chunks = np.unique(np.concatenate([np.unique((x + side) // c, axis=0) for side in sides]), axis=0).astype(int)
    chunks = chunks[((chunks >= 0) & (chunks < -(-volume.shape // c))).all(1)]
    surface = load_surface(volume, chunks, jobs)
    fields = None
    if scroll.fields:
        fields = Fields(scroll.fields, scroll.fields_level, scroll.fields_matrix, scroll.fields_scale).load(surface.origin, surface.origin + surface.shape)
    nets = [tracer.settle(surface.bits, np.zeros(3), net - surface.origin, LAY).astype("f4") for net in nets]
    area = sum(int(np.isfinite(net[..., 0]).sum()) for net in nets) * (tracer.NODE * scroll.um * 1e-4) ** 2
    voters, table, counts = [], None, [np.zeros(net[::STEP, ::STEP].shape[:2], int) for net in nets]
    for turn in range(ROUNDS):                                   # until every place has enough tracings
        voters += trace_many(surface, starts_needed(area, tracings, scroll.um), turn + 1, jobs, near(nets, counts))
        if voters:
            table = Voters(voters)
            _NOW.update(table=table, nets=nets, fields=None, origin=surface.origin)
            with forked(jobs) as pool:
                for i, votes, _ in pool.imap_unordered(_look, range(len(nets))):
                    counts[i] = votes["count"]
        if np.median(np.concatenate([n[np.isfinite(net[::STEP, ::STEP, 0])] for n, net in zip(counts, nets)])) >= tracings:
            break
    if not voters:
        return None, 0
    _NOW.update(fields=fields)
    out = [None] * len(nets)
    with forked(jobs) as pool:
        for i, votes, climbs in pool.imap_unordered(_look, range(len(nets))):
            out[i] = votes, climbs
    return out, len(voters)


def cuts_between(piece):
    """Places where two neighbouring looked-at places belong to different pieces."""
    out = np.zeros(piece.shape, bool)
    for a, b in ((np.s_[:-1], np.s_[1:]), (np.s_[:, :-1], np.s_[:, 1:])):
        out[a] |= (piece[a] != piece[b]) & (piece[a] >= 0) & (piece[b] >= 0)
    return out


def clean(folders, scroll: Scroll, out, *, level=0, tracings=5.0, strictness=2.0, jobs=30, least_cm2=0.0, say=print):
    """tifxyz folders -> OUT/NAME_pNN (one tifxyz folder per piece), OUT/NAME.report.json, OUT/NAME.cuts.json (points for VC3D)

    ``level`` = level of the scan whose voxels the traces are in (0 = the full scan)
    """
    begin, factor = time.time(), 2.0 ** (scroll.level - level)   # voxels of the trace in one voxel of the prediction
    if len({os.path.basename(os.path.normpath(folder)) for folder in folders}) < len(folders):
        raise SystemExit("two of the traces have the same name, so their pieces would overwrite each other")
    traces = []
    for folder in folders:
        net, meta = tifxyz.read_tifxyz(folder)
        spacing = 1.0 / float(np.ravel(meta["scale"])[0])
        traces.append((os.path.basename(os.path.normpath(folder)), net, spacing, tifxyz.resample(net / factor, tracer.NODE * factor / spacing)))
    volume = Volume(scroll.surface, 0)
    nets = [net for *_, net in traces]
    heights = np.concatenate([net[..., 0][np.isfinite(net[..., 0])] for net in nets])
    if len(heights) == 0:
        raise SystemExit("the traces are empty")
    if any((np.nanmax(net, (0, 1)) > volume.shape).any() for net in nets if np.isfinite(net).any()):
        raise SystemExit(f"the trace lies outside the scan {scroll.volume} ({volume.shape.tolist()} voxels at level {scroll.level}); see --level")
    seen = []                                                    # votes and climbs of every net, filled band by band
    for net in nets:
        ok = np.isfinite(net[::STEP, ::STEP, 0])
        empty = lambda kind, value=0: {link: np.full(ok.shape, value, kind) for link in LINKS}
        seen.append((dict(ok=ok, yes=empty("i2"), no=empty("i2"), count=np.zeros(ok.shape, "i2")), empty("u1", UNKNOWN) if scroll.fields else None))
    edges = np.linspace(heights.min(), heights.max() + 1, max(1, int(np.ceil(np.ptp(heights) / BAND))) + 1)
    total = 0
    for low, high in zip(edges[:-1], edges[1:]):
        parts = {i: part for i, net in enumerate(nets) if (part := band_of(net, low - OVERLAP, high + OVERLAP))}
        if not parts:                                            # nothing between two traces far apart
            continue
        answers, count = look_at([part for _, part in parts.values()], scroll, volume, tracings, jobs)
        total += count
        for (i, (window, part)), (votes, climbs) in zip(parts.items(), answers or []):
            z = part[::STEP, ::STEP, 0]
            with np.errstate(invalid="ignore"):
                own = (z >= low) & (z < high)                    # a link belongs to the band of its first end
            window = tuple(slice(s.start // STEP, s.start // STEP + n) for s, n in zip(window, own.shape))
            pairs = [(seen[i][0]["count"], votes["count"])]
            for link in LINKS:
                pairs += [(seen[i][0][k][link], votes[k][link]) for k in ("yes", "no")]
                if climbs:
                    pairs.append((seen[i][1][link], climbs[link]))
            for whole, piece in pairs:
                whole[window][own] = piece[own]
        say(f"slices {low:.0f} to {high:.0f}: {len(parts)} traces, {count} new tracings, {time.time() - begin:.0f} s")
    if not total:
        raise SystemExit("no tracing could be made here: is the trace in the voxels of the full scan (see --level)?")
    _NOW.update(evidence=seen, strictness=strictness)
    with forked(min(jobs, len(nets))) as pool:
        cuts = pool.map(_cut, range(len(nets)), 1)
    os.makedirs(out, exist_ok=True)
    for (name, net, spacing, nodes), (votes, _), piece in zip(traces, seen, cuts):
        ok, count = np.isfinite(net[..., 0]), votes["count"]
        i, j = (np.rint(np.arange(n) * spacing / (tracer.NODE * factor * STEP)).astype(int) for n in ok.shape)
        inside = np.ix_(np.minimum(i, piece.shape[0] - 1), np.minimum(j, piece.shape[1] - 1))
        number, place_votes = np.where(ok, piece[inside], -1), count[inside]
        cm2 = lambda mask: float(mask.sum()) * (spacing * scroll.um / factor * 1e-4) ** 2
        report = dict(trace=name, scroll=scroll.name, volume=scroll.volume, area_cm2=round(cm2(ok), 3), confirmed_cm2=round(cm2(number >= 0), 3),
                      tracings_per_place=float(np.median(count[np.isfinite(nodes[::STEP, ::STEP, 0])])), strictness=strictness, pieces=[])
        for k in range(piece.max() + 1):
            mask = number == k
            if mask.sum() < 4 or cm2(mask) < least_cm2:
                continue
            part = tuple(slice(int(k.min()), int(k.max()) + 1) for k in np.nonzero(mask))
            files = tifxyz.tifxyz_files(np.where(mask[part][..., None], net[part], np.nan), spacing=spacing, um=scroll.um / factor,
                                        votes=np.minimum(place_votes[part], 255), volume=scroll.volume, uuid=f"{name}_p{k:02d}",
                                        source="sheetvote clean", cut_from=name, first_row_column=[s.start for s in part])
            tifxyz.write_tifxyz(out, f"{name}_p{k:02d}", files)
            report["pieces"].append(dict(name=f"{name}_p{k:02d}", area_cm2=round(cm2(mask), 3)))
        border = cuts_between(number)
        points = {str(n + 1): {"p": [round(float(v), 1) for v in p[::-1]]} for n, p in enumerate(net[border][:: max(1, int(border.sum()) // 500)])}
        with open(os.path.join(out, f"{name}.cuts.json"), "w", encoding="utf-8") as file:
            json.dump({"vc_pointcollections_json_version": "1", "collections": {"1": {"name": f"{name} cuts", "points": points}}}, file)
        with open(os.path.join(out, f"{name}.report.json"), "w", encoding="utf-8") as file:
            json.dump(report, file, indent=1)
        say(f"{name}: {report['area_cm2']:.2f} cm2, {report['confirmed_cm2']:.2f} cm2 confirmed in {len(report['pieces'])} pieces")
