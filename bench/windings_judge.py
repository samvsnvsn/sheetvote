"""How well do finished windings keep to sheets that somebody else traced?  As in docs/SPIRAL.md, "Next to sheetwalk, and with it".

    python bench/atlas15k.py PHerc0800 ATLAS-15k/data/*.parquet --out judge_0800
    python bench/windings_judge.py PHerc0800 judge_0800 WINDINGS --z 11000 12500

WINDINGS holds one tifxyz surface a winding, w001, w002 and so on, each one turn from the first column to the last: what sheetwalk
publishes, what villa's fitter writes (RUN/meshes/fitted), what `sheetvote windings` makes of that.  A vertex of an ATLAS-15k patch
is met when a winding runs within 6 voxels of it, and right when that is the turn on which most of its patch lies.  To go on from the
end of one winding to the beginning of the next is no change of turn.  Every patch loses the vertices on its edge first, as in villa.
"""
import argparse
import os
import tempfile
from pathlib import Path

import numpy as np
from scipy.ndimage import binary_erosion
from scipy.spatial import cKDTree

from sheetvote import scrolls, tifxyz
from sheetvote.links import TURN, _near, polar
from sheetvote.numbered import numbers_of
from sheetvote.spiral import middle_line
from sheetvote.votes import normals

NEAR = 6.0                                                       # voxels across the sheet, as in villa's satisfied area
APART = 3.0                                                      # voxels along it: the windings are read as points a few voxels apart
LEAST = 12                                                       # vertices of a patch in the window


def judge(nets, place, number, sense, middle):
    """-> for every patch: its vertices, those that meet a winding, those on the turn of the patch"""
    x, up = np.split(np.concatenate(nets), 2, axis=1)
    whose = np.repeat(np.arange(len(nets)), [len(n) for n in nets])
    place, number = (v[np.isfinite(cKDTree(x).query(place, distance_upper_bound=2 * NEAR, workers=-1)[0])] for v in (place, number))
    if not len(place):
        raise SystemExit("no winding comes near a patch")
    distance, i = cKDTree(place).query(x, distance_upper_bound=NEAR + APART, workers=-1)
    hit = np.isfinite(distance)
    hit[hit] = np.abs(((place[i[hit]] - x[hit]) * up[hit]).sum(1)) <= NEAR
    angle, there = polar(middle, x)[0], polar(middle, place)[0]
    centre = np.arctan2(np.bincount(whose, np.sin(angle)), np.bincount(whose, np.cos(angle)))[whose[hit]]
    there, i = there[i[hit]], i[hit]
    turn = number[i] - sense * np.rint((_near(there, centre) - there) / TURN).astype(int)      # a number steps where the angle jumps from pi to -pi
    rows = []
    for k in range(len(nets)):
        count = np.unique(turn[whose[hit] == k], return_counts=True)[1]
        rows.append((len(nets[k]), count.sum(), count.max(initial=0)))
    return np.array(rows)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("scroll")
    cli.add_argument("atlas", help="what bench/atlas15k.py wrote for this scroll")
    cli.add_argument("windings", nargs="+")
    cli.add_argument("--z", nargs=2, type=int, required=True, metavar=("LOW", "HIGH"))
    cli.add_argument("--middle", help="umbilicus.json in voxels of the patches, if not the published one")
    cli.add_argument("--jobs", type=int, default=os.cpu_count())
    args = cli.parse_args()
    scroll, (low, high) = scrolls.find(args.scroll), args.z
    if scroll.level:
        raise SystemExit("ATLAS-15k lies in the full voxels of the scan, these windings in coarser ones")
    nets = [tifxyz.read_tifxyz(f.parent)[0] for f in sorted(Path(args.atlas).glob("*/meta.json"))]
    nets = [np.dstack([n, normals(n)])[binary_erosion(np.isfinite(n[..., 0]), np.ones((3, 3))) & (n[..., 0] >= low) & (n[..., 0] < high)] for n in nets]
    nets = [n for n in nets if len(n) >= LEAST]
    with tempfile.TemporaryDirectory() as here:
        middle = Path(here) / "axis.json"
        middle_line(scroll, args.middle, middle)
        for folder in args.windings:
            place, number, sense = numbers_of(folder, low, high, middle, scroll.volume, {True: -1, False: 1, None: 0}[scroll.top_down], args.jobs)
            all_, met, right = judge(nets, place, number, sense, middle).T
            print(f"{folder}: {len(nets)} patches; {met.sum() / all_.sum():.1%} of their area meets a winding, {right.sum() / all_.sum():.1%} lies on the turn of its patch, "
                  f"{1 - right.sum() / met.sum():.1%} of what is met on another one; {(right > .95 * all_).mean():.1%} of the patches lie on one turn")
