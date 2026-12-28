"""Surfaces of somebody else beside our patches in a window for villa's spiral fitter, for example the team's automatic fibre strips.

    sheetvote spiral PHercParis4 --z 9900 10900 --windings --out WINDOW
    python bench/add_strips.py WINDOW STRIPS

STRIPS = a folder of tifxyz folders in the voxels of our patches: https://dl.ash2txt.org/datasets/spiral_datasets/PHercParis4/fiber_strips/101526/
unpacked (29 GB).  This makes the input WKF of docs/SPIRAL.md.  The strips take the winding numbers of the window and are cut where
these change.  A strip that runs up the scroll lies on the back of the papyrus: it is moved 4 voxels inwards, on to the face that the
fit aims at.  Then the largest pieces go into the window until the fit draws one of them as often as one of ours: it draws a patch
with a chance that grows with the root of its area.  The told windings stay those between our patches.
"""
import argparse
import collections
import json
import shutil
from pathlib import Path

import numpy as np
import tifffile

from sheetvote import tifxyz
from sheetvote.links import polar
from sheetvote.parallel import forked, usable_cores
from sheetvote.spiral import cut_by_count, link
from sheetvote.votes import normals

THIN = 4                                                         # the strips have a vertex every 4 to 5 voxels, our patches every 20
UPRIGHT, INWARDS = 0.8, 4.0                                      # villa's own numbers for fibres: how much of the long axis runs up the scroll; voxels from the back to the front
_NOW = {}


def thin(folder):
    """A strip that reaches into the window, with every fourth vertex.  -> was it one?"""
    corners = json.loads((folder / "meta.json").read_text())["bbox"]
    if corners[1][2] < _NOW["low"] or corners[0][2] >= _NOW["high"]:
        return False
    net, meta = tifxyz.read_tifxyz(folder)
    if (folder / "mask.tif").exists():
        mask = tifffile.imread(folder / "mask.tif")
        net[(mask[..., 0] if mask.ndim == 3 else mask)[:net.shape[0], :net.shape[1]] == 0] = np.nan
    net = net[::THIN, ::THIN]
    if np.isfinite(net[..., 0]).sum() < 12:
        return False
    tifxyz.write_tifxyz(_NOW["out"], folder.name, tifxyz.tifxyz_files(net, spacing=THIN / meta["scale"][0], um=_NOW["um"]))
    return True


def spread(piece):
    points = tifxyz.read_tifxyz(piece)[0]
    points = points[np.isfinite(points[..., 0])]
    return piece, len(points), points.sum(0), points.T @ points


def forward(piece):
    """Moves an upright piece from the back to the front of the papyrus."""
    net, meta = tifxyz.read_tifxyz(piece)
    n, ok = normals(net).astype(float), np.isfinite(net[..., 0])
    n = np.where(np.isfinite(n), n, np.nanmean(n, (0, 1)))
    n = (n / np.linalg.norm(n, axis=-1, keepdims=True))[ok]
    radius = lambda points: polar(_NOW["middle"], points)[1]
    outward = np.sign(np.median(radius(net[ok] + INWARDS * n) - radius(net[ok] - INWARDS * n)))
    net[ok] -= outward * INWARDS * n
    tifxyz.write_tifxyz(piece.parent, piece.name, tifxyz.tifxyz_files(net, spacing=1 / meta["scale"][0], um=_NOW["um"], uuid=piece.name, spiral_patch_erode_cells=0))


def area(piece):
    """voxels2 of the squares inside the window"""
    net = tifxyz.read_tifxyz(piece)[0]
    a, b, c, d = net[:-1, :-1], net[:-1, 1:], net[1:, :-1], net[1:, 1:]
    ok = np.isfinite(a + b + c + d).all(-1) & (a[..., 0] >= _NOW["low"]) & (a[..., 0] < _NOW["high"])
    return piece, float(np.linalg.norm(np.cross(b - a, c - a)[ok], axis=-1).sum())


def add(window, strips, um=9.6, jobs=8):
    window = Path(window)
    low, high = json.loads((window / "request.json").read_text())["z"]
    ours, work = sorted((window / "pieces/patches").iterdir()), window / "strips"
    if not (window / "overrides.json").exists() or any(p.name.startswith("strip_") for p in ours):
        raise SystemExit(f"{window} is not ready, or has its strips already")
    shutil.rmtree(work, ignore_errors=True)                      # of a run that was stopped
    (work / "patches").mkdir(parents=True)
    link(window / "whole/windings", work / "windings")
    shutil.copy(window / "whole/axis.json", work)
    _NOW.update(low=low, high=high, um=um, middle=work / "axis.json", out=str(work / "patches"))
    with forked(jobs) as pool:
        inside = sum(pool.imap_unordered(thin, sorted(p.parent for p in Path(strips).rglob("meta.json")), 64))
    print(f"{inside} strips reach into the window", flush=True)
    cut_by_count(work, work / "cut", um, jobs)
    pieces = sorted((work / "cut/patches").iterdir())
    shape = collections.defaultdict(lambda: [0, 0, 0])           # of a whole strip: number, sum and products of the points of all its pieces
    strip = lambda piece: piece.name.rsplit("_", 1)[0]
    with forked(jobs) as pool:
        for piece, *part in pool.imap_unordered(spread, pieces, 64):
            shape[strip(piece)] = [x + y for x, y in zip(shape[strip(piece)], part)]
    long_axis = {name: np.linalg.eigh(products / n - np.outer(s, s) / n ** 2)[1][:, 2] for name, (n, s, products) in shape.items()}
    upright = [piece for piece in pieces if abs(long_axis[strip(piece)][0]) >= UPRIGHT]
    with forked(jobs) as pool:
        for _ in pool.imap_unordered(forward, upright, 64):
            pass
        theirs = sorted(pool.imap_unordered(area, pieces, 64), key=lambda pair: (-pair[1], pair[0]))
        wanted = sum(size ** 0.5 for _, size in pool.imap_unordered(area, ours, 64))
    taken, drawn = 0, 0.0
    for piece, size in theirs:
        if drawn >= wanted or not size:
            break
        shutil.move(piece, window / "pieces/patches" / f"strip_{piece.name}")
        taken, drawn = taken + 1, drawn + size ** 0.5
    shutil.rmtree(work)
    print(f"{len(ours)} patches of ours and beside them {taken} of {len(pieces)} pieces of strips ({len(upright)} ran up the scroll and were moved to the front)")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("window", help="what `sheetvote spiral` made")
    p.add_argument("strips", help="folder with tifxyz folders, in the voxels of our patches")
    p.add_argument("--um", type=float, default=9.6, help="size of these voxels (9.6)")
    p.add_argument("--jobs", type=int, default=usable_cores())
    a = p.parse_args()
    add(a.window, a.strips, a.um, a.jobs)
