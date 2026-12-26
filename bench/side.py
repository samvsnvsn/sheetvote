"""Do the patches face the same way as hand-made sheets?   python side.py SHEETS_FOLDER atlas/PHerc0139/*_s2.npz

SHEETS_FOLDER holds hand-made sheets as tifxyz folders, in voxels of the full-size scan.  A patch counts if at least 20 of its
vertices lie on them (closer than 14 voxels, normals within 37 degrees of each other or of each other's back).
"""
import sys

import numpy as np
from scipy.spatial import cKDTree

from sheetvote.judge import read_patches, read_sheets
from sheetvote.votes import normals

right = wrong = 0
for path in sys.argv[2:]:
    nets, level, _ = read_patches(path, 0, 9.4)
    nets = [net for net, _ in nets]
    ok = [np.isfinite(net[..., 0]) for net in nets]
    place = np.concatenate([net[k] for net, k in zip(nets, ok)])
    sheets = read_sheets(sys.argv[1], 2 ** level, place.min(0), place.max(0))
    there = [np.isfinite(net[..., 0]) for net in sheets]
    distance, near = cKDTree(np.concatenate([net[k] for net, k in zip(sheets, there)])).query(place, distance_upper_bound=14, workers=-1)
    truth = np.concatenate([normals(net)[k] for net, k in zip(sheets, there)] + [np.zeros((1, 3))])[near]
    cos = (np.concatenate([normals(net)[k] for net, k in zip(nets, ok)]) * truth).sum(1)
    cos[np.abs(cos) < 0.8] = 0                                   # also 0 where no sheet is near
    owner = np.repeat(np.arange(len(nets)), [int(k.sum()) for k in ok])
    seen = np.bincount(owner, cos != 0, len(nets)) >= 20
    same = np.bincount(owner, np.sign(cos), len(nets))[seen]
    right, wrong = right + int((same > 0).sum()), wrong + int((same < 0).sum())
print(f"{right} patches face the same way as the hand-made sheets, {wrong} the other way")
