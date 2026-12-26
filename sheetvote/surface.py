"""The binary surface prediction of one box of a scroll, eight voxels in a byte, shared by all workers."""
from __future__ import annotations

import copy
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

import numpy as np
from scipy.ndimage import label, uniform_filter

from .parallel import forked, shared_zeros
from .volume import Volume
from .votes import normals

REACH = 24                                                       # voxels; empty scan closer than this means the wall of the mask ..
CROWDED = 0.15                                                   # .. unless this share of the voxels around is surface (papyrus: 0.18 to 0.30)

_TARGET = {}                                                     # what the forked readers write into


@dataclass
class Surface:
    bits: np.ndarray                                             # z, y, x / 8; first voxel in the highest bit
    origin: np.ndarray                                           # first voxel of the box in the scan
    voxels: int                                                  # number of surface voxels

    @property
    def shape(self) -> np.ndarray:
        return np.array(self.bits.shape) * [1, 1, 8]

    def at(self, z, y, x):
        return self.bits[z, y, x >> 3] >> (7 - (x & 7)) & 1


def _read_part(chunks) -> int:
    volume, bits, first = _TARGET["volume"], _TARGET["bits"], _TARGET["first"]
    c = volume.chunk

    def put(k):
        block = volume.read(k)
        if block is None or not block.any():
            return 0
        z, y, x = ((np.array(k) - first) * c).tolist()
        on = block > 127
        bits[z:z + c, y:y + c, x // 8:(x + c) // 8] = np.packbits(on, axis=2)
        return int(on.sum())

    with ThreadPoolExecutor(8) as pool:
        return sum(pool.map(put, chunks))


def load_surface(volume: Volume, chunks: np.ndarray, jobs: int = 24) -> Surface | None:
    """Read these chunks (index z, y, x) of a surface prediction; the box is the smallest one that holds them."""
    if len(chunks) == 0:
        return None
    first, last = chunks.min(0), chunks.max(0) + 1
    size = (last - first) * volume.chunk
    bits = shared_zeros((size[0], size[1], size[2] // 8))
    _TARGET.update(volume=volume, bits=bits, first=first)
    order = [tuple(int(i) for i in k) for k in np.random.default_rng(0).permutation(chunks)]
    with forked(jobs) as pool:
        voxels = sum(pool.imap_unordered(_read_part, [order[i:i + 64] for i in range(0, len(order), 64)]))
    _TARGET.clear()                                              # or the array would stay in memory for good
    return Surface(bits, first * volume.chunk, voxels)


class Scan:
    """A coarse copy of a scan inside a box."""

    def __init__(self, root: str, level: int, voxel: int, low, high):
        volume = Volume(root, level)
        c, self.voxel = volume.chunk, voxel                      # voxel = voxels of the patches in one voxel of this level
        first = np.maximum(np.asarray(low, int) // voxel // c, 0)
        last = np.minimum(-(-volume.shape // c), np.asarray(high, int) // voxel // c + 1)
        self.low, self.data = first * c, np.zeros((last - first) * c, "u1")
        chunks = [tuple(k) for k in np.ndindex(*(last - first))]
        with ThreadPoolExecutor(32) as pool:
            for k, block in zip(chunks, pool.map(lambda k: volume.read(first + k), chunks)):
                if block is not None:
                    self.data[tuple(slice(i * c, (i + 1) * c) for i in k)] = block

    def at(self, points):
        """The voxels around these points; 0 outside the box."""
        i = (points // self.voxel).astype(int) - self.low
        inside = ((i >= 0) & (i < self.data.shape)).all(-1)
        i[~inside] = 0
        return np.where(inside, self.data[i[..., 0], i[..., 1], i[..., 2]], 0)


class Walls:
    """Patches that are no papyrus.  The prediction also marks the holder of the scroll and, where the scan was masked, the
    wall of the mask; nothing disturbs a tracing there, so the vote confirms it.  The scroll is the largest connected part of
    the masked scan.  A patch on the wall has empty scan close to it and hardly any other sheets around."""

    def __init__(self, scroll, low, high):
        self.scan = Scan(scroll.scan, scroll.scan_level, 2 ** (scroll.scan_level - scroll.level), (0, 0, 0), (10 ** 6,) * 3)
        parts, _ = label(self.scan.data[::2, ::2, ::2] > 0)
        self.scroll = copy.copy(self.scan)
        self.scroll.voxel, self.scroll.data = 2 * self.scan.voxel, parts == np.bincount(parts.ravel())[1:].argmax() + 1
        self.sheets = Scan(scroll.surface, 4, 16, np.asarray(low) - 64, np.asarray(high) + 64)
        self.sheets.data = uniform_filter(self.sheets.data.astype("f4") / 255, 5)   # share of surface voxels, 80 voxels around

    def has(self, net) -> bool:
        ok = np.isfinite(net[..., 0])
        x, n = net[ok], normals(net)[ok]
        if self.scroll.at(x).mean() < 0.5:
            return True
        empty = any((self.scan.at(x + d * n) == 0).any() for d in range(-REACH, REACH + 1, 8))
        return bool(empty and np.median(self.sheets.at(x)) < CROWDED)
