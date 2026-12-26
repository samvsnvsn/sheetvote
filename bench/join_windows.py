"""Do the surfaces of spiral fits of neighbouring windows meet, and how do their winding numbers belong together?

    python bench/join_windows.py 7000=w07000/meshes/fitted 8500=w08500/meshes/fitted 10000=... --out joins.json

One folder a window, from the lowest slices to the highest, each with what villa's fitter writes: wNNN_spliced (tifxyz).
No fit knows of the others.  In the slice where two windows meet, every point of a winding of the lower one takes the
nearest winding of the upper one; the difference of the two numbers that most points agree on joins them.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

from sheetvote import tifxyz

STEP = 5        # voxels between the points of a winding
NEAR = 4        # voxels: closer than that is the same sheet
END = 40        # a winding that stops this many voxels before the slice still counts


def crossings(folder, z, suffix):
    """points (y, x) where each winding crosses the slice z, and the numbers of their windings"""
    points, numbers = [], []
    for path in sorted(Path(folder).glob(f"w[0-9][0-9][0-9]{suffix}")):
        net = tifxyz.read_tifxyz(path)[0].astype(float)
        height = net[..., 0]
        line = np.full((net.shape[1], 2), np.nan)
        for c in np.flatnonzero(np.isfinite(height).any(0)):
            low, high = height[:-1, c], height[1:, c]
            with np.errstate(invalid="ignore"):
                hit = np.flatnonzero((np.minimum(low, high) <= z) & (np.maximum(low, high) > z))
            if len(hit):
                r = hit[0]
                t = (z - low[r]) / (high[r] - low[r])
                line[c] = net[r, c, 1:] + t * (net[r + 1, c, 1:] - net[r, c, 1:])
            else:
                r = np.nanargmin(np.abs(height[:, c] - z))
                if abs(height[r, c] - z) < END:
                    line[c] = net[r, c, 1:]
        length = np.linalg.norm(np.diff(line, axis=0), axis=1)
        for c in np.flatnonzero(length < 60):                    # not across a hole
            t = np.arange(max(1, int(length[c] / STEP)))[:, None]
            points.append(line[c] + (line[c + 1] - line[c]) * t / len(t))
            numbers += [int(path.name[1:4])] * len(t)
    return np.concatenate(points), np.array(numbers)


def join(lower, upper, z, suffix="_spliced"):
    below, number = crossings(lower, z - 1, suffix)
    above, other = crossings(upper, z + 1, suffix)
    distance, k = cKDTree(above).query(below)
    near = distance < NEAR
    values, counts = np.unique((other[k] - number)[near], return_counts=True)
    return dict(z=z, offset=int(values[counts.argmax()]), points=len(below), near=round(float(near.mean()), 4),
                same=round(float(counts.max() / counts.sum()), 4))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("windows", nargs="+", metavar="FIRST_SLICE=FOLDER")
    cli.add_argument("--suffix", default="_spliced", help="empty for the windings of the model without the patches")
    cli.add_argument("--out")
    args = cli.parse_args()
    windows = [(int(z), folder) for z, folder in (w.split("=", 1) for w in args.windows)]
    joins, total = [], {windows[0][0]: 0}
    for (low, lower), (high, upper) in zip(windows, windows[1:]):
        joins.append(join(lower, upper, high, args.suffix))
        total[high] = total[low] + joins[-1]["offset"]
        print("slice {z}: {near:.1%} of the line of the windings below have one above within 4 voxels; "
              "for {same:.1%} of that its number is higher by {offset}".format(**joins[-1]), flush=True)
    print("number in the first window + this = number in the window:", total)
    if args.out:
        Path(args.out).write_text(json.dumps(dict(joins=joins, offset_to_first=total), indent=1))
