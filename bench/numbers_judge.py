"""Are the winding numbers of a whole-scroll input right?  The column "right numbers" of docs/DATASET.md.

    python bench/atlas15k.py PHerc0358 ATLAS-15k/data/*.parquet --out judge_0358
    python bench/numbers_judge.py PHerc0358_spiral judge_0358

The first folder is a file of the release spiral-v1, unpacked, or what bench/whole_input.py wrote.  Every vertex of a judge's patch takes
the number of the nearest piece that the fit is told about, within 6 voxels.  Right are those with the most frequent number of their patch.
That finds a wrong step between neighbours, not a count that is wrong for a whole side of the scroll.
"""
import argparse
import csv
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

from sheetvote import tifxyz
from sheetvote.links import TURN, _near, polar

NEAR = 6.0                                                       # voxels
LEAST = 20                                                       # vertices of a judge's patch
FINER = 4                                                        # points for one vertex of a piece, along both sides: 5 voxels apart


def dense(net):
    """the points between the vertices, where all four corners are there"""
    for axis in (0, 1):
        n = net.shape[axis]
        a, b = net.take(range(n - 1), axis), net.take(range(1, n), axis)
        between = np.stack([a * (1 - t) + b * t for t in np.arange(FINER) / FINER], axis + 1)
        shape = (-1, *net.shape[1:]) if axis == 0 else (net.shape[0], -1, 3)
        net = np.concatenate([between.reshape(shape), net.take([-1], axis)], axis)
    return net


def judge(folder, nets, jobs=12):
    """-> for every patch of the judge: its vertices, those near a piece, those with the most frequent number"""
    middle = folder / "dataset/umbilicus.json"
    sense = 1 if json.loads((folder / "dataset/spiral-scroll.json").read_text())["spiral_outward_sense"] == "CW" else -1
    x = np.concatenate(nets)
    whose = np.repeat(np.arange(len(nets)), [len(net) for net in nets])
    tree = cKDTree(x)

    def one(row):
        net = tifxyz.read_tifxyz(folder / "dataset/verified_patches" / row["patch"])[0]
        points = net[np.isfinite(net[..., 0])]
        if not len(points) or not np.isfinite(tree.query(points[::3], distance_upper_bound=30)[0]).any():
            return None
        angle = polar(middle, points)[0]
        centre = np.arctan2(np.sin(angle).sum(), np.cos(angle).sum())
        points = dense(net).reshape(-1, 3)
        points = points[np.isfinite(points[:, 0])]
        points = points[np.isfinite(tree.query(points, distance_upper_bound=NEAR)[0])]
        if not len(points):
            return None
        angle = polar(middle, points)[0]                         # a number steps where the angle jumps from pi to -pi
        step = np.rint((_near(angle, centre) - angle) / TURN).astype(int)
        return points, int(np.rint(float(row["turn"]) - sense * centre / TURN)) + sense * step

    with open(folder / "windings.csv", newline="") as file:
        told = [row for row in csv.DictReader(file) if row["used"] == "1"]
    with ThreadPoolExecutor(jobs) as pool:
        parts = [part for part in pool.map(one, told) if part]
    if not parts:
        raise SystemExit("no piece comes near a patch")
    place, number = (np.concatenate(part) for part in zip(*parts))
    distance, i = cKDTree(place).query(x, distance_upper_bound=NEAR)
    hit = np.isfinite(distance)
    angle = polar(middle, x)[0]
    centre = np.arctan2(np.bincount(whose, np.sin(angle)), np.bincount(whose, np.cos(angle)))[whose]
    number = number[i[hit]] - sense * np.rint((_near(angle, centre) - angle) / TURN).astype(int)[hit]
    rows = []
    for k, net in enumerate(nets):
        count = np.unique(number[whose[hit] == k], return_counts=True)[1]
        rows.append((len(net), count.sum(), count.max(initial=0)))
    return np.array(rows)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("input", type=Path)
    cli.add_argument("atlas", type=Path, help="what bench/atlas15k.py wrote for this scroll")
    args = cli.parse_args()
    nets = [tifxyz.read_tifxyz(meta.parent)[0].reshape(-1, 3) for meta in sorted(args.atlas.glob("*/meta.json"))]
    nets = [net[np.isfinite(net[:, 0])] for net in nets]
    rows = judge(args.input, [net for net in nets if len(net) >= LEAST])
    met = rows[:, 1].sum()
    print(f"{len(rows)} patches; a numbered piece lies at {100 * met / rows[:, 0].sum():.1f} % of their vertices, and {100 * rows[:, 2].sum() / met:.1f} % of these numbers are right")
