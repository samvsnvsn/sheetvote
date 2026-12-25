"""A small compiled sheet tracer: one core, no graphics card, a few seconds for up to 7 cm2.

It grows a square net of nodes, 12 voxels apart, over the binary surface prediction.  Every wave adds the free
neighbours of the net: a plane is fitted to the nodes around each of them, the prediction is read along the normal of
that plane, and the nearest clear maximum gives the height.  A new node must also be connected with its neighbours
through predicted surface.  Springs keep the distances between the nodes; every eighth wave the whole net is laid on
the prediction again.  The tracer makes mistakes like every other one: where two sheets touch it may climb from one to
the other.  That is why its results are only votes (see votes.py), never an answer.
"""
from __future__ import annotations

import numba as nb
import numpy as np
from scipy.ndimage import binary_closing, distance_transform_edt, gaussian_filter

NODE = 12.0                                                      # voxels between two nodes
REACH = 3                                                        # nodes to each side for the plane fit
BAND, EVERY, PASSES = 12, 8, 6                                   # waves that still move; full settling; spring passes
_k = np.exp(-0.5 * (np.arange(-6, 7) / 1.4) ** 2)
KERNEL = (_k / _k.sum()).astype("f8")
NEIGHBOURS = np.array(sorted(((y, x) for y in range(-2, 3) for x in range(-2, 3) if y or x), key=lambda j: j[0] ** 2 + j[1] ** 2))
BETWEEN = np.linspace(0.15, 0.85, 6)
SPRINGS = np.array([(0, 1), (1, 0), (1, 1), (1, -1), (0, 2), (2, 0), (1, 2), (2, 1), (1, -2), (2, -1)])
jit = nb.njit(cache=True, nogil=True)


@jit
def trilinear(bits, z, y, x):
    """The prediction (0 to 255) at a point of the bit volume, 0 outside."""
    nz, ny, nx = bits.shape[0], bits.shape[1], bits.shape[2] * 8
    if not (z >= 0 and y >= 0 and x >= 0):
        return 0.0
    i, j, k = int(z), int(y), int(x)
    if i >= nz - 1 or j >= ny - 1 or k >= nx - 1:
        return 0.0
    f, g, h = z - i, y - j, x - k
    b, m = k >> 3, 7 - (k & 7)
    c, l = (b, m - 1) if m else (b + 1, 7)
    return 255.0 * (
        (1 - f) * ((1 - g) * ((1 - h) * (bits[i, j, b] >> m & 1) + h * (bits[i, j, c] >> l & 1))
                   + g * ((1 - h) * (bits[i, j + 1, b] >> m & 1) + h * (bits[i, j + 1, c] >> l & 1)))
        + f * ((1 - g) * ((1 - h) * (bits[i + 1, j, b] >> m & 1) + h * (bits[i + 1, j, c] >> l & 1))
               + g * ((1 - h) * (bits[i + 1, j + 1, b] >> m & 1) + h * (bits[i + 1, j + 1, c] >> l & 1))))


@jit
def height(bits, origin, p, n, limit, row, smooth_row, kernel):
    """Height of the nearest clear layer above or below p along n, nan if there is none within ``limit`` voxels.

    A layer is a maximum of the smoothed profile that stands out by at least 0.2; two layers at nearly the same
    distance give nan, because the choice would be a guess.
    """
    for j in range(37):
        s = -9 + 0.5 * j
        row[j] = trilinear(bits, p[0] + s * n[0] - origin[0], p[1] + s * n[1] - origin[1], p[2] + s * n[2] - origin[2]) / 255.0
    for j in range(37):
        v = 0.0
        for m in range(13):
            k = j + m - 6
            if k < 0:
                k = -k - 1
            elif k > 36:
                k = 73 - k
            v += kernel[m] * row[k]
        smooth_row[j] = v * 4
    nearest, second = 99.0, 99.0
    i = 1
    while i < 36:
        if smooth_row[i - 1] < smooth_row[i]:
            e = i + 1
            while e < 36 and smooth_row[e] == smooth_row[i]:
                e += 1
            if smooth_row[e] < smooth_row[i]:                    # a maximum, possibly flat, from i to e - 1
                c = (i + e - 1) // 2
                top = smooth_row[c]
                left = right = top
                k = c
                while k >= 0 and smooth_row[k] <= top:
                    left = min(left, smooth_row[k])
                    k -= 1
                k = c
                while k <= 36 and smooth_row[k] <= top:
                    right = min(right, smooth_row[k])
                    k += 1
                if top - max(left, right) >= 0.2:
                    s = -9 + 0.5 * c
                    if abs(s) < abs(nearest):
                        nearest, second = s, nearest
                    elif abs(s) < abs(second):
                        second = s
                i = e
        i += 1
    if abs(nearest) <= limit and (second == 99.0 or abs(second) - abs(nearest) > 1.5):
        return nearest
    return np.nan


@jit
def heights(bits, origin, points, normals, limit, kernel):
    out, row, smooth_row = np.empty(len(points)), np.empty(37), np.empty(37)
    for i in range(len(points)):
        out[i] = height(bits, origin, points[i], normals[i], limit, row, smooth_row, kernel)
    return out


def smooth(values, mask, sigma):
    return gaussian_filter(np.where(mask, values, 0.0), sigma) / np.maximum(gaussian_filter(mask.astype(float), sigma), 1e-6)


def settle(bits, origin, net, limit, rounds=3):
    """Lay a net (rows, columns, zyx; nan = none) on the nearest layer of the prediction."""
    ok = np.isfinite(net[..., 0])
    for _ in range(rounds):
        w = np.maximum(gaussian_filter(ok.astype(float), 0.8), 1e-6)
        q = np.stack([gaussian_filter(np.where(ok, net[..., k], 0.0), 0.8) / w for k in range(3)], -1)
        n = np.cross(np.gradient(q, axis=0), np.gradient(q, axis=1))
        w = np.maximum(gaussian_filter(ok.astype(float), 1.5), 1e-6)
        n = np.stack([gaussian_filter(np.where(ok, n[..., k], 0.0), 1.5) / w for k in range(3)], -1)
        n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)
        t = np.full(ok.shape, np.nan)
        t[ok] = heights(bits, origin, q[ok], n[ok], limit, KERNEL)
        hit = np.isfinite(t)
        net = np.where(ok[..., None], q + smooth(np.where(hit, t, 0), hit, 1.2)[..., None] * n, np.nan)
    return net


@jit
def _springs(points, known, normals, times, springs, moving):
    rows, columns = known.shape
    pull, count = np.zeros((rows, columns, 3)), np.zeros((rows, columns))
    length = np.sqrt((springs[:, 0] ** 2 + springs[:, 1] ** 2).astype(np.float64)) * NODE
    for _ in range(times):
        pull[:] = 0
        count[:] = 0
        for i in range(rows):
            for j in range(columns):
                if not known[i, j]:
                    continue
                for s in range(len(springs)):
                    y, x = i + springs[s, 0], j + springs[s, 1]
                    if y >= rows or x < 0 or x >= columns or not known[y, x] or not (moving[i, j] or moving[y, x]):
                        continue
                    d0, d1, d2 = points[y, x, 0] - points[i, j, 0], points[y, x, 1] - points[i, j, 1], points[y, x, 2] - points[i, j, 2]
                    m = (1 - length[s] / max(np.sqrt(d0 * d0 + d1 * d1 + d2 * d2), 1e-6)) / 2
                    pull[i, j, 0] += m * d0
                    pull[i, j, 1] += m * d1
                    pull[i, j, 2] += m * d2
                    pull[y, x, 0] -= m * d0
                    pull[y, x, 1] -= m * d1
                    pull[y, x, 2] -= m * d2
                    count[i, j] += 1
                    count[y, x] += 1
        for i in range(rows):
            for j in range(columns):
                if not moving[i, j]:
                    continue
                f = 1.6 / max(count[i, j], 1.0)
                d0, d1, d2 = f * pull[i, j, 0], f * pull[i, j, 1], f * pull[i, j, 2]
                k = d0 * normals[i, j, 0] + d1 * normals[i, j, 1] + d2 * normals[i, j, 2]
                points[i, j, 0] += d0 - k * normals[i, j, 0]     # only inside the sheet, never across it
                points[i, j, 1] += d1 - k * normals[i, j, 1]
                points[i, j, 2] += d2 - k * normals[i, j, 2]


def relax(points, known, times, moving):
    w = np.maximum(gaussian_filter(known.astype(float), 1.0), 1e-6)
    q = np.stack([gaussian_filter(np.where(known, points[..., k], 0.0), 1.0) / w for k in range(3)], -1)
    n = np.cross(np.gradient(q, axis=0), np.gradient(q, axis=1))
    n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)
    _springs(points, known, n, times, SPRINGS, moving)


@jit
def _solve3(a, r):
    d = (a[0, 0] * (a[1, 1] * a[2, 2] - a[1, 2] * a[2, 1]) - a[0, 1] * (a[1, 0] * a[2, 2] - a[1, 2] * a[2, 0])
         + a[0, 2] * (a[1, 0] * a[2, 1] - a[1, 1] * a[2, 0]))
    inv = np.empty((3, 3))
    inv[0, 0] = a[1, 1] * a[2, 2] - a[1, 2] * a[2, 1]
    inv[0, 1] = a[0, 2] * a[2, 1] - a[0, 1] * a[2, 2]
    inv[0, 2] = a[0, 1] * a[1, 2] - a[0, 2] * a[1, 1]
    inv[1, 0] = a[1, 2] * a[2, 0] - a[1, 0] * a[2, 2]
    inv[1, 1] = a[0, 0] * a[2, 2] - a[0, 2] * a[2, 0]
    inv[1, 2] = a[0, 2] * a[1, 0] - a[0, 0] * a[1, 2]
    inv[2, 0] = a[1, 0] * a[2, 1] - a[1, 1] * a[2, 0]
    inv[2, 1] = a[0, 1] * a[2, 0] - a[0, 0] * a[2, 1]
    inv[2, 2] = a[0, 0] * a[1, 1] - a[0, 1] * a[1, 0]
    out = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            for k in range(3):
                out[i, j] += inv[i, k] * r[k, j]
    return out / d


@jit
def _cross(a, b):
    return np.array([a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]])


@jit
def one_wave(bits, origin, points, known, made, failed, turn_re, turn_im, kernel, neighbours, between):
    """Try every free neighbour of the net.  -> number of nodes added, -1 when nothing is left to try.

    ``made`` marks nodes that were bridged over a small gap in the prediction instead of being seen in it.
    """
    size = known.shape[0]
    rim = []
    for i in range(REACH + 1, size - REACH - 1):
        for j in range(REACH + 1, size - REACH - 1):
            if known[i, j] or failed[i, j] >= 3:
                continue
            if (known[i - 1, j - 1] or known[i - 1, j] or known[i - 1, j + 1] or known[i, j - 1] or known[i, j + 1]
                    or known[i + 1, j - 1] or known[i + 1, j] or known[i + 1, j + 1]):
                rim.append((i, j))
    if not len(rim):
        return -1

    # 1. a plane through the nodes around the place; its axes are pulled gently towards the scroll axis
    place, guess, normal = [], np.empty((len(rim), 3)), np.empty((len(rim), 3))
    a, r = np.empty((3, 3)), np.empty((3, 3))
    for (i, j) in rim:
        s = sy = sx = syy = sxx = sxy = 0.0
        r[:] = 0
        for y in range(-REACH, REACH + 1):
            for x in range(-REACH, REACH + 1):
                if known[i + y, j + x]:
                    s += 1
                    sy += y
                    sx += x
                    syy += y * y
                    sxx += x * x
                    sxy += x * y
                    for k in range(3):
                        v = points[i + y, j + x, k]
                        r[0, k] += v * y
                        r[1, k] += v * x
                        r[2, k] += v
        if s < 8:
            continue
        a[0, 0] = syy + 1e-3
        a[0, 1] = a[1, 0] = sxy
        a[0, 2] = a[2, 0] = sy
        a[1, 1] = sxx + 1e-3
        a[1, 2] = a[2, 1] = sx
        a[2, 2] = s + 1e-3
        z = _solve3(a, r)
        u, v = z[0].copy(), z[1].copy()
        lu, lv = np.sqrt((u * u).sum()), np.sqrt((v * v).sum())
        if not (abs(lu / NODE - 1) < 0.5 and abs(lv / NODE - 1) < 0.5 and abs((u * v).sum()) < 0.6 * lu * lv) and s < 14:
            continue
        u /= lu
        v /= lv
        c, d = u + v, u - v
        c /= np.sqrt((c * c).sum())
        d /= np.sqrt((d * d).sum())
        u, v = (c + d) / 2 ** 0.5, (c - d) / 2 ** 0.5
        m = _cross(u, v)
        w = -m[0] * m
        w[0] += 1
        h = np.sqrt((w * w).sum())
        w /= max(h, 1e-9)
        h = 0.6 * min(1.0, max(0.0, (h - 0.3) / 0.4))
        e = _cross(m, w)
        u = (1 - h) * u + h * (turn_re * w + turn_im * e)
        u -= (u * m).sum() * m
        u *= NODE / max(np.sqrt((u * u).sum()), 1e-9)
        v = _cross(m, u)
        g = len(place)
        guess[g] = (r[2] - sy * u - sx * v) / s
        normal[g] = _cross(u, v) / NODE ** 2
        place.append((i, j))
    if not len(place):
        return -1

    # 2. the height of the prediction at every place, smoothed along the rim
    total = len(place)
    seen = heights(bits, origin, guess[:total], normal[:total], 4.0, kernel)
    seen_map = np.full((size, size), np.nan)
    for g in range(total):
        seen_map[place[g]] = seen[g]
    lift, add, full = np.zeros(total), np.zeros(total, np.uint8), 0.0
    for y in range(-4, 5):
        for x in range(-4, 5):
            full += np.exp(-0.5 * (y * y + x * x))
    for g in range(total):
        i, j = place[g]
        s0 = s1 = 0.0
        for y in range(max(-4, -i), min(5, size - i)):
            for x in range(max(-4, -j), min(5, size - j)):
                v0 = seen_map[i + y, j + x]
                if v0 == v0:
                    w0 = np.exp(-0.5 * (y * y + x * x))
                    s0 += w0
                    s1 += w0 * v0
        lift[g] = s1 / s0 if s0 / full >= 0.02 else 0.0

        # 3. is the straight way to the nodes nearby inside predicted surface?
        hit = seen[g] == seen[g] and abs(seen[g] - lift[g]) < 2.5
        b = guess[g] + lift[g] * normal[g]
        asked = good = 0
        for q in range(len(neighbours)):
            y, x = i + neighbours[q, 0], j + neighbours[q, 1]
            if asked < 6 and known[y, x] and not made[y, x]:
                asked += 1
                on = 0
                for t in range(6):
                    f = between[t]
                    on += trilinear(bits, b[0] * (1 - f) + points[y, x, 0] * f - origin[0],
                                    b[1] * (1 - f) + points[y, x, 1] * f - origin[1],
                                    b[2] * (1 - f) + points[y, x, 2] * f - origin[2]) > 40
                good += on > 4
        joined = good / asked if asked else np.nan
        if hit and asked and joined < 0.5:
            hit = False
        if hit:
            add[g] = 1
            continue

        # 4. nothing seen here: bridge the gap if enough really seen nodes are close
        real = every = 0
        close = False
        for y in range(-3, 4):
            for x in range(-3, 4):
                if known[i + y, j + x]:
                    every += 1
                    if not made[i + y, j + x]:
                        real += 1
                        close = close or y * y + x * x <= 4
        if close and real / max(every, 1) > 0.7 and not (asked and joined < 0.5):
            add[g] = 2
    added = 0
    for g in range(total):
        i, j = place[g]
        if add[g]:
            for k in range(3):
                points[i, j, k] = guess[g, k] + lift[g] * normal[g, k]
            known[i, j] = True
            made[i, j] = add[g] == 2
            added += 1
        else:
            failed[i, j] += 1
    return added


@jit
def _fill(points, full, hole, times):
    """Smooth filling of small holes from their rim."""
    rows, columns = full.shape
    out = points.copy()
    for _ in range(times):
        for i in range(rows):
            for j in range(columns):
                if hole[i, j]:
                    s, v0, v1, v2 = 0, 0.0, 0.0, 0.0
                    for y in range(max(0, i - 1), min(rows, i + 2)):
                        for x in range(max(0, j - 1), min(columns, j + 2)):
                            if full[y, x]:
                                s += 1
                                v0 += points[y, x, 0]
                                v1 += points[y, x, 1]
                                v2 += points[y, x, 2]
                    s = max(s, 1)
                    out[i, j, 0] = v0 / s
                    out[i, j, 1] = v1 / s
                    out[i, j, 2] = v2 / s
        for i in range(rows):
            for j in range(columns):
                if hole[i, j]:
                    points[i, j, 0] = out[i, j, 0]
                    points[i, j, 1] = out[i, j, 1]
                    points[i, j, 2] = out[i, j, 2]


def seed_net(centre, across, up):
    """A flat net of 9 x 9 nodes around a point; ``across`` = direction across the sheet, ``up`` = along the axis."""
    s = (np.arange(9) - 4) * NODE
    return centre + s[:, None, None] * up + s[None, :, None] * np.cross(across, up)


def grow(bits, seed, cells=110, origin=np.zeros(3)):
    """Grow a net from ``seed`` (rows, columns, zyx) by up to ``cells`` nodes to each side.

    -> net (rows, columns, zyx; nan = none), mask of bridged or filled nodes
    """
    origin = np.asarray(origin, float)
    size = 2 * cells + max(seed.shape[:2])
    seed = settle(bits, origin, seed, 5.0)
    u, v = np.gradient(seed, axis=0), np.gradient(seed, axis=1)
    n = np.cross(u, v)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    up = np.array([1.0, 0, 0]) - n[..., :1] * n
    up /= np.linalg.norm(up, axis=-1, keepdims=True)
    u /= np.linalg.norm(u, axis=-1, keepdims=True)
    turn = np.nanmean((u * up).sum(-1)) + 1j * np.nanmean((u * np.cross(n, up)).sum(-1))
    turn /= abs(turn)                                            # the angle between the rows of the net and the axis

    points, known = np.zeros((size, size, 3)), np.zeros((size, size), bool)
    made, failed, born = known.copy(), np.zeros((size, size), np.int64), np.full((size, size), -99)
    c = [(size - k) // 2 for k in seed.shape[:2]]
    w = slice(c[0], c[0] + seed.shape[0]), slice(c[1], c[1] + seed.shape[1])
    ok = np.isfinite(seed[..., 0])
    points[w][ok] = seed[ok]
    known[w] = ok
    idle = 0
    for wave in range(4 * cells):
        idle += 1
        if idle > 5:
            break
        before = known.copy()
        added = one_wave(bits, origin, points, known, made, failed, turn.real, turn.imag, KERNEL, NEIGHBOURS, BETWEEN)
        if added < 0:
            break
        if not added:
            continue
        idle = 0
        i, j = np.nonzero(known.any(1))[0], np.nonzero(known.any(0))[0]
        w = slice(i[0] - 3, i[-1] + 4), slice(j[0] - 3, j[-1] + 4)
        born[known & ~before] = wave
        settling = wave % EVERY == EVERY - 1
        moving = known[w].copy() if settling else known[w] & (born[w] > wave - BAND)
        q = points[w].copy()
        relax(q, known[w], PASSES, moving)
        points[w] = q
        if settling:
            points[w] = np.nan_to_num(settle(bits, origin, np.where(known[w][..., None], points[w], np.nan), 4.0, 1))

    keep = known & (distance_transform_edt(~(known & ~made)) <= 1.5)
    i = np.argwhere(keep)
    c = slice(max(0, i[:, 0].min() - 3), i[:, 0].max() + 4), slice(max(0, i[:, 1].min() - 3), i[:, 1].max() + 4)
    keep, points, made = keep[c], points[c], made[c]
    full = binary_closing(np.pad(keep, 7), np.ones((7, 7)))[7:-7, 7:-7] | keep
    hole = full & ~keep
    q = np.stack([smooth(points[..., k], keep, 2.0) for k in range(3)], -1)
    q[keep] = points[keep]
    _fill(q, full, hole, 80)
    return settle(bits, origin, np.where(full[..., None], q, np.nan), 4.0, 2), (made & keep) | hole
