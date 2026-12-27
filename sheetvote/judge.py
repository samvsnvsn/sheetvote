"""Two independent judges: papyrus fibres traced by hand, and sheets traced by hand.

A fibre stays inside one sheet.  While it runs over a patch of that sheet, its height over the patch stays the same;
if the patch climbs to the next sheet, the height changes by a whole sheet (13 to 20 voxels).  Heights wave by 5 to 8
voxels with a period of about a millimetre, so they are averaged over 200 voxels first.  Two places of one unbroken run
are counted as lying on different sheets when their mean heights differ by more than 9 voxels.

A hand-made sheet is a second trace of the same papyrus.  Where a patch lies on it (closer than 4 voxels), every other
place of the patch that the hand-made sheet also reaches should lie on it too; it is on another sheet when it is more
than 6 voxels away.  This judge is only as good as the hand-made sheets, so judge them by each other as well.  Any other
set of traces will do, for example ATLAS-15k.
"""
from __future__ import annotations

import glob
import json
import os

import numpy as np
from scipy.ndimage import uniform_filter1d
from scipy.spatial import cKDTree

from . import scrolls, tifxyz
from .parallel import forked
from .votes import Voters, normals

STEP = 8.0                                                       # voxels between two points of a fibre
LIMIT = 9.0                                                      # voxels of height: another sheet
DISTANCE = np.array([200, 400, 800, 1600, 3200])                 # classes of distance along the fibre, voxels
_NOW = {}


def read_fibres(folder, factor):
    """vc3d_fiber json files -> points (z y x, sorted by z), number of the fibre, index along it"""
    points, name, index = [], [], []
    for k, path in enumerate(sorted(glob.glob(os.path.join(folder, "*.json")))):
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
        if data.get("type") != "vc3d_fiber" or len(data["line_points"]) < 2:
            continue
        line = np.array(data["line_points"], "f8")[:, ::-1] / factor
        length = np.r_[0, np.cumsum(np.linalg.norm(np.diff(line, axis=0), axis=1))]
        keep = np.r_[True, np.diff(length) > 0]
        at = np.arange(0, length[-1], STEP)
        points.append(np.stack([np.interp(at, length[keep], line[keep, a]) for a in range(3)], 1))
        name.append(np.full(len(at), k))
        index.append(np.arange(len(at)))
    if not points:
        raise SystemExit(f"no vc3d_fiber files in {folder}")
    points, name, index = map(np.concatenate, (points, name, index))
    order = np.argsort(points[:, 0], kind="stable")
    return points[order], name[order], index[order]


def judge_net(net, spacing, fibres):
    """-> length of fibre on the net (voxels), pairs on the same sheet per distance, pairs on different sheets"""
    points, name, index = fibres
    same, other = np.zeros(len(DISTANCE) - 1), np.zeros(len(DISTANCE) - 1)
    ok = np.isfinite(net[..., 0])
    if ok.sum() < 9 or min(ok.shape) < 2:
        return 0.0, same, other
    low, high = np.nanmin(net, (0, 1)) - 24, np.nanmax(net, (0, 1)) + 24
    a, b = np.searchsorted(points[:, 0], [low[0], high[0]])
    k = a + np.flatnonzero(((points[a:b, 1:] > low[1:]) & (points[a:b, 1:] < high[1:])).all(1))
    if len(k) < 50:
        return 0.0, same, other
    net = tifxyz.resample(net, STEP / spacing)
    ok = np.isfinite(net[..., 0])
    if ok.sum() < 9:
        return 0.0, same, other
    q, n = net[ok].astype("f8"), normals(net)[ok].astype("f8")
    distance, j = cKDTree(q).query(points[k], distance_upper_bound=26)
    near = np.isfinite(distance)
    k, j = k[near], j[near]
    d = points[k] - q[j]
    h = (d * n[j]).sum(1)
    over = np.sqrt(np.maximum((d * d).sum(1) - h * h, 0)) < 9    # over the net, not beside its rim
    k, h, on = k[over], h[over], 0
    for f in np.unique(name[k]):
        t = np.flatnonzero(name[k] == f)
        t = t[np.argsort(index[k[t]])]
        for run in np.split(t, np.flatnonzero(np.diff(index[k[t]]) > 3) + 1):
            if len(run) < 50:                                    # 400 voxels
                continue
            on += len(run)
            mean = uniform_filter1d(h[run], 25, mode="nearest")[12:-12:3]
            at = index[k[run]][12:-12:3] * STEP
            i, j = np.triu_indices(len(mean), 1)
            apart, jump = np.abs(at[i] - at[j]), np.abs(mean[i] - mean[j]) > LIMIT
            same += np.histogram(apart[~jump], DISTANCE)[0]
            other += np.histogram(apart[jump], DISTANCE)[0]
    return on * STEP, same, other


def read_sheets(folder, factor, low, high, spacing=7.0):
    """tifxyz folders of hand-made sheets -> their nodes inside the box, about 7 voxels apart"""
    sheets = []
    for meta in sorted(glob.glob(os.path.join(folder, "**", "meta.json"), recursive=True)):
        net = tifxyz.read_tifxyz(os.path.dirname(meta))[0] / factor
        ok = np.isfinite(net[..., 0])
        inside = ok & ((np.where(ok[..., None], net, -1e9) > low - 30) & (np.where(ok[..., None], net, 1e9) < high + 30)).all(-1)
        if inside.sum() < 50:
            continue
        r, c = np.nonzero(inside)
        net = net[max(0, r.min() - 1):r.max() + 2, max(0, c.min() - 1):c.max() + 2]
        step = np.nanmedian(np.linalg.norm(np.diff(net, axis=1), axis=-1))
        net = tifxyz.resample(net, spacing / step) if step > spacing else net[::max(1, int(spacing / step)), ::max(1, int(spacing / step))]
        if np.isfinite(net[..., 0]).sum() >= 50:
            sheets.append(net)
    if not sheets:
        raise SystemExit(f"no hand-made sheet of {folder} reaches these patches")
    return sheets


def judge_on_sheets(net, sheets: Voters, own=-1, most=1200):
    """-> places of the patch that lie on a hand-made sheet, share of pairs of places on different sheets

    Two places count once, however many hand-made sheets know them.  ``own`` = number of the sheet the patch was cut
    from, when hand-made sheets are judged by each other.
    """
    step = max(1, int(np.ceil(np.sqrt(np.isfinite(net[..., 0]).sum() / most))))
    ok = np.isfinite(net[::step, ::step, 0])
    if ok.sum() < 12 or min(net.shape[:2]) < 2:
        return 0.0, np.nan
    state, _ = sheets.status(net[::step, ::step][ok].astype("f8"), normals(net)[::step, ::step][ok].astype("f8"), own, 400)
    on, off = (state == 1).astype("f4"), (state == 2).astype("f4")
    known = float(on.any(0).sum()) if len(on) else 0.0
    if known < 6:
        return 0.0, np.nan
    other = on.T @ off
    other = (other + other.T) > 0
    same = (on.T @ on > 0) & ~other
    np.fill_diagonal(same, False)
    return known * step ** 2, other.sum() / max(other.sum() + same.sum(), 1)


def _one(i):
    net, spacing = _NOW["nets"][i]
    return float(np.isfinite(net[..., 0]).sum()) * spacing ** 2, *judge_net(net, spacing, _NOW["fibres"])


def _one_on_sheets(i):
    net, spacing = _NOW["nets"][i]
    on, wrong = judge_on_sheets(net, _NOW["sheets"])
    return float(np.isfinite(net[..., 0]).sum()) * spacing ** 2, on * spacing ** 2, wrong


def read_patches(path, level, um):
    """A file of the atlas (which knows its level and voxel size) or a folder of tifxyz patches; ``level`` and ``um`` None = as scrolls.json has them for the scan that the patches name
    -> [(net in voxels of that level, spacing)], level, um"""
    if not os.path.isdir(path):
        patches, meta = tifxyz.unpack(path)
        return [(net, meta["spacing"]) for net, *_ in patches], meta.get("level"), meta.get("um")      # a file without patches says nothing
    nets, scans = [], {d["volume"]: d for d in scrolls.known().values()}
    for meta in sorted(glob.glob(os.path.join(path, "*", "meta.json"))):
        net, head = tifxyz.read_tifxyz(os.path.dirname(meta))
        scan = scans.get(head.get("volume"), dict(level=2, um=9.6))
        level, um = scan["level"] if level is None else level, um or scan["um"]
        nets.append((net / 2 ** level, 1.0 / float(np.ravel(head["scale"])[0]) / 2 ** level))
    return nets, level, um


def report(paths, fibre_folder, sheet_folder, level, um, jobs, say=print):
    fibres = {}
    for path in paths:
        nets, at, voxel = read_patches(path, level, um)
        cm = voxel * 1e-4
        name = os.path.basename(os.path.normpath(path))
        if not nets:
            say(f"{name}: no patches")
            continue
        _NOW.update(nets=nets)
        if fibre_folder:
            if at not in fibres:
                fibres[at] = read_fibres(fibre_folder, 2 ** at)
            _NOW.update(fibres=fibres[at])
            with forked(jobs) as pool:
                rows = list(pool.imap_unordered(_one, range(len(nets)), 32))
            same, other = sum(r[2] for r in rows), sum(r[3] for r in rows)
            say(f"{name}: {len(nets)} patches, {sum(r[0] for r in rows) * cm ** 2:.0f} cm2, {sum(r[1] for r in rows) * cm:.0f} cm of fibre on them")
            for k in range(len(same)):
                pairs = same[k] + other[k]
                if pairs:
                    say(f"   {DISTANCE[k] * cm * 10:4.1f} to {DISTANCE[k + 1] * cm * 10:4.1f} mm apart: {other[k] / pairs:6.2%} on different sheets ({pairs:.0f} pairs)")
        if sheet_folder:
            points = np.concatenate([net[np.isfinite(net[..., 0])][::7] for net, _ in nets])
            sheets = read_sheets(sheet_folder, 2 ** at, points.min(0), points.max(0))
            _NOW.update(sheets=Voters(sheets))
            with forked(jobs) as pool:
                rows = np.array(list(pool.imap_unordered(_one_on_sheets, range(len(nets)), 32)))
            known = np.isfinite(rows[:, 2])
            wrong = (rows[known, 1] * rows[known, 2]).sum() / max(rows[known, 1].sum(), 1e-9)
            say(f"{name}: {len(nets)} patches, {rows[:, 0].sum() * cm ** 2:.0f} cm2, {rows[known, 1].sum() * cm ** 2:.0f} cm2 of them on {len(sheets)} hand-made sheets: {wrong:.2%} of the pairs on different sheets")
