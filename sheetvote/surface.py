"""The binary surface prediction of one box of a scroll, eight voxels in a byte, shared by all workers."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

import numpy as np

from .parallel import forked, shared_zeros
from .volume import Volume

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
    return Surface(bits, first * volume.chunk, voxels)


class Scan:
    """A coarse copy of the masked scan inside a box.  The prediction also marks the walls of the mask, where no papyrus is."""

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

    def filled(self, net) -> float:
        """Share of the nodes that lie inside the masked scan."""
        i = (net[np.isfinite(net[..., 0])] // self.voxel).astype(int) - self.low
        i = i[((i >= 0) & (i < self.data.shape)).all(1)]
        return float((self.data[tuple(i.T)] > 0).mean()) if len(i) else 0.0
