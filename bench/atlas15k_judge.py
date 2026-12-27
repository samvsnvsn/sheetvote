"""Wrong pairs by ATLAS-15k, as in docs/DATASET.md and in the last tables of docs/BENCHMARK.md.

    python bench/atlas15k.py PHerc0813 ATLAS-15k/data/*.parquet --out judge_0813
    python bench/atlas15k_judge.py PHerc0813 judge_0813 PHerc0813_z*_s2.npz
    python bench/atlas15k_judge.py PHerc0813 judge_0813 FOLDER_OF_TIFXYZ --z 6000 7500

Take two places of one patch, 0.4 to 6 mm apart, beside the same ATLAS patch, at least one of them on it (closer than
4 voxels).  The pair is right if the other one lies on it too, wrong if it lies on another sheet (farther than 6).
Every second node of a patch is asked.  With --z everything outside these slices is cut away first, and what then has
fewer than 30 vertices is left out.  (``sheetvote judge --sheets`` weighs every patch by its area instead and takes
pairs of any distance, so its numbers differ.)
"""
import argparse
import glob
import os

import numpy as np

from sheetvote import scrolls, tifxyz
from sheetvote.atlas import _covered, _keep
from sheetvote.judge import read_patches
from sheetvote.parallel import forked
from sheetvote.votes import Voters, normals

NOW = {}


def inside(nets, low, high, least=30):
    for net in nets:
        net = np.where((net[..., :1] >= low) & (net[..., :1] < high), net, np.nan).astype("f4")
        if np.isfinite(net[..., 0]).sum() >= least:
            yield net


def pairs(i):
    """-> right pairs, wrong pairs of patch i, its nodes that lie on ATLAS patches"""
    net, um = NOW["nets"][i], NOW["um"]
    ok = np.isfinite(net[::2, ::2, 0])
    right = wrong = 0
    if ok.sum() < 6:
        return 0, 0, 0
    x = net[::2, ::2][ok].astype("f8")
    state, _ = NOW["truth"].status(x, normals(net)[::2, ::2][ok].astype("f8"), most=400)
    for on, off in zip(state == 1, state == 2):
        if on.sum() < 3 or (on | off).sum() < 6:
            continue
        k = np.flatnonzero(on | off)
        a, b = np.triu_indices(len(k), 1)
        a, b = k[a], k[b]
        mm = np.linalg.norm(x[a] - x[b], axis=1) * um * 1e-3
        near = (on[a] | on[b]) & (mm >= .4) & (mm <= 6)
        both = (on[a] & on[b])[near]
        right, wrong = right + both.sum(), wrong + (~both).sum()
    return right, wrong, (state == 1).any(0).sum() if len(state) else 0


def covered(j):
    """-> nodes of ATLAS patch j that lie on one of the patches, all its nodes"""
    net = NOW["atlas"][j]
    ok = np.isfinite(net[..., 0])
    state, _ = NOW["ours"].status(net[ok].astype("f8"), normals(net)[ok].astype("f8"), most=400)
    return (state == 1).any(0).sum() if len(state) else 0, ok.sum()


def once(nets):
    """vertices when every place counts once, the largest patches first"""
    nets = sorted(nets, key=lambda n: -np.isfinite(n[..., 0]).sum())
    x = np.concatenate([n[np.isfinite(n[..., 0])] for n in nets])
    low = x.min(0) - 50
    cells = ((x.max(0) - low) // 24).astype(int) + 3
    head, kept, after, count = np.full(int(np.prod(cells)), -1, np.int64), np.zeros((len(x), 3), "f4"), np.zeros(len(x), np.int64), 0
    for net in nets:
        ok = np.isfinite(net[..., 0])
        x = (net[ok] - low).astype("f8")
        x = x[~_covered(x, normals(net)[ok].astype("f8"), kept, head, after, cells)]
        _keep(x.astype("f4"), count, kept, head, after, cells)
        count += len(x)
    return count


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("scroll")
    cli.add_argument("atlas", help="what bench/atlas15k.py wrote for this scroll")
    cli.add_argument("patches", nargs="+", help="files of the atlas, or one folder of tifxyz")
    cli.add_argument("--z", nargs=2, type=float, default=(-np.inf, np.inf), metavar=("LOW", "HIGH"))
    cli.add_argument("--jobs", type=int, default=os.cpu_count())
    args = cli.parse_args()
    scroll = scrolls.find(args.scroll)
    if scroll.level:
        raise SystemExit("ATLAS-15k lies in the full voxels of the scan, these patches in coarser ones")
    found = [p for path in args.patches for p in read_patches(path, scroll.level, scroll.um)[0]]
    if {round(s) for _, s in found} != {tifxyz.SPACING}:
        raise SystemExit(f"the nodes of the patches must be {tifxyz.SPACING} voxels apart")
    nets = list(inside([n for n, _ in found], *args.z))
    box = np.concatenate([n[np.isfinite(n[..., 0])][::9] for n in nets])
    low, high = box.min(0), box.max(0)
    atlas = [tifxyz.read_tifxyz(os.path.dirname(f))[0] for f in sorted(glob.glob(os.path.join(args.atlas, "*", "meta.json")))]
    atlas = [n for n in inside(atlas, *args.z) if (np.nanmax(n, (0, 1)) >= low).all() and (np.nanmin(n, (0, 1)) <= high).all()]
    NOW.update(nets=nets, um=scroll.um, atlas=atlas, truth=Voters(atlas), ours=Voters(nets))
    with forked(args.jobs) as pool:
        right, wrong, judged = np.sum(pool.map(pairs, range(len(nets)), 16), 0)
        on, nodes = np.sum(pool.map(covered, range(len(atlas)), 8), 0)
    cm2 = (tifxyz.SPACING * scroll.um * 1e-4) ** 2
    size = np.array([np.isfinite(n[..., 0]).sum() for n in nets]) * cm2
    print(f"{args.scroll}: {len(nets)} patches, {size.sum():.0f} cm2, every place once {once(nets) * cm2:.0f} cm2, mean over the area {(size ** 2).sum() / size.sum():.2f} cm2")
    print(f"wrong pairs up to 6 mm: {wrong / max(right + wrong, 1):.2%} of {right + wrong}, judged on {judged * 4 * cm2:.1f} cm2; {on / nodes:.1%} of the area of {len(atlas)} ATLAS-15k patches covered")
