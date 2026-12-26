"""Patches on disk: tifxyz folders (as VC3D and villa use them) and the small npz files of the dataset."""
from __future__ import annotations

import io
import json
import os
import zipfile

import numpy as np
import tifffile
from scipy.ndimage import map_coordinates

SPACING = 20                                                     # voxels between the vertices of a saved patch


def sample(net, rows, columns):
    """The net at these rows and columns, which need not be whole numbers.  Quads with a missing corner stay missing."""
    ok = np.isfinite(net[..., 0])
    u = np.meshgrid(rows, columns, indexing="ij")
    there = map_coordinates(ok.astype("f8"), u, order=1)[..., None]
    out = np.stack([map_coordinates(np.where(ok, net[..., k], 0), u, order=1) for k in range(3)], -1)
    return np.where(there > 0.99, out / np.maximum(there, 0.99), np.nan)      # a missing corner of hardly any weight must not pull towards 0


def resample(net, step):
    """A net on another spacing: ``step`` = new spacing / old spacing."""
    return sample(net, *(np.arange(0, n - 1 + 1e-6, step) for n in net.shape[:2]))


def read_tifxyz(folder):
    """-> net (rows, columns, zyx; nan = none), meta"""
    with open(os.path.join(folder, "meta.json"), encoding="utf-8") as file:
        meta = json.load(file)
    net = np.stack([tifffile.imread(os.path.join(folder, f"{a}.tif")) for a in "zyx"], -1).astype("f8")
    net[~((net > 0).all(-1) & np.isfinite(net).all(-1))] = np.nan
    return net, meta


def tifxyz_files(net, *, spacing, um, votes=None, **extra):
    """The files of one tifxyz folder as {name: bytes}.  ``spacing`` = voxels between vertices, ``um`` = voxel size."""
    ok = np.isfinite(net[..., 0])
    points = np.where(ok[..., None], net, -1.0).astype("f4")

    def tif(data):
        buffer = io.BytesIO()
        tifffile.imwrite(buffer, data, compression="adobe_deflate", predictor=3 if data.dtype == np.float32 else None, metadata=None)
        return buffer.getvalue()

    out = {f"{a}.tif": tif(points[..., k]) for k, a in enumerate("zyx")}
    if votes is not None:
        out["votes.tif"] = tif(np.where(ok, votes, 0).astype("u1"))
    inside = points[ok]
    meta = dict(format="tifxyz", type="seg", scale=[1.0 / spacing] * 2,
                bbox=[inside.min(0)[::-1].tolist(), inside.max(0)[::-1].tolist()],
                area_vx2=float(ok.sum() * spacing ** 2), area_cm2=round(float(ok.sum() * (spacing * um * 1e-4) ** 2), 4))
    out["meta.json"] = json.dumps({**meta, **extra}).encode()
    return out


def write_tifxyz(target, name, files):
    """``target`` = a folder or an open zip file"""
    for file, data in files.items():
        if isinstance(target, zipfile.ZipFile):
            target.writestr(f"{name}/{file}", data)
        else:
            os.makedirs(os.path.join(target, name), exist_ok=True)
            with open(os.path.join(target, name, file), "wb") as out:
                out.write(data)


# ---- the files of the dataset: one per slab of a scroll

def pack(path, patches, meta):
    """patches = [(net, votes, agreement, share of new area, side)], nets 20 voxels apart; side = see facing.py.

    nodes = z, y, x in 1/16 voxel, first differences over all patches one after another; mask = which vertices exist,
    as bits; votes = other tracings on the vertex; agree = share of YES among the votes about it, x 200; side = one per patch.
    """
    if not patches:
        np.savez(path, meta=json.dumps(meta))
        return
    nodes, shape, mask, votes, agree, new, side = [], [], [], [], [], [], []
    for net, v, a, share, odds in patches:
        ok = np.isfinite(net[..., 0])
        nodes.append(np.round(net[ok] * 16).astype("i4"))
        shape.append(ok.shape)
        mask.append(np.packbits(ok))
        votes.append(np.minimum(v[ok], 255).astype("u1"))
        agree.append(np.round(a[ok] * 200).astype("u1"))
        new.append(share)
        side.append(odds)
    count = np.array([len(n) for n in nodes], "i4")
    nodes = np.concatenate(nodes)
    np.savez_compressed(path, nodes=np.diff(nodes, axis=0, prepend=np.zeros((1, 3), "i4")), shape=np.array(shape, "i4"),
                        mask=np.concatenate(mask), votes=np.concatenate(votes), agree=np.concatenate(agree),
                        new=np.array(new, "f4"), side=np.array(side, "f4"), count=count, meta=json.dumps(meta))


def unpack(path):
    """-> [(net (rows, columns, zyx; nan = none), votes, agreement, side)], meta"""
    data = np.load(path)
    meta, out = json.loads(str(data["meta"])), []
    if "nodes" not in data.files:
        return out, meta
    nodes, mask, votes, agree = np.cumsum(data["nodes"], 0) / 16.0, data["mask"], data["votes"], data["agree"]
    side = data["side"] if "side" in data.files else np.zeros(len(data["shape"]))
    at = byte = 0
    for (rows, columns), odds in zip(data["shape"], side):
        size = -(-rows * columns // 8)
        ok = np.unpackbits(mask[byte:byte + size])[: rows * columns].reshape(rows, columns).astype(bool)
        byte += size
        n = int(ok.sum())
        net, v, a = np.full((rows, columns, 3), np.nan, "f4"), np.zeros((rows, columns), "u1"), np.zeros((rows, columns), "f4")
        net[ok], v[ok], a[ok] = nodes[at:at + n], votes[at:at + n], agree[at:at + n] / 200.0
        at += n
        out.append((net, v, a, float(odds)))
    return out, meta
