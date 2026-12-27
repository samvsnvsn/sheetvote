"""Surface tracks: the middle line of every sheet in every 8th slice, and in every 16th plane along y and along x.

A count of the windings starts from them.  The team publishes tracks for some scrolls, made on a graphics card; this makes
them for any surface prediction, on the CPU.

    a plane of the prediction, two voxels thick, at half size -> thinned to lines -> every stretch between ends and forks
"""
from __future__ import annotations

import json
import os

import numba as nb
import numpy as np
from scipy.ndimage import label

from .parallel import forked
from .surface import load_surface
from .volume import Volume

APART = 8, 16, 16                                                # voxels between the planes along z, y, x
FIRST = 4, 0, 0                                                  # the first plane; the same planes as in the team's tracks
SHORTEST = 10                                                    # points
PIECE = 50, 80_000                                               # pixels; less is a crumb, more a solid block
_NOW = {}                                                        # what the forked workers see


@nb.njit(cache=True)
def thin(image):
    """Zhang and Suen's thinning, in place; the rim of the image must be empty.  -> pixels that are left"""
    y, x = np.nonzero(image)
    left, n = np.stack((y, x), 1), len(y)
    off = np.zeros(n, np.bool_)
    while True:
        before = n
        for turn in range(2):
            for i in range(n):
                y, x = left[i]
                up, right, down, back = image[y - 1, x], image[y, x + 1], image[y + 1, x], image[y, x - 1]
                ring = (up, image[y - 1, x + 1], right, image[y + 1, x + 1], down, image[y + 1, x - 1], back, image[y - 1, x - 1], up)
                count = steps = 0
                for k in range(8):
                    count += ring[k]
                    steps += not ring[k] and ring[k + 1]
                free = not (up and right and down) and not (right and down and back) if turn == 0 else not (up and right and back) and not (up and down and back)
                off[i] = 2 <= count <= 6 and steps == 1 and free
            kept = 0
            for i in range(n):
                if off[i]:
                    image[left[i, 0], left[i, 1]] = False
                else:
                    left[kept] = left[i]
                    kept += 1
            n = kept
        if n == before:
            return left[:n]


@nb.njit(cache=True)
def _next(image, y, x, found):
    """Pixels joined to this one; a diagonal step counts only where there is no way round it."""
    n = 0
    for dy, dx in ((-1, 0), (0, 1), (1, 0), (0, -1), (-1, 1), (1, 1), (1, -1), (-1, -1)):
        if image[y + dy, x + dx] and not (dy and dx and (image[y + dy, x] or image[y, x + dx])):
            found[n] = (y + dy, x + dx)
            n += 1
    return n


@nb.njit(cache=True)
def stretches(image, pixels, shortest):
    """The lines of a thinned image between ends and forks.  -> points one line after another, where each line ends"""
    out, ends = [], [0]
    line, seen = np.zeros((len(pixels) + 2, 2), np.int64), np.zeros(image.shape, np.bool_)
    start, ahead = np.zeros((8, 2), np.int64), np.zeros((8, 2), np.int64)
    for y, x in pixels:
        ways = _next(image, y, x, start)
        if ways == 0 or ways == 2:                               # alone, or in the middle of a line
            continue
        for way in range(ways):
            if seen[start[way, 0], start[way, 1]]:               # walked from its other end already
                continue
            line[0], line[1], n = (y, x), start[way], 2
            while True:
                more = _next(image, line[n - 1, 0], line[n - 1, 1], ahead)
                if more != 2 or n > len(pixels):
                    break
                seen[line[n - 1, 0], line[n - 1, 1]] = True
                line[n] = ahead[1] if (ahead[0] == line[n - 2]).all() else ahead[0]
                n += 1
                if line[n - 1, 0] == y and line[n - 1, 1] == x:
                    break
            if n >= shortest:
                for k in range(n):
                    out.append((line[k, 0], line[k, 1]))
                ends.append(len(out))
    return out, ends


def _plane(axis, at):
    """The prediction in two neighbouring planes, at half size."""
    bits = _NOW["surface"].bits
    if axis == 2:
        image = bits[:, :, at // 8] & 192 > 0
    else:
        image = np.unpackbits(bits[at] | bits[at + 1] if axis == 0 else bits[:, at] | bits[:, at + 1], axis=1) > 0
    if axis:
        image = image[_NOW["window"]]
    return image[::2, ::2] | image[1::2, ::2] | image[::2, 1::2] | image[1::2, 1::2]


def _lines(plane):
    axis, at = plane
    piece, _ = label(_plane(axis, at), np.ones((3, 3)))
    size = np.bincount(piece.ravel())
    good = (size >= PIECE[0]) & (size <= PIECE[1])
    good[0] = False
    if not good.any():
        return None
    image = np.pad(good[piece], 1)
    points, ends = stretches(image, thin(image), SHORTEST)
    if len(ends) == 1:
        return None
    full = np.insert(2 * (np.array(points, "i4") - 1), axis, at, axis=1)
    if axis:
        full[:, 0] += _NOW["window"].start
    return axis, full + _NOW["surface"].origin.astype("i4"), np.diff(ends)


def tracks(scroll, low, high, folder, jobs):
    """Tracks between two slices -> FOLDER/tracks.dbm.vctracks, packed as villa's convert_track_store.py does it"""
    volume = Volume(scroll.surface, 0)
    surface = load_surface(volume, volume.stored(range(low // volume.chunk, -(-high // volume.chunk))), jobs)
    if surface is None:
        raise SystemExit(f"{scroll.name}: no surface between slices {low} and {high}")
    first = surface.origin
    window = slice(max(0, (low - first[0]) // 2 * 2), min(surface.shape[0], -((first[0] - high) // 2) * 2))
    _NOW.update(surface=surface, window=window)
    planes = [(axis, at) for axis in range(3) for at in range((FIRST[axis] - first[axis]) % APART[axis], surface.shape[axis], APART[axis])
              if axis or low <= first[0] + at < high]
    thin(np.zeros((3, 3), bool)), stretches(np.zeros((3, 3), bool), np.zeros((0, 2), "i8"), SHORTEST)   # compiled once, before the fork
    with forked(jobs) as pool:
        found = [lines for lines in pool.imap(_lines, planes, 4) if lines]
    if not found:
        raise SystemExit(f"{scroll.name}: no sheet long enough for a track between slices {low} and {high}")
    _NOW.clear()                                                 # as in atlas.py: whoever calls this needs the memory for the count
    axis = np.repeat([lines[0] for lines in found], [len(lines[2]) for lines in found])
    points, count = np.concatenate([lines[1] for lines in found]).astype("<i4"), np.concatenate([lines[2] for lines in found])
    ends = np.r_[0, np.cumsum(count)]
    step = np.r_[np.sqrt((np.diff(points, axis=0).astype("f4") ** 2).sum(1)), 0]
    step[ends[1:] - 1] = 0
    height = [f.reduceat(points[:, 0], ends[:-1]) for f in (np.minimum, np.maximum)]
    store = os.path.join(folder, "tracks.dbm.vctracks")
    os.makedirs(store, exist_ok=True)
    for name, data in {"coordinates.i32": points, "offsets.i64": ends.astype("<i8"), "z_bounds.i32": np.stack(height, 1).astype("<i4"),
                       "family_codes.i8": (axis > 0).astype("i1"), "arclengths.f64": np.add.reduceat(step, ends[:-1]).astype("<f8"),
                       "source_ids.u64": np.arange(len(count), dtype="<u8")}.items():
        data.tofile(os.path.join(store, name))
    with open(os.path.join(store, "metadata.json"), "w") as file:
        json.dump(dict(track_count=len(count), point_count=len(points), version=1, source=scroll.surface, z=[low, high]), file)
    return store
