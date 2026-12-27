"""ATLAS-15k patches of one scroll as tifxyz folders, so that ``sheetvote judge --sheets`` can use them.

    pip install pyarrow
    hf download Qualzz20/ATLAS-15k --repo-type dataset --local-dir ATLAS-15k
    python bench/atlas15k.py PHerc0211 ATLAS-15k/data/*.parquet --out judge_0211
    sheetvote judge PHerc0211_s2 --sheets judge_0211 --level 0 --um 9.362

The patches lie in the voxels of the same scans as ours.  Their nodes are 2 voxels apart; every sixth is enough here.
The files of its successor ATLAS-30K have the same columns.
"""
import argparse

import numpy as np
import pyarrow.parquet as parquet

from sheetvote import tifxyz

EVERY = 6


def patches(files, scroll):
    for file in files:
        table = parquet.ParquetFile(file)
        for group in range(table.num_row_groups):
            rows = table.read_row_group(group, columns=["id", "scroll", "voxel_um", "x", "y", "z"])
            for k in np.flatnonzero(rows["scroll"].to_numpy() == scroll):
                axes = [rows[a][k].values for a in "zyx"]
                net = np.stack([np.asarray(a.flatten(), "f4").reshape(len(a), -1) for a in axes], -1)
                net = net[EVERY // 2::EVERY, EVERY // 2::EVERY]
                net[(net < 0).any(-1)] = np.nan
                yield rows["id"][k].as_py(), rows["voxel_um"][k].as_py(), net


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("scroll")
    cli.add_argument("files", nargs="+")
    cli.add_argument("--out", required=True)
    cli.add_argument("--z", nargs=2, type=float, metavar=("LOW", "HIGH"), help="cut the patches to these slices")
    args = cli.parse_args()
    count = 0
    for name, um, net in patches(args.files, args.scroll):
        if args.z:
            net[(net[..., 0] < args.z[0]) | (net[..., 0] >= args.z[1])] = np.nan
        if np.isfinite(net[..., 0]).sum() >= 60:
            tifxyz.write_tifxyz(args.out, name, tifxyz.tifxyz_files(net, spacing=2 * EVERY, um=um))
            count += 1
    print(count, "patches ->", args.out)
