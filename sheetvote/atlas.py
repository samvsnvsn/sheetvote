"""A whole scroll, slab after slab: many independent tracings, two kinds of evidence, confirmed patches without repeats.

    prediction -> tracings from random starts -> votes + climbs -> cut -> the biggest piece first, later ones only
    where nothing lies yet -> one npz file per slab
"""
from __future__ import annotations

import os
import threading
import time

import numba as nb
import numpy as np
from scipy.ndimage import gaussian_filter, label

from . import cut, tifxyz, tracer
from .facing import turned
from .fields import Fields
from .parallel import forked, shared_zeros
from .scrolls import Scroll
from .surface import Surface, Walls, load_surface
from .volume import Volume
from .votes import STEP, Voters, ends, normals

COVER = 16                                                       # voxels, side of the cells that count tracings
LEAST = 600                                                      # nodes, smallest patch kept (about 0.08 cm2)
_NOW = {}                                                        # what the forked workers see


# ---- tracing

def anywhere(surface: Surface, random):
    """A few random voxels of the prediction."""
    margin = 34
    if (surface.shape <= 2 * margin).any():
        return None
    for _ in range(400):
        q = np.stack([random.integers(margin, n - margin, 512) for n in surface.shape], -1)
        q = q[surface.at(*q.T) > 0][:12]
        if len(q):
            return q
    return None


def start(surface: Surface, cover, random, places=anywhere, reach=14, tries=60):
    """A place on the prediction with a clear direction; of the offered ones that with the fewest tracings so far.

    -> centre, direction across the sheet, direction along the axis (None if there is no such place)
    """
    for _ in range(tries):
        q = places(surface, random)
        if q is None:
            return None
        c = q[int(cover[tuple((q // COVER).T)].argmin())]
        x0 = c[2] - reach
        box = surface.bits[c[0] - reach:c[0] + reach + 1, c[1] - reach:c[1] + reach + 1, x0 // 8:(c[2] + reach) // 8 + 1]
        box = np.unpackbits(box, axis=2)[:, :, x0 % 8:x0 % 8 + 2 * reach + 1].astype("f4")
        if not 0.03 < box.mean() < 0.6:
            continue
        slope = np.stack(np.gradient(gaussian_filter(box, 1.5)))[:, 3:-3, 3:-3, 3:-3].reshape(3, -1)
        value, vector = np.linalg.eigh(slope @ slope.T)
        if value[2] < 3 * value[1]:                              # folded or torn: no clear direction
            continue
        across = vector[:, 2]
        up = np.array([1.0, 0, 0]) - across[0] * across
        if np.linalg.norm(up) < 0.2:
            continue
        return c.astype(float), across, up / np.linalg.norm(up)
    return None


def _trace(i):
    surface, cover = _NOW["surface"], _NOW["cover"]
    begin = start(surface, cover, np.random.default_rng([_NOW["seed"], i]), _NOW["places"])
    if begin is None:
        return None
    try:
        net, _ = tracer.grow(surface.bits, tracer.seed_net(*begin))
    except Exception:                                            # a start on a crumb: nothing to grow
        return None
    ok = np.isfinite(net[..., 0])
    if ok.sum() < 1500:
        return None
    cell = np.unique((net[::2, ::2][ok[::2, ::2]] // COVER).astype(int), axis=0)
    cell = cell[((cell >= 0) & (cell < cover.shape)).all(1)]
    cover[tuple(cell.T)] = np.minimum(cover[tuple(cell.T)], 250) + 1
    return net.astype("f4")


def trace_many(surface: Surface, count: int, seed: int, jobs: int, places=anywhere):
    """Independent tracings from ``count`` starts, spread over the places with few tracings."""
    _NOW.update(surface=surface, cover=shared_zeros(surface.shape // COVER + 2), seed=seed, places=places)
    with forked(jobs) as pool:
        return [net for net in pool.imap_unordered(_trace, range(count), 4) if net is not None]


def starts_needed(area_cm2: float, tracings: float, um: float) -> int:
    """Starts for about this many tracings on every place (a tracing covers about 3 cm2; many cover less)."""
    return max(40, int(tracings * 1.7 * area_cm2 / 3.0 / (um / 9.362) ** 2))


# ---- evidence and cut

def agreement(votes):
    """Share of YES among all votes about links of 108 voxels at every looked-at place."""
    yes = np.zeros(votes["ok"].shape, "f4")
    asked = np.zeros_like(yes)
    for link, y in votes["yes"].items():
        if max(map(abs, link)) != 3:
            continue
        for side, other in (ends(link), ends(link)[::-1]):
            yes[side] += y[ends(link)[0]]
            asked[side] += (y + votes["no"][link])[ends(link)[0]]
    return np.where(asked > 0, yes / np.maximum(asked, 1), 0).astype("f4")


def _ask(i):
    net, voters = _NOW["nets"][i], _NOW["voters"]
    votes = voters.ask(net, i if voters.nets is _NOW["nets"] else -1)
    fields = _NOW["fields"]
    climbs = None if fields is None else fields.climbs(net.astype("f8") + _NOW["shift"])
    tracings = 3 if fields is None else 1                        # without the sheet normals the votes stand alone
    cuts = [cut.pieces(votes, climbs, _NOW["evidence"], s, tracings=tracings).astype("i4") for s in _NOW["strictness"]]
    return i, cuts, votes["count"], agreement(votes)


def judge_all(nets, voters, fields, shift, strictness, jobs):
    """-> for every net: pieces for every strictness, tracings on a place, agreement

    A net that is itself a voter has the number of that voter, so it does not vote about itself.
    """
    _NOW.update(nets=nets, voters=voters, fields=fields, shift=np.asarray(shift, float), strictness=strictness, evidence=cut.Evidence())
    out = [None] * len(nets)
    with forked(jobs) as pool:
        for i, *rest in pool.imap_unordered(_ask, range(len(nets)), 4):
            out[i] = rest
    _NOW.clear()                                                 # gives the memory back: the surface of a slab can take 16 GB
    return out


# ---- choosing: every place of a sheet only once

@nb.njit(cache=True)
def _covered(x, n, kept, head, following, cells):
    """Does an already chosen patch lie on this place (closer than 4 voxels across, 12 along the sheet)?"""
    out = np.zeros(len(x), np.bool_)
    for i in range(len(x)):
        c0, c1, c2 = int(x[i, 0] // 24), int(x[i, 1] // 24), int(x[i, 2] // 24)
        for a in range(max(0, c0 - 1), min(cells[0], c0 + 2)):
            for b in range(max(0, c1 - 1), min(cells[1], c1 + 2)):
                for c in range(max(0, c2 - 1), min(cells[2], c2 + 2)):
                    k = head[(a * cells[1] + b) * cells[2] + c]
                    while k >= 0 and not out[i]:
                        d0, d1, d2 = kept[k, 0] - x[i, 0], kept[k, 1] - x[i, 1], kept[k, 2] - x[i, 2]
                        h = d0 * n[i, 0] + d1 * n[i, 1] + d2 * n[i, 2]
                        if abs(h) < 4 and d0 * d0 + d1 * d1 + d2 * d2 - h * h < 150:
                            out[i] = True
                        k = following[k]
    return out


@nb.njit(cache=True)
def _keep(x, first, kept, head, following, cells):
    for i in range(len(x)):
        k = first + i
        kept[k] = x[i]
        c = (int(x[i, 0] // 24) * cells[1] + int(x[i, 1] // 24)) * cells[2] + int(x[i, 2] // 24)
        following[k] = head[c]
        head[c] = k


def widen(places, shape):
    """From the looked-at places back to all nodes."""
    return np.repeat(np.repeat(places, STEP, 0), STEP, 1)[: shape[0], : shape[1]]


def choose(nets, cuts, box, z_low, z_high, least=LEAST, overlap=False):
    """-> [(net number, mask of nodes, share that is new)], only nodes with z in z_low .. z_high

    ``overlap``: every piece as it is, also where another one lies already
    """
    all_pieces = [(int(c), i, m) for i, q in enumerate(cuts) for m, c in enumerate(np.bincount(q[q >= 0]))]
    all_pieces.sort(reverse=True)
    cells = np.asarray(box) // 24 + 2
    head = np.full(int(np.prod(cells)), -1, np.int64)
    size = sum(p[0] for p in all_pieces) * STEP ** 2 * 2 + 10
    kept, following, first, normal, out = np.zeros((size, 3), "f4"), np.zeros(size, np.int64), 0, {}, []
    for count, i, m in all_pieces:
        if count * STEP ** 2 < least:
            break
        net = nets[i]
        z = net[::STEP, ::STEP, 0]
        q = (cuts[i] == m) & (z >= z_low) & (z < z_high)
        if q.sum() * STEP ** 2 < least:
            continue
        if i not in normal:
            normal[i] = normals(net)[::STEP, ::STEP]
        old = np.zeros(q.shape, bool)
        old[q] = _covered(net[::STEP, ::STEP][q].astype("f8"), normal[i][q].astype("f8"), kept, head, following, cells)
        new = q & ~old
        if not overlap and new.sum() < 0.7 * q.sum():            # mostly known already: only the new part, in whole pieces
            part, _ = label(new)
            q = np.isin(part, 1 + np.flatnonzero(np.bincount(part.ravel())[1:] * STEP ** 2 >= least))
            if not q.any():
                continue
        ok = np.isfinite(net[..., 0])
        x = net[widen(q, ok.shape) & ok]
        _keep(x, first, kept, head, following, cells)
        first += len(x)
        part, parts = label(q)
        for t in range(1, parts + 1):
            f = part == t
            if f.sum() * STEP ** 2 >= least:
                out.append((i, widen(f, ok.shape) & ok, float(new[f].mean())))
    return out


def cut_out(net, mask, votes, agree, shift):
    """One chosen piece on the spacing of the dataset (20 voxels), None if nothing is left."""
    r, c = np.nonzero(mask)
    s = slice(r.min(), r.max() + 1), slice(c.min(), c.max() + 1)
    step = tifxyz.SPACING / tracer.NODE
    out = tifxyz.resample(np.where(mask[..., None], net + shift, np.nan)[s], step)
    ok = np.isfinite(out[..., 0])
    if ok.sum() < 60:
        return None
    i, j = (np.rint(np.arange(n) * step).astype(int) for n in ok.shape)
    look = lambda grid: widen(grid, mask.shape)[s][np.ix_(i, j)]
    return out, look(votes), look(agree)


# ---- one slab

def make_slab(scroll: Scroll, folder: str, row: int, *, rows=16, tracings=5.0, strictness=(2.0,), jobs=30, overlap=False, say=print):
    """Chunk rows ``row`` .. ``row + rows`` of a scroll -> FOLDER/SCROLL_zNNNNN_sX.npz (.._sX_all.npz with ``overlap``) for every strictness."""
    begin, volume = time.time(), Volume(scroll.surface, 0)
    c, last = volume.chunk, -(-int(volume.shape[0]) // volume.chunk)
    names = [os.path.join(folder, f"{scroll.name}_z{row * c:05d}_s{s:g}{'_all' * overlap}.npz") for s in strictness]
    if all(map(os.path.exists, names)):
        return names
    os.makedirs(folder, exist_ok=True)
    surface = load_surface(volume, volume.stored(range(max(0, row - 1), min(last, row + rows + 1))), jobs)
    cm = scroll.um * 1e-4
    area = 0.0 if surface is None else surface.voxels / 8.0 * cm ** 2   # the prediction is about 8 voxels thick
    if area < 2:
        say(f"{scroll.name} z {row * c}: nothing here")
        for name in names:
            tifxyz.pack(name, [], {})
        return names
    fields = None
    if scroll.fields:
        fields = Fields(scroll.fields, scroll.fields_level, scroll.fields_matrix, scroll.fields_scale)
        reading = threading.Thread(target=fields.load, args=(surface.origin, surface.origin + surface.shape))
        reading.start()                                          # while the tracer works
    loaded, count = time.time(), starts_needed(area, tracings, scroll.um)
    nets = trace_many(surface, count, row + 1, jobs)
    traced = time.time()
    if fields:
        reading.join()
        if fields.data is None:
            raise RuntimeError("the sheet normals could not be read")
    judged = judge_all(nets, Voters(nets), fields, surface.origin, strictness, jobs)
    node = (tracer.NODE * cm) ** 2
    raw = sum(int(np.isfinite(net[..., 0]).sum()) for net in nets) * node
    say(f"{scroll.name} z {row * c} of {int(volume.shape[0])}: read {loaded - begin:.0f} s, {len(nets)} tracings from "
        f"{count} starts ({raw:.0f} cm2) {traced - loaded:.0f} s, evidence {time.time() - traced:.0f} s")
    walls = Walls(scroll, surface.origin, surface.origin + surface.shape) if scroll.scan else None
    z = row * c - surface.origin[0], min((row + rows) * c, int(volume.shape[0])) - surface.origin[0]
    for k, name in enumerate(names):
        cuts = [j[0][k] for j in judged]
        chosen = choose(nets, cuts, surface.shape, *z, overlap=overlap)
        patches, unique = [], 0.0
        for i, mask, new in chosen:
            piece = cut_out(nets[i], mask, judged[i][1], judged[i][2], surface.origin)
            if piece and not (walls and walls.has(piece[0])):
                patches.append((*piece, new))
                unique += float(mask.sum()) * new * node
        patches = turned(patches, Volume(scroll.scan, scroll.level) if scroll.scan else None, scroll.top_down)
        confirmed = sum(int((q >= 0).sum()) for q in cuts) * STEP ** 2 * node / raw
        meta = dict(scroll=scroll.name, volume=scroll.volume, level=scroll.level, um=scroll.um, spacing=tifxyz.SPACING,
                    z=[row * c, int(z[1] + surface.origin[0])], starts=count, tracings=len(nets), raw_cm2=round(raw, 1),
                    confirmed_share=round(confirmed, 3), unique_cm2=round(unique, 1), strictness=strictness[k])
        tifxyz.pack(name + ".part.npz", patches, meta)
        os.replace(name + ".part.npz", name)
        say(f"   strictness {strictness[k]:g}: {confirmed:.0%} confirmed, {len(patches)} patches, {unique:.0f} cm2 without repeats")
    return names
