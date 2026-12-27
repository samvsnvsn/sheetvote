"""How many windings lie between patches, told to a spiral fit, but never across a place where the count contradicts itself.

The count gives every patch one number.  Outwards along a ray that number has to grow from sheet to sheet.  Where the next sheet
carries the same number again, the count has lost a winding, and every distance told across that place is wrong by one.
link_windings.py of OneSheet takes one patch for each number from a ray and does not notice.  Here the ray is cut there, also when
it misses one of the two sheets and only a ray close by has met both.
"""
from __future__ import annotations

import csv
import json
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from . import tifxyz
from .parallel import forked

TURN = 2 * np.pi
AROUND = 16.0                                                    # voxels; a ray meets a patch in the plane through its vertices this close
ROUGH = 4.0                                                      # voxels; no plane where the vertices lie farther from it
SAME = 8.0                                                       # voxels; patches with one number this close are one sheet
CLOSE = 20.0                                                     # voxels; what rays this close saw counts too
MOST = 12                                                        # patches told by one ray
PARTS = 64                                                       # of the work, each with its own random numbers
_NOW = {}


def polar(file, zyx):
    """Angle around the middle line, and distance from it."""
    line = np.array([[p[k] for k in "zyx"] for p in json.loads(file.read_text())["control_points"]])
    y, x = (zyx[:, k] - np.interp(zyx[:, 0], line[:, 0], line[:, k]) for k in (1, 2))
    return np.arctan2(y, x), np.hypot(y, x)


def _near(angle, middle):
    """The same angle, less than half a turn from ``middle``."""
    return middle + (angle - middle + np.pi) % TURN - np.pi


def _meet(height, direction):
    """What a ray goes through, outwards: distance, number, slopes of the distance along the winding and up the scroll, a vertex close by."""
    points, owner, angle, radius = (_NOW[k] for k in ("points", "owner", "angle", "radius"))
    a, b = np.searchsorted(_NOW["height"], (height - AROUND, height + AROUND))
    aside = _near(angle[a:b] - direction, 0.0) * radius[a:b]
    at = np.flatnonzero(np.abs(aside) < AROUND)
    aside, at = aside[at], at + a
    above = points[at, 0] - height
    patch, own, size = np.unique(owner[at], return_inverse=True, return_counts=True)
    count = lambda what: np.bincount(own, what, len(patch))
    mean = count(radius[at]) / size                              # a plane through the vertices of every patch, by least squares
    rest, base = radius[at] - mean[own], np.stack([np.ones(len(at)), aside, above])
    square = np.array([[count(p * q) for q in base] for p in base]).reshape(3, 3, -1).transpose(2, 0, 1) + 0.01 * np.eye(3)
    plane = np.linalg.solve(square, np.array([count(p * rest) for p in base]).reshape(3, -1).T[..., None])[..., 0]
    off = np.sqrt(count((rest - (plane[own] * base.T).sum(1)) ** 2) / size)
    inside = np.all([count(side) > 0 for side in (aside < 0, aside > 0, above < 0, above > 0)], 0)
    good = np.flatnonzero(inside & (size >= 4) & (off < ROUGH))
    order = np.lexsort((np.abs(aside) + np.abs(above), own))     # the first of every patch is the closest one
    vertex = at[order[np.searchsorted(own[order], good)]]
    middle = _NOW["middle"][patch[good]]
    number = _NOW["number"][patch[good]] + _NOW["sense"] * np.rint((_near(direction, middle) - direction) / TURN).astype(int)
    distance = plane[good, 0] + mean[good]
    outwards = np.argsort(distance, kind="stable")
    return distance[outwards], number[outwards], plane[good, 1:][outwards], vertex[outwards]


def _sheets(distance, number):
    """Patches with one number at one place are one sheet: lists of positions, outwards."""
    sheets = []
    for i in range(len(number)):
        for sheet in sheets[::-1][:4]:
            if number[sheet[-1]] == number[i] and distance[i] - distance[sheet[0]] <= SAME:
                sheet.append(i)
                break
        else:
            sheets.append([i])
    return sorted(sheets, key=lambda sheet: distance[sheet].mean())


def _rays(seed):
    """Random rays: what they met, and where the number did not grow."""
    random, met, broken = np.random.default_rng(seed), [], []
    for _ in range(_NOW["rays"]):
        height, direction = random.uniform(_NOW["low"] + 10, _NOW["high"] - 10), random.uniform(-np.pi, np.pi)
        distance, number, slope, vertex = _meet(height, direction)
        sheets = _sheets(distance, number)
        if len(sheets) < 2:
            continue
        distance, slope = (np.array([v[s].mean(0) for s in sheets]) for v in (distance, slope))
        number, vertex = (np.array([v[s[0]] for s in sheets]) for v in (number, vertex))
        met.append((height, direction, distance, number, vertex))
        for i in np.flatnonzero(np.diff(number) < 1):
            broken.append((height, direction, distance[i], distance[i + 1], *slope[i], *slope[i + 1]))
    return met, np.array(broken, float).reshape(-1, 8)


def _contradicted(height, direction, distance, broken):
    """For each step from sheet to sheet of a ray: did this ray or one close by see the count contradict itself there?"""
    a, b = np.searchsorted(broken[:, 0], (height - CLOSE, height + CLOSE))
    spot = broken[a:b]
    aside = _near(direction - spot[:, 1], 0.0) * spot[:, 2:4].mean(1)
    spot, aside = spot[np.abs(aside) < CLOSE], aside[np.abs(aside) < CLOSE]
    up = height - spot[:, 0]
    low, high = (spot[:, 2 + k] + spot[:, 4 + 2 * k] * aside + spot[:, 5 + 2 * k] * up for k in (0, 1))     # both sheets, followed to this ray
    shared = np.minimum(high[None], distance[1:, None]) - np.maximum(low[None], distance[:-1, None])
    return (shared > 0.5 * np.minimum(high - low, np.diff(distance)[:, None])).any(1)


def tell(folder, sense, *, rays=30000, jobs=8):
    """FOLDER/patches with their numbers in FOLDER/linked/patches.csv -> FOLDER/linked/drawn_control_points.json for fit_spiral.py"""
    with open(folder / "linked/patches.csv", newline="") as file:
        numbers = {row["patch"]: int(row["winding"]) for row in csv.DictReader(file) if row["used"] == "1"}
    if not numbers:
        raise SystemExit("not one patch agrees with the count of the windings, so nothing can be told")
    with ThreadPoolExecutor(8) as pool:
        nets = list(pool.map(lambda name: tifxyz.read_tifxyz(folder / "patches" / name)[0].astype("f4"), numbers))
    nets = [net[np.isfinite(net[..., 0])] for net in nets]
    points, owner = np.concatenate(nets), np.repeat(np.arange(len(nets)), [len(net) for net in nets])
    order = np.argsort(points[:, 0], kind="stable")
    points, owner = points[order], owner[order]
    angle, radius = polar(folder / "axis.json", points)
    middle = np.arctan2(np.bincount(owner, np.sin(angle)), np.bincount(owner, np.cos(angle)))
    _NOW.update(points=points, height=points[:, 0].astype(float), owner=owner, angle=angle, radius=radius, middle=middle, number=np.array(list(numbers.values())), sense=sense,
                low=points[0, 0], high=points[-1, 0], rays=-(-2 * rays // PARTS))              # twice as many look as tell
    with forked(jobs) as pool:
        parts = pool.map(_rays, range(PARTS), 1)
    broken = np.concatenate([p[1] for p in parts])
    broken = broken[np.argsort(broken[:, 0], kind="stable")]
    random, now, told, seen, cut = np.random.default_rng(1), int(time.time() * 1000), {}, 0, 0
    for height, direction, distance, number, vertex in (ray for part in parts for ray in part[0]):
        if len(told) == rays:
            break
        seen += 1
        stop = _contradicted(height, direction, distance, broken) | (np.diff(number) < 1)
        cut += stop.any()
        stretches = [s for s in np.split(np.arange(len(number)), np.flatnonzero(stop) + 1) if len(s) > 1]
        if not stretches:
            continue
        share = np.array([len(s) for s in stretches])
        chosen = random.permutation(stretches[random.choice(len(stretches), p=share / share.sum())])[:MOST]     # near and far, in any order
        told[str(len(told))] = dict(
            name=f"lattice_{len(told):06d}", color=[0.2, 0.6, 1.0], metadata=dict(winding_is_absolute=False),
            points={str(MOST * len(told) + i): dict(p=points[vertex[s]][::-1].tolist(), wind_a=float(number[s]), creation_time=now) for i, s in enumerate(chosen)})
    if not told:
        raise SystemExit("no ray meets two patches; the window is too low or holds too few patches to tell the fit anything")
    (folder / "linked/drawn_control_points.json").write_text(json.dumps(dict(vc_pointcollections_json_version="1", collections=told)))
    print(f"{len(told)} rays through {len(numbers)} pieces; the count contradicts itself "
          f"{len(broken) / max(sum(len(part[0]) for part in parts), 1):.2f} times a ray, {100 * cut / max(seen, 1):.0f} % of the rays were cut there", flush=True)
