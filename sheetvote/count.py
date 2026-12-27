# /// script
# requires-python = ">=3.12"
# dependencies = ["lattice-unroll @ git+https://github.com/mrwatts88/lattice-unroll@43945167dbd502e277c56dca75ba97e78144ce6a"]
# ///
"""The winding count of lattice-unroll with a quarter of its memory.

    uv run --python 3.13 count.py TRACK_STORE AXIS.json OUT_DIR SENSE [JOBS] [VOTES.npz]        SENSE 1 or -1; 0 = try both on 200 slices

Matt Watts' lattice-unroll (MIT, https://github.com/mrwatts88/lattice-unroll) gives every surface track a whole winding number: the
tracks vote, and the numbers that break the least of the votes are found exactly.  It keeps all steps of that work in memory until it
ends, 24 to 34 GB for 1,500 slices of a scroll.  Here a step is done slab by slab, equal votes are put together at once, and what is
over is given back before the solver starts.  The votes, the start and the solver are lattice-unroll's own, and so are the numbers:
the test compares them, and so did a window of 1,500 slices with 129 million points.

The settings are those of OneSheet's link_windings.py (crossings 8, near misses 4, two rounds of splitting, no track held back), and
OUT_DIR gets the two files which that program reads: wind.npz and band_LOW_HIGH.npz.  This file runs by itself, without sheetvote.

VOTES.npz (vote.py) holds votes that do not come from the traces: i, j = two points, d = windings that j lies further out than i."""
import json
import multiprocessing
import os
import sys
import time

import numpy as np
from lattice_unroll.lattice import tree_start
from lattice_unroll.solver import exact, repair
from scipy import sparse
from scipy.sparse import csgraph

TURN, NONE, STEP = 2 * np.pi, -10 ** 6, 20_000_000
CROSS, NEAR, GAP1, GAP2, LEAST, EVERY, TAIL = 8.0, 4.0, 26.0, 45.0, 6, 2, 0.0005
OTHER = 2.0                                                      # weight of a vote from VOTES.npz
T0 = time.time()


def log(*a):
    print(*a, flush=True)


def load(store, low, high):
    """the points of all traces between LOW and HIGH (n, 3) z y x, where every piece of a trace begins, its family (0 = in a z slice, 1 and 2 = in an x or y plane), its trace"""
    read = lambda name, kind: np.fromfile(os.path.join(store, name), kind)
    meta, off, zb, code = json.load(open(os.path.join(store, "metadata.json"))), read("offsets.i64", "<i8"), read("z_bounds.i32", "<i4").reshape(-1, 2), read("family_codes.i8", np.int8)
    points = np.memmap(os.path.join(store, "coordinates.i32"), "<i4", "r", shape=(int(meta["point_count"]), 3))
    length = np.diff(off)
    kept = np.flatnonzero((length >= 2) & (code >= 0) & (zb[:, 1] >= low) & (zb[:, 0] < high))
    out, n, first, fam, track = np.empty((int(length[kept].sum()), 3), np.int32), 0, [], [], []
    for i in range(0, len(kept), 200_000):
        part = kept[i:i + 200_000]
        a, size = off[part[0]], length[part]
        at = np.repeat(off[part] - a - np.r_[0, np.cumsum(size)[:-1]], size) + np.arange(size.sum())
        zyx, trk = np.asarray(points[a:off[part[-1] + 1]])[at], np.repeat(part, size)
        # a trace that leaves the window and comes back becomes separate pieces; pieces of fewer than 6 points are left out
        inside = (zyx[:, 0] >= low) & (zyx[:, 0] < high)
        gone = np.cumsum(~inside)[inside]
        zyx, trk = zyx[inside], trk[inside]
        new = np.r_[True, (trk[1:] != trk[:-1]) | (gone[1:] != gone[:-1])]
        begin = np.flatnonzero(new)
        size = np.diff(np.r_[begin, len(zyx)])
        ok = np.repeat(size >= LEAST, size)
        zyx, begin, size = zyx[ok], begin[size >= LEAST], size[size >= LEAST]
        trk, begin = trk[begin], np.r_[0, np.cumsum(size)[:-1]]
        if not len(begin):
            continue
        wide = lambda c: np.maximum.reduceat(zyx[:, c], begin) - np.minimum.reduceat(zyx[:, c], begin)
        f = np.where(code[trk] == 0, 0, -1)
        f = np.where((f < 0) & (wide(2) <= 2), 1, f)
        f = np.where((f < 0) & (wide(1) <= 2), 2, f)
        out[n:n + len(zyx)] = zyx
        first.append(begin + n), fam.append(f.astype(np.int8)), track.append(trk.astype(np.int32))
        n += len(zyx)
    return out[:n], np.concatenate(first), np.concatenate(fam), np.concatenate(track)


def owner(first, n):
    flag = np.zeros(n, bool)
    flag[first] = True
    return np.cumsum(flag, dtype=np.int32) - np.int32(1)


def turns(th, first):
    """how often every trace has gone round the axis at each of its points, counted from its first point"""
    n = len(th)
    edge, out, i = np.r_[first, n], np.empty(n, np.int16), 0
    while i < len(first):
        j = min(max(int(np.searchsorted(edge, edge[i] + STEP)), i + 1), len(first))
        t, f = th[edge[i]:edge[j]], edge[i:j] - edge[i]
        d = np.diff(t.astype(np.float64))
        d = (d + np.pi) % TURN - np.pi
        d[f[1:] - 1] = 0.0
        way, size = np.r_[0.0, np.cumsum(d)], np.diff(np.r_[f, len(t)])
        out[edge[i]:edge[j]] = np.rint((np.repeat(t[f], size) + (way - np.repeat(way[f], size)) - t) / TURN)
        i = j
    return out


def slabs(low, high, thick=100):
    return [(z, min(z + thick, high)) for z in range(low, high, thick)]


def crossings(zyx, atom, fam, low, high):
    """pairs of points of two traces of different families in one voxel, then those of a trace in a z slice and one that passes 2 voxels beside it"""
    same, near = [[], []], [[], [], [], []]
    for z0, z1 in slabs(low, high):
        at = np.flatnonzero((zyx[:, 0] >= z0) & (zyx[:, 0] < z1)).astype(np.int32)
        z, y, x = zyx[at].T.astype(np.int64)
        key, a = (z << 42) | (y << 21) | x, atom[at]
        f, taken, o = fam[a], np.zeros(len(at), bool), np.argsort(key, kind="stable")
        s = key[o]
        for lag, out in zip((1, 2), same):
            k = np.flatnonzero(s[lag:] == s[:-lag])
            i, j = o[k], o[k + lag]
            ok = (f[i] != f[j]) & (a[i] != a[j])
            i, j = i[ok], j[ok]
            taken[i] = taken[j] = True
            out.append((at[i], at[j]))
        h, v = np.flatnonzero((f == 0) & ~taken), np.flatnonzero(f != 0)
        v = v[np.argsort(key[v], kind="stable")]
        s = key[v]
        for (dy, dx), out in zip(((0, 2), (0, -2), (2, 0), (-2, 0)), near):
            k = key[h] + (dy << 21) + dx
            j = np.minimum(np.searchsorted(s, k), len(s) - 1)
            hit = s[j] == k if len(s) else np.zeros(len(h), bool)
            out.append((at[h[hit]], at[v[j[hit]]]))
    pairs = [[np.concatenate(p) for p in zip(*out)] for out in same + near]
    for k in range(2, 6):                                            # in the order of the points, as lattice-unroll finds them
        o = np.argsort(pairs[k][0], kind="stable")
        pairs[k] = [p[o] for p in pairs[k]]
    i, j = (np.concatenate(p) for p in zip(*pairs))
    return i, j, len(pairs[0][0]) + len(pairs[1][0])


_NOW = {}


def outward(slab):
    """from every second point of the traces in a z slice straight outward: the first other trace within 45 voxels -> points, points met, met within 26"""
    zyx, atom, fam, th, turn = (_NOW[k] for k in ("zyx", "atom", "fam", "th", "turn"))
    at = np.flatnonzero((zyx[:, 0] >= slab[0]) & (zyx[:, 0] < slab[1]))
    at = at[fam[atom[at]] == 0]
    at = at[np.argsort(zyx[at, 0], kind="stable")]
    r, out = np.arange(4.0, GAP2 + 0.01, 0.5, dtype=np.float32), []
    for idx in np.split(at, np.flatnonzero(np.diff(zyx[at, 0])) + 1):
        if not len(idx):
            continue
        x, y = zyx[idx, 2], zyx[idx, 1]
        x0, y0 = int(x.min()) - 50, int(y.min()) - 50
        w, h = int(x.max()) - x0 + 51, int(y.max()) - y0 + 51
        img = np.zeros((h, w), np.int32)
        cons = atom[idx[1:]] == atom[idx[:-1]]
        img[((y[1:] + y[:-1]) // 2)[cons] - y0, ((x[1:] + x[:-1]) // 2)[cons] - x0] = idx[:-1][cons] + 1
        img[y - y0, x - x0] = idx + 1
        thick = img.copy()
        for shift in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            thick = np.where(thick == 0, np.roll(img, shift, (0, 1)), thick)
        src = idx[::EVERY]
        px = np.rint(zyx[src, 2][:, None] + np.cos(th[src])[:, None] * r[None]).astype(np.int32) - x0
        py = np.rint(zyx[src, 1][:, None] + np.sin(th[src])[:, None] * r[None]).astype(np.int32) - y0
        inside = (px >= 0) & (px < w) & (py >= 0) & (py < h)
        q = np.where(inside, thick[np.clip(py, 0, h - 1), np.clip(px, 0, w - 1)], 0) - 1
        there = np.maximum(q, 0)
        hit = (q >= 0) & ~((atom[there] == atom[src][:, None]) & (turn[there] == turn[src][:, None]))
        k, has = hit.argmax(1), hit.any(1)
        s, q, g = src[has], q[has, k[has]], r[k[has]]
        ok = atom[q] != atom[s]
        out.append((s[ok].astype(np.int32), q[ok].astype(np.int32), g[ok] <= GAP1))
    return [np.concatenate(p) for p in zip(*out)] if out else [np.zeros(0, np.int32), np.zeros(0, np.int32), np.zeros(0, bool)]


def gather(key, w):
    """equal votes put together -> keys, their weight, their number"""
    o = np.argsort(key)
    key = key[o]
    new = np.flatnonzero(np.r_[True, key[1:] != key[:-1]])
    return key[new], np.add.reduceat(w[o].astype(np.float64), new), np.diff(np.r_[new, len(key)])


def count(store, axis, low, high, sense, jobs=1, splits=2, band=None, votes=None):
    """-> the winding of every point (int16, -30000 = none), the number to add so that the innermost is 10, the share of the vote weight that is kept"""
    zyx, first, fam, track = load(store, low, high)
    n, atom = len(zyx), owner(first, len(zyx))
    if band:                                                         # the readers want the places only
        np.savez(band, zyx=zyx if zyx.max() > 32767 else zyx.astype(np.int16))
    log(f"loaded {n / 1e6:.1f} M points, {len(first) / 1e6:.2f} M trace pieces; {time.time() - T0:.0f} s")
    line, zs = sorted(json.load(open(axis))["control_points"], key=lambda c: c["z"]), np.arange(low, high)
    cx, cy = (np.interp(zs, [float(c["z"]) for c in line], [c[k] for c in line]).astype(np.float32) for k in "xy")
    th = np.empty(n, np.float32)
    for a in range(0, n, STEP):
        z, y, x = zyx[a:a + STEP].T
        th[a:a + STEP] = np.arctan2(y - cy[z - low], x - cx[z - low])
    turn = turns(th, first)
    ci, cj, exactly = crossings(zyx, atom, fam, low, high)
    log(f"crossings: {exactly / 1e6:.2f} M shared voxels between traces of different families, {(len(ci) - exactly) / 1e6:.2f} M near misses; {time.time() - T0:.0f} s")
    _NOW.update(zyx=zyx, atom=atom, fam=fam, th=th, turn=turn)
    with multiprocessing.get_context("fork").Pool(jobs) as pool:
        ni, nj, close = (np.concatenate(p) for p in zip(*pool.imap(outward, slabs(low, high, 20))))
    _NOW.clear()
    del zyx
    log(f"outward neighbours: {len(ni) / 1e6:.2f} M rays met another trace, {close.mean():.3f} within {GAP1:.0f} voxels; {time.time() - T0:.0f} s")
    # two points side by side on either side of the seam of the angle: their numbers differ by one turn
    seam = lambda i, j: np.concatenate([np.rint((th[j[k:k + STEP]].astype(np.float64) - th[i[k:k + STEP]]) / TURN).astype(np.int8) for k in range(0, len(i), STEP)] or [np.zeros(0, np.int8)])
    cs, ns, warm = seam(ci, cj), seam(ni, nj), None
    vi, vj, vd = (np.load(votes)[k].astype(np.int32) for k in "ijd") if votes else [np.zeros(0, np.int32)] * 3
    vs = seam(vi, vj)
    asked = lambda i, j, s: sense * (turn[i].astype(np.int32) - turn[j] - s)
    for rnd in range(splits + 1):
        na = len(first)
        key = lambda i, j, d: ((atom[i].astype(np.int64) * na + atom[j]) << 12) | (d + 2048)
        said = np.r_[key(ci, cj, asked(ci, cj, cs)), key(vi, vj, vd + asked(vi, vj, vs))]
        crossed = gather(said, np.r_[np.where(np.arange(len(ci)) < exactly, np.float32(CROSS), np.float32(NEAR)), np.full(len(vi), np.float32(OTHER))])[:2]
        del said
        rays, weight, times = gather(key(ni, nj, 1 + asked(ni, nj, ns)), np.where(close, np.float32(1), np.float32(0.25)))
        both, w, _ = gather(np.r_[crossed[0], rays], np.r_[crossed[1], weight])
        del crossed, weight
        parts = lambda k: ((k >> 12) // na, (k >> 12) % na, (k & 4095) - 2048)
        a, b, d = parts(both)
        if warm is None:
            lab, main, groups = tree_start(na, a, b, d, w)
        else:
            groups, member = csgraph.connected_components(sparse.coo_matrix((np.ones(len(a), np.int8), (a, b)), shape=(na, na)).tocsr(), directed=False)
            lab, main = warm, member == int(np.argmax(np.bincount(member, minlength=groups)))
        m = int(main.sum())
        remap = np.full(na, -1, np.int64)
        remap[main] = np.arange(m)

        def inner(k, w):                                             # the votes inside the largest group, by its own numbers
            a, b, d = parts(k)
            ok = main[a] & main[b] & (a != b)
            k, w, _ = gather((remap[a[ok]] * m + remap[b[ok]]) * 64 + np.clip(d[ok] + 32, 0, 63), w[ok])
            return (k // 64) // m, (k // 64) % m, k % 64 - 32, w

        del a, b, d
        a, b, d, w = inner(both, w)
        ra, rb, rd, rw = inner(rays, times)
        del both, rays, times
        log(f"round {rnd}: groups {groups}; the largest holds {main.mean():.3f} of the {na / 1e6:.2f} M trace pieces; votes: {len(a) / 1e6:.2f} M distinct relations; {time.time() - T0:.0f} s")
        x = lab[main]
        if warm is None:
            x = repair(m, a, b, d, w, x, sweeps=30, log=log)
        x = exact(m, a, b, d, w, x, log=log, order=(ra, rb, rw, rd), steps=(1,), tail_rel=TAIL if splits else 0.0)
        kept = float(w[x[b] - x[a] == d].sum() / w.sum())
        number = np.full(na, NONE, np.int64)
        number[main] = x
        del a, b, d, w, ra, rb, rd, rw
        if rnd == splits:
            break
        # Where the traces that cross a trace agree among themselves that it has stepped to the neighbouring sheet (3 or more
        # crossings in a row ask for the same shift), it is cut there, and all is solved again.
        a, b = atom[ci], atom[cj]
        ok = main[a] & main[b] & (a != b)
        ask = (number[b] - number[a] - asked(ci, cj, cs))[ok].astype(np.int32)
        at, ask = np.r_[ci[ok], cj[ok]], np.r_[ask, -ask]
        o = np.argsort(at, kind="stable")
        at, ask = at[o], ask[o]
        whose, med = atom[at], np.empty(len(at), np.int32)
        del a, b, ok, o
        for s in range(0, len(at), STEP):
            e, lo = min(s + STEP, len(at)), max(s - 2, 0)
            q, t = ask[lo:e + 2], whose[lo:e + 2]
            five = []
            for shift in (-2, -1, 0, 1, 2):
                same = np.roll(t, shift) == t
                if shift > 0:
                    same[:shift] = False
                if shift < 0:
                    same[shift:] = False
                five.append(np.where(same, np.roll(q, shift), q))
            med[s:e] = np.sort(np.stack(five), 0)[2][s - lo:e - lo]
        run = np.flatnonzero(np.r_[True, (whose[1:] != whose[:-1]) | (med[1:] != med[:-1])])
        size = np.diff(np.r_[run, len(at)])
        k = run[1:][(whose[run[1:]] == whose[run[1:] - 1]) & (size[1:] >= 3) & (size[:-1] >= 3)]
        cut, step = (at[k - 1] + at[k] + 1) // 2, med[k] - med[k - 1]
        log(f"round {rnd}: {len(k)} cuts in {len(np.unique(whose[k]))} traces that step to another sheet partway; {time.time() - T0:.0f} s")
        last = np.r_[cut[1:] != cut[:-1], True] if len(cut) else np.zeros(0, bool)
        place, total = cut[last], np.r_[0, np.cumsum(step[last])]
        shift = lambda p: total[np.searchsorted(place, p, side="right")]
        new = np.unique(np.r_[first, cut])
        old = atom[new]
        # a piece cut off starts with the shift its crossings asked for
        warm = np.where(number[old] > NONE, number[old] + sense * turn[new].astype(np.int64), 0) + shift(new) - shift(first[old])
        fam, first, atom = fam[old], new, owner(new, n)
        turn = turns(th, first)
        del at, ask, whose, med, run, size
    wind = np.empty(n, np.int32)
    for a in range(0, n, STEP):
        s = slice(a, a + STEP)
        x = number[atom[s]]
        wind[s] = np.where(x > NONE, x + sense * turn[s], NONE)
    ok = wind > NONE
    low, high = int(wind[ok].min()), int(wind[ok].max())
    log(f"windings {low} to {high}: {high - low + 1}; points with a number {ok.mean():.3f}; {time.time() - T0:.0f} s")
    return np.where(ok, wind, -30000).astype(np.int16), 10 - low, kept


def main(store, axis, out, sense, jobs=1, votes=None):
    sense, jobs = int(sense), int(jobs)
    os.makedirs(out, exist_ok=True)
    # Some scrolls have no tracks above or below a certain height, and every band needs some.
    low, high = json.load(open(os.path.join(store, "metadata.json")))["z"]
    z = np.fromfile(os.path.join(store, "z_bounds.i32"), "<i4")
    low, high = max(low, int(z.min())), min(high, int(z.max()) + 10)
    if not sense:                                                    # the wrong way breaks more of the votes
        middle = (low + high) // 2
        fits = {s: count(store, axis, max(low, middle - 100), min(high, middle + 100), s, jobs, 0)[2] for s in (1, -1)}
        sense = max(fits, key=fits.get)
        log(f"Winding direction {sense}: {fits[sense]:.2%} of the votes fit, the other way {fits[-sense]:.2%}")
    wind, shift, _ = count(store, axis, low, high, sense, jobs, band=os.path.join(out, f"band_{low}_{high}.npz"), votes=votes)
    np.savez(os.path.join(out, "wind.part.npz"), wind=wind, sense=sense, shift=shift)
    os.rename(os.path.join(out, "wind.part.npz"), os.path.join(out, "wind.npz"))


if __name__ == "__main__":
    main(*sys.argv[1:])
