"""Second evidence: does a patch climb across the sheets?

The team publishes Lasagna fields for most scrolls: the direction across the sheets (nx, ny) and the number of sheets
per voxel (grad_mag), one value for every 4 voxels of the 9 um scan.  Travel across that direction means that a patch
leaves its sheet.  The measuring itself is done by the two detectors of OneSheet (onesheet_slip.py).
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor

import numpy as np

from . import onesheet_slip as slip
from .parallel import forked, shared_zeros
from .votes import LINKS, STEP
from .volume import Volume

NAMES = ("nx", "ny", "grad_mag")
VOXEL = 4                                                        # voxels of the scan in one voxel of the field
THIN = 2                                                         # the detectors were made for vertices 20 voxels apart: every second node, 24
UNKNOWN = 255
_TARGET = {}


def _read_part(job) -> None:
    channel, chunks = job
    volume, data, low = _TARGET["volumes"][channel], _TARGET["data"], _TARGET["low"]

    def put(k):
        block = volume.read(k)
        if block is None:
            return
        at = np.array(k) * volume.chunk - low
        into = [slice(max(0, i), min(i + volume.chunk, n)) for i, n in zip(at, data.shape[1:])]
        if all(s.stop > s.start for s in into):
            data[(channel, *into)] = block[tuple(slice(s.start - i, s.stop - i) for s, i in zip(into, at))]

    with ThreadPoolExecutor(24) as pool:
        list(pool.map(put, chunks))


class Fields:
    """The fields of one box.

    ``roots`` = the three volumes nx, ny, grad_mag; ``matrix`` (3 x 4, x y z) maps the voxels of the field's scan to
    the voxels of our scan where the two scans differ (only PHerc0139).
    """

    def __init__(self, roots, level, matrix=None, scale=1.0):
        self.volumes = [Volume(root, level) for root in roots]
        self.matrix, self.scale = None if matrix is None else np.asarray(matrix, float), scale
        self.data = self.low = None

    def frame(self, points):
        """Voxels z, y, x of our scan -> x, y, z of the field's scan."""
        q = np.asarray(points, "f8")[..., ::-1]
        if self.matrix is None:
            return q
        return (q - self.matrix[:, 3]) @ np.linalg.inv(self.matrix[:, :3]).T / self.scale

    def load(self, low, high, jobs=24):
        """Read the part that covers a box of our scan."""
        corners = np.array([[(low, high)[i >> 2 & 1][0], (low, high)[i >> 1 & 1][1], (low, high)[i & 1][2]] for i in range(8)], float)
        q = self.frame(corners)[:, ::-1] / VOXEL
        a = np.maximum(np.floor(q.min(0)).astype(int) - 2, 0)
        b = np.minimum(np.ceil(q.max(0)).astype(int) + 3, self.volumes[0].shape)
        data, parts = shared_zeros((3, *(b - a))), []
        for channel, volume in enumerate(self.volumes):
            c = volume.chunk
            k = volume.stored(range(a[0] // c, (b[0] - 1) // c + 1))
            k = k[((k + 1) * c > a).all(1) & (k * c < b).all(1)]
            parts += [(channel, [tuple(int(i) for i in t) for t in k[i:i + 192]]) for i in range(0, len(k), 192)]
        _TARGET.update(volumes=self.volumes, data=data, low=a)
        with forked(jobs) as pool:
            pool.map(_read_part, parts, 1)
        _TARGET.clear()                                          # or the array would stay in memory for good
        self.data, self.low = data, a
        return self

    def sample(self, points):
        """Unit vector across the sheets (x y z) and sheets per voxel at points of the field's scan; nan = unknown."""
        i = np.rint(points[..., ::-1] / VOXEL).astype(int) - self.low
        known = ((i >= 0) & (i < self.data.shape[1:])).all(-1)
        i = np.where(known[..., None], i, 0)
        raw = self.data[:, i[..., 0], i[..., 1], i[..., 2]]
        known &= (raw[0] > 0) | (raw[1] > 0)
        a, b = (raw[0] - 128.0) / 127, (raw[1] - 128.0) / 127
        n = np.stack([a, b, np.sqrt(np.maximum(1 - a * a - b * b, 0))], -1)
        n /= np.linalg.norm(n, axis=-1, keepdims=True)
        n[~known] = np.nan
        return n, np.where(known & (raw[2] > 0), raw[2] / 1000.0, np.nan)

    def climbs(self, net):
        """For every link of votes.LINKS the highest score on the straight way between its ends (x 50, 255 = unknown)."""
        points = self.frame(net[::THIN, ::THIN])
        ok = np.isfinite(points[..., 0])
        if min(ok.shape) < 2:                                    # a single row of points faces nowhere
            return {link: np.full(net[::STEP, ::STEP].shape[:2], UNKNOWN, "u1") for link in LINKS}
        n, density = np.full(points.shape, np.nan), np.full(ok.shape, np.nan)
        n[ok], density[ok] = self.sample(points[ok])
        with np.errstate(all="ignore"):
            trust = slip.trusted(points, n) & np.isfinite(density)
            rows, columns = slip.either(slip.kept_steps(points, n, density), slip.confidence(points, n))
        rows, columns = np.maximum(np.nan_to_num(rows), 0), np.maximum(np.nan_to_num(columns), 0)

        shape = net[::STEP, ::STEP].shape[:2]
        r, c = np.meshgrid(np.arange(shape[0]) * STEP, np.arange(shape[1]) * STEP, indexing="ij")
        out = {}
        for link in LINKS:
            score, known, before = np.zeros(shape), np.ones(shape, bool), None
            for f in np.linspace(0, 1, max(map(abs, link)) * STEP * 2 // THIN + 1):
                i = np.floor((r + link[0] * STEP * f) / THIN + 1e-6).astype(int)
                j = np.floor((c + link[1] * STEP * f) / THIN + 1e-6).astype(int)
                inside = (i >= 0) & (i < trust.shape[0]) & (j >= 0) & (j < trust.shape[1])
                i, j = np.where(inside, i, 0), np.where(inside, j, 0)
                known &= inside & trust[i, j]
                if before is not None:
                    i0, j0 = before
                    across = rows[i, np.minimum(np.minimum(j, j0), rows.shape[1] - 1)]
                    along = columns[np.minimum(np.minimum(i, i0), columns.shape[0] - 1), j]
                    score = np.where(j != j0, np.maximum(score, across), score)
                    score = np.where(i != i0, np.maximum(score, along), score)
                before = i, j
            out[link] = np.where(known, np.minimum(np.round(score * 50), 254), UNKNOWN).astype("u1")
        return out
