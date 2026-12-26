"""Which side of a patch carries the writing?  Three witnesses, none of them certain:

* the scan: the surface prediction follows the inner face of the papyrus, the one that was written on.  Behind it lies the
  sheet, in front of it the gap to the next one, which is darker.
* the shape of the scroll: the written side faces the middle.  The middle is found from the patches alone.
* the patches around: sheets that lie on each other face the same way.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor

import numpy as np
from scipy.sparse import csr_matrix, diags
from scipy.spatial import cKDTree

from .volume import Volume
from .votes import normals

DEPTH = (2, 3, 4, 5)                                             # voxels behind and in front of the patch
AROUND = 60.0                                                    # voxels; a patch closer than this is a neighbour
SCAN, MIDDLE, NEIGHBOURS = 0.8, 2.5, 4.0                         # weight of the three witnesses (logarithm of odds)


def _nodes(nets):
    """-> places, unit normals, number of the net; all vertices one after another"""
    ok = [np.isfinite(net[..., 0]) for net in nets]
    place = np.concatenate([net[k] for net, k in zip(nets, ok)]).astype("f4")
    side = np.concatenate([normals(net)[k] for net, k in zip(nets, ok)]).astype("f4")
    return place, side, np.repeat(np.arange(len(nets)), [int(k.sum()) for k in ok])


def by_scan(nodes, count, scan: Volume, share=4, threads=32):
    """Is the scan brighter behind each net (along its normal) than in front of it?  The difference in standard errors.

    One chunk in ``share`` is read, in a pattern that no flat patch can miss."""
    place, side, net = nodes
    c, edge = scan.chunk, max(DEPTH) + 1
    chunk, inside = (place // c).astype(int), place % c
    use = np.flatnonzero((chunk.sum(1) % share == 0) & (inside >= edge).all(1) & (inside < c - edge).all(1))
    keys, group = np.unique(chunk[use], axis=0, return_inverse=True)
    use = use[np.argsort(group.ravel(), kind="stable")]
    ends = np.cumsum(np.bincount(group.ravel(), minlength=len(keys)))

    def look(k):
        i, block = use[ends[k - 1] if k else 0:ends[k]], scan.read(keys[k])
        if block is None:
            return i[:0], np.zeros(0)
        back, front = (np.stack([block[tuple(np.rint(inside[i] + s * d * side[i]).astype(int).T)] for d in DEPTH]).astype("f4") for s in (1, -1))
        seen = (back > 0).all(0) & (front > 0).all(0)            # 0 = outside of the masked scan
        return i[seen], (back.mean(0) - front.mean(0))[seen]

    with ThreadPoolExecutor(threads) as pool:
        found = list(pool.map(look, range(len(keys))))
    i, value = (np.concatenate([f[k] for f in found]) if found else np.zeros(0) for k in (0, 1))
    i = net[i.astype(int)]
    n = np.bincount(i, minlength=count)
    mean = np.bincount(i, value, count) / np.maximum(n, 1)
    spread = np.sqrt(np.maximum(np.bincount(i, value ** 2, count) / np.maximum(n, 1) - mean ** 2, 25.0))
    return mean / spread * np.sqrt(n / 5.0)                      # vertices close to each other see the same thing


def by_middle(nodes, count, belief=None, step=500, reach=750, cells=40, most=8000):
    """-1 .. 1: does the normal of the net point away from the middle of the scroll?

    Every ``step`` voxels of height the middle is the place that has the backs of most sheets turned to the outside, given
    what is known about the sides so far (``belief``, -1 .. 1).  Without any belief it is the centre of all patches."""
    place, side, net = nodes
    random, axis = np.random.default_rng(0), []
    low, high = np.percentile(place[::9, 1:], [1, 99], 0)
    centres = np.stack(np.meshgrid(*np.linspace(low, high, cells).T, indexing="ij"), -1).reshape(-1, 2)
    for z in np.arange(place[:, 0].min(), place[:, 0].max() + step, step):
        i = np.flatnonzero(np.abs(place[:, 0] - z) < reach)
        if len(i) < 100:
            continue
        i = random.choice(i, min(len(i), most), replace=False)
        if belief is None:
            axis.append((z, *place[i, 1:].mean(0)))
            continue
        back, weight = side[i, 1:] * np.sign(belief[net[i]])[:, None], np.abs(belief[net[i]])
        depth = (back * place[i, 1:]).sum(1) - centres @ back.T  # how far the sheet lies outside of each centre
        votes = np.tanh(depth / 100) @ weight
        axis.append((z, *centres[np.argsort(votes)[-8:]].mean(0)))
    if not axis:
        return np.zeros(count)
    axis = np.array(axis)
    out = place[:, 1:] - np.stack([np.interp(place[:, 0], axis[:, 0], axis[:, k]) for k in (1, 2)], -1)
    return np.bincount(net, np.sign((side[:, 1:] * out).sum(1)), count) / np.maximum(np.bincount(net, minlength=count), 1)


def neighbours(nodes, count):
    """Sparse (net, net), rows add up to 1: how much of a net lies along the other one; negative = with its normal the other way."""
    place, side, net = nodes
    known, ask = np.arange(len(net))[::3], np.arange(len(net))[1::5]
    distance, near = cKDTree(place[known]).query(place[ask], k=12, distance_upper_bound=AROUND, workers=-1)
    a, k = np.nonzero(np.isfinite(distance))
    i, j = ask[a], known[near[a, k]]
    cos = (side[i] * side[j]).sum(1)
    use = (net[i] != net[j]) & (np.abs(cos) > 0.8)
    table = csr_matrix((np.sign(cos[use]), (net[i[use]], net[j[use]])), (count, count))
    return diags(1 / np.maximum(np.asarray(abs(table).sum(1)).ravel(), 1)) @ table


def facing(nets, scan: Volume | None = None):
    """For every net the logarithm of the odds that its normal (rows x columns, in z, y, x) points into the papyrus, away from the
    writing, as in the published sheets.  Negative: the net has to be turned around."""
    if not nets:
        return np.zeros(0)
    nodes, count = _nodes(nets), len(nets)
    near = neighbours(nodes, count)

    def settle(alone):
        value = alone
        for _ in range(20):
            value = alone + NEIGHBOURS * (near @ np.tanh(value / 2))
        return value

    seen = SCAN * np.clip(by_scan(nodes, count, scan), -5, 5) if scan else np.zeros(count)
    value = settle(seen if scan else MIDDLE * by_middle(nodes, count))
    for _ in range(2):
        value = settle(seen + MIDDLE * by_middle(nodes, count, np.tanh(value / 2)))
    return value


def turned(patches, scan: Volume | None = None, top_down=None):
    """[(net, votes, agreement, ...)] -> the same, each laid out like the published sheets, with the logarithm of the odds that
    this is right as the last entry.  The first row is the top of the scroll (``top_down`` as in scrolls.py); the tracer leaves
    the rows with rising z."""
    value = facing([patch[0] for patch in patches], scan)
    down = -1 if top_down is False else 1                        # both ways at once = half a turn, the side stays
    return [(*(grid[::down, ::-down if v < 0 else down] for grid in patch[:3]), *patch[3:], abs(v)) for patch, v in zip(patches, value.tolist())]
