"""First evidence: what do the other tracings say about a patch?

Two places a and b of a patch, 36, 108 or 216 voxels apart, are asked about.  Every other tracing that lies on the
patch at a (closer than 4 voxels) and reaches the neighbourhood of b votes: YES if it lies on the patch there as well,
NO if it is on another layer there (more than 6 voxels away).  The same is asked from b to a.  Tracings started
somewhere else make their mistakes somewhere else, so a wrong turn of the patch shows as a line of NO votes.
"""
from __future__ import annotations

import numba as nb
import numpy as np
from scipy.ndimage import gaussian_filter

STEP = 3                                                         # every third node is looked at (36 voxels)
CELL = 24                                                        # voxels, side of the search cells
LINKS = [(y * k, x * k) for k in (1, 3, 6) for y, x in ((0, 1), (1, 0), (1, 1), (1, -1))]


def ends(link):
    """The two slices that pair every place with the place one link further."""
    a = tuple(slice(max(0, -m), None if m <= 0 else -m) for m in link)
    b = tuple(slice(max(0, m), None if m >= 0 else m) for m in link)
    return a, b


def normals(net):
    ok = np.isfinite(net[..., 0])
    w = np.maximum(gaussian_filter(ok.astype("f4"), 1.5), 1e-3)
    q = np.stack([gaussian_filter(np.where(ok, net[..., a], 0), 1.5) / w for a in range(3)], -1)
    n = np.cross(np.gradient(q, axis=0), np.gradient(q, axis=1))
    return n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)


@nb.njit(cache=True, nogil=True)
def _table(points, low, cells):
    """Nodes sorted by cell.  -> order, index of the first node of every cell"""
    n = len(points)
    cell, start = np.empty(n, np.int64), np.zeros(cells[0] * cells[1] * cells[2] + 1, np.int64)
    for i in range(n):
        cell[i] = ((int((points[i, 0] - low[0]) // CELL) * cells[1] + int((points[i, 1] - low[1]) // CELL)) * cells[2]
                   + int((points[i, 2] - low[2]) // CELL))
        start[cell[i] + 1] += 1
    for k in range(len(start) - 1):
        start[k + 1] += start[k]
    at, order = start[:-1].copy(), np.empty(n, np.int64)
    for i in range(n):
        order[at[cell[i]]] = i
        at[cell[i]] += 1
    return order, start


@nb.njit(cache=True, nogil=True)
def _status(x, nx, own, points, voter, start, low, cells, slot, most):
    """For every asked place and every other voter: 0 = does not reach it, 1 = on the patch, 2 = on another layer,
    3 = in between.  -> table (voters, places), voter numbers"""
    n = len(x)
    out, names, used = np.zeros((most, n), np.uint8), np.empty(most, np.int64), 0
    best, across, along, mark = np.empty(most), np.empty(most), np.empty(most), np.empty(most, np.int64)
    mark[:] = -1
    here = np.empty(most, np.int64)
    for i in range(n):
        c0, c1, c2 = int((x[i, 0] - low[0]) // CELL), int((x[i, 1] - low[1]) // CELL), int((x[i, 2] - low[2]) // CELL)
        seen = 0
        for a in range(max(0, c0 - 1), min(cells[0], c0 + 2)):
            for b in range(max(0, c1 - 1), min(cells[1], c1 + 2)):
                row = (a * cells[1] + b) * cells[2]
                for k in range(start[row + max(0, c2 - 1)], start[row + min(cells[2], c2 + 2)]):
                    j = voter[k]
                    if j == own:
                        continue
                    d0, d1, d2 = points[k, 0] - x[i, 0], points[k, 1] - x[i, 1], points[k, 2] - x[i, 2]
                    e = d0 * d0 + d1 * d1 + d2 * d2
                    if e > CELL * CELL:
                        continue
                    m = slot[j]
                    if m < 0:
                        if used == most:
                            continue
                        m = used
                        slot[j] = m
                        names[m] = j
                        used += 1
                    if mark[m] != i:
                        mark[m] = i
                        best[m] = 1e9
                        here[seen] = m
                        seen += 1
                    if e < best[m]:
                        best[m] = e
                        h = d0 * nx[i, 0] + d1 * nx[i, 1] + d2 * nx[i, 2]
                        across[m] = abs(h)
                        along[m] = e - h * h
        for q in range(seen):
            m = here[q]
            if along[m] < 100:
                out[m, i] = 1 if across[m] < 4 else (2 if across[m] > 6 else 3)
    for m in range(used):
        slot[names[m]] = -1
    return out[:used], names[:used]


class Voters:
    """The nodes of all tracings, sorted for quick questions.

    ``nets`` = tracings (rows, columns, zyx; nan = none), nodes 12 voxels apart.  A tracing never votes about itself.
    """

    def __init__(self, nets):
        self.nets = nets
        points = [p[np.isfinite(p[..., 0])].astype("f4") for p in nets]
        voter = np.repeat(np.arange(len(nets)), [len(p) for p in points])
        points = np.concatenate(points)
        self.count = len(nets)
        self.low = points.min(0).astype("f8") - 1
        self.cells = ((points.max(0) - self.low) // CELL).astype(np.int64) + 1
        order, self.start = _table(points, self.low, self.cells)
        self.points, self.voter = points[order], voter[order]
        self._slot = np.full(self.count, -1, np.int64)

    def status(self, x, n, own=-1, most=1500):
        inside = ((x > self.low - CELL) & (x < self.low + (self.cells + 1) * CELL)).all(1)
        x = np.where(inside[:, None], x, self.low - 10 * CELL)   # nobody lies there
        return _status(x, n, own, self.points, self.voter, self.start, self.low, self.cells, self._slot, most)

    def ask(self, net, own=-1):
        """-> dict with ok (looked-at places with a node), yes and no (per link: votes), count (tracings on a place)"""
        ok = np.isfinite(net[::STEP, ::STEP, 0])
        x = net[::STEP, ::STEP][ok].astype("f8")
        n = normals(net)[::STEP, ::STEP][ok].astype("f8")
        state, _ = self.status(x, n, own)
        grid = np.zeros((len(state), *ok.shape), "u1")
        grid[:, ok] = state
        yes, no = {}, {}
        for link in LINKS:
            a, b = ends(link)
            yes[link], no[link] = np.zeros(ok.shape, "i2"), np.zeros(ok.shape, "i2")
            if len(grid):
                g, h = grid[(slice(None), *a)], grid[(slice(None), *b)]
                yes[link][a] = ((g == 1) & (h == 1)).sum(0)
                no[link][a] = (((g == 1) & (h == 2)) | ((g == 2) & (h == 1))).sum(0)
        return dict(ok=ok, yes=yes, no=no, count=(grid == 1).sum(0).astype("i2"))
