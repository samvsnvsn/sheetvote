"""What others and we have published already, in place of new tracings and a new count: a fit input in minutes, not hours.

Finished windings are one tifxyz surface each, the number in the name (w012), one turn from the first column to the last, the numbers
growing outwards.  sheetwalk (https://github.com/musicowololo-source/sheetwalk) has published those of 21 whole scrolls.  They are
turned into a count in the form of lattice-unroll, so everything that comes after the count stays as it is.
"""
from __future__ import annotations

import csv
import json
import re
import shutil
import tarfile
import urllib.error
import urllib.request
import zipfile
from contextlib import nullcontext
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

from . import tifxyz
from .links import TURN, polar
from .parallel import forked

FINE = 3.0                                                       # voxels, the finest pattern of points on the surfaces
MARGIN = 20                                                      # slices above and below the window
CLOSE = 10                                                       # voxels, less than from one winding to the next but one
FLAT = 18                                                        # slices that count as one height
HOLE = 3                                                         # columns
RELEASES = dict(                                                 # both CC BY-NC 4.0
    patches="https://github.com/samvsnvsn/sheetvote/releases/download/patches-v1/{}_s2.zip",
    windings="https://github.com/musicowololo-source/sheetwalk/releases/download/scrolls-1.1.0/{}-windings.tar.xz")
_NOW = {}


def download(kind, scroll, out):
    """What is published for a scroll, once: our patches -> OUT/patches.zip, sheetwalk's windings without their extra maps -> OUT/sheetwalk"""
    url, target = RELEASES[kind].format(scroll), out / dict(patches="patches.zip", windings="sheetwalk")[kind]
    if target.exists():
        return target
    print(f"fetching {url}", flush=True)
    part = target.with_suffix(".part")
    try:
        with urllib.request.urlopen(url) as answer:
            if kind == "patches":
                with open(part, "wb") as file:
                    shutil.copyfileobj(answer, file)
                if not zipfile.is_zipfile(part):                 # its table of contents stands at the end
                    raise SystemExit(f"{url} stopped half way, please start again")
            else:
                shutil.rmtree(part, ignore_errors=True)          # of a run that was stopped here
                with tarfile.open(fileobj=answer, mode="r|xz") as archive:
                    for member in archive:
                        folder, name = Path(member.name).parent.name, Path(member.name).name
                        if re.fullmatch(r"w\d+", folder) and name in ("x.tif", "y.tif", "z.tif", "meta.json"):
                            (part / folder).mkdir(parents=True, exist_ok=True)
                            (part / folder / name).write_bytes(archive.extractfile(member).read())
    except urllib.error.HTTPError as error:
        raise SystemExit(f"{url}: {error}") from None
    part.rename(target)
    return target


def same_scan(folder, volume):
    """Our patches and sheetwalk's windings say which scan they lie in; those of another one would make a wrong input without a word."""
    meta = json.loads((folder / "meta.json").read_text())
    named = meta.get("volume_uuid") or meta.get("volume")
    if named and str(named) != volume:
        raise SystemExit(f"{folder} lies in scan {named}, not in {volume}")


def published(source, low, high, target, level, volume):
    """The patches that reach into the window: from a zip of the release, or from a folder that `sheetvote export` made."""
    source, factor = Path(source), 2 ** level                    # they are in full voxels of the scan
    with zipfile.ZipFile(source) if source.is_file() else nullcontext() as archive:
        table = archive.read("patches.csv").decode() if archive else (source / "patches.csv").read_text()
        names = [row["name"] for row in csv.DictReader(table.splitlines()) if float(row["z_high"]) >= low * factor and float(row["z_low"]) < high * factor]
        if not names:
            raise SystemExit(f"{source}: no patch between slices {low} and {high}")
        shutil.rmtree(target, ignore_errors=True)                # of a run that was stopped here
        if archive:
            archive.extractall(target, [f"{name}/{file}" for name in names for file in ("x.tif", "y.tif", "z.tif", "meta.json")])
        else:
            for name in names:
                shutil.copytree(source / name, target / name, dirs_exist_ok=True)
    same_scan(target / names[0], volume)
    for name in names if factor > 1 else ():
        net, meta = tifxyz.read_tifxyz(target / name)
        spacing = 1 / meta["scale"][0]
        tifxyz.write_tifxyz(target, name, tifxyz.tifxyz_files(net / factor, spacing=spacing / factor, um=1e4 * (meta["area_cm2"] / meta["area_vx2"]) ** 0.5 * factor))
    print(f"{len(names)} published patches", flush=True)


def _rows(number):
    """The part of a winding that lies in the window, and a little more."""
    net, meta = tifxyz.read_tifxyz(_NOW["files"][number])
    height = net[..., 0]
    return net[((height > _NOW["low"] - 2 * MARGIN) & (height < _NOW["high"] + 2 * MARGIN)).any(1)], 1 / meta["scale"][0]


def _angle(net):
    ok, angle = np.isfinite(net[..., 0]), np.full(net.shape[:2], np.nan)
    angle[ok] = polar(_NOW["middle"], net[ok])[0] / TURN
    return angle


def _begins(number):
    """Which way the angle runs along the columns, and at which angle the winding begins (by all its points, as if the angle grew evenly)."""
    net, _ = _rows(number)
    if len(net) < 4:
        return 0.0, 0j
    angle, share = _angle(net), np.linspace(0, 1, net.shape[1])
    way = np.sign(np.nanmedian((np.diff(angle, axis=1) + 0.5) % 1 - 0.5))
    begin = angle - way * share
    return way, np.exp(1j * TURN * begin[np.isfinite(begin)]).sum()


def _meets(pair):
    """How many points at the end of one winding lie on the first part of another one."""
    end, start = (_rows(number)[0] for number in pair)
    last = np.where(np.isfinite(end[..., 0]), np.arange(end.shape[1]), -1).max(1, initial=-1)
    whole = last > 0.95 * end.shape[1]                           # a row whose end is torn off says nothing
    end, start = end[whole, last[whole]], start[:, :start.shape[1] // 5 + 2]
    start = start[np.isfinite(start[..., 0])]
    return (cKDTree(start).query(end)[0] < CLOSE).sum() if len(start) and len(end) else 0


def _turns(net):
    """The turns since a finished winding began, about 0 to 1, at every node.  They are followed at one height, where it is one turn from the
    seam to the seam.  Along a row it can be two: rows climb, and parts from different heights may lie side by side in one row."""
    row, column = np.nonzero(np.isfinite(net[..., 0]))
    line = np.rint(net[row, column, 0] / FLAT)
    order = np.lexsort((column, line))
    row, column, line = row[order], column[order], line[order]
    turn = np.unwrap(_NOW["way"] * (polar(_NOW["middle"], net[row, column])[0] / TURN - _NOW["begin"]), period=1)
    first = np.flatnonzero(np.r_[True, (np.diff(line) != 0) | (np.diff(column) > HOLE)])      # a stretch without a hole begins
    size = np.diff(np.r_[first, len(turn)])
    middle = (np.minimum.reduceat(turn, first) + np.maximum.reduceat(turn, first)) / 2
    shift = np.rint(0.5 - middle)                                # of every stretch: a whole number that puts it between the seams
    centre, height = (column[first] + column[first + size - 1]) / 2, line[first]
    order = np.lexsort((size, height))
    main = order[np.searchsorted(height[order], height, "right") - 1]      # the longest stretch at this height
    inner, off = (middle + shift)[main], middle - np.rint(middle)
    after = centre > centre[main]
    crumb = (np.abs(off) < 0.1) & (centre != centre[main])       # at the seam: the beginning or the end?  Its columns lie before or after the longest stretch
    end = np.where(after, off <= inner, 1 + off < inner)
    shift[crumb] = (end - np.rint(middle))[crumb]
    turns = np.full(net.shape[:2], np.nan)
    turns[row, column] = turn + np.repeat(shift, size)
    return turns


def _seams(number):
    """Where a winding begins, seen from the angle found so far, at every height where its whole turn is there."""
    net, _ = _rows(number)
    turns = _turns(net) if len(net) else np.empty((0, 0))
    ok = np.isfinite(turns)
    if not ok.any():
        return np.empty(0)
    order = np.argsort(np.rint(net[ok][:, 0] / FLAT), kind="stable")
    turn, line = turns[ok][order], np.rint(net[ok][:, 0] / FLAT)[order]
    first = np.flatnonzero(np.r_[True, np.diff(line) != 0])
    low, high = np.minimum.reduceat(turn, first), np.maximum.reduceat(turn, first)
    return low[np.abs(high - low - 1) < 0.05]


def _points(number):
    """Points a few voxels apart on a winding, and its number there as lattice-unroll writes it: the turns so far, less those of the angle."""
    net, spacing = _rows(number)
    if len(net) < 2 or not np.isfinite(net[..., 0]).any():
        return None
    net, parts, wide = np.dstack([net, _turns(net)]), max(1, round(spacing / FINE)), 3 * spacing      # a square that is so large bridges a hole
    a, b, c, d = net[:-1, :-1], net[:-1, 1:], net[1:, :-1], net[1:, 1:]
    ok = np.all([(np.linalg.norm((p - q)[..., :3], axis=-1) < wide) & (np.abs(p - q)[..., 3] < 0.5) for p, q in ((a, b), (a, c), (b, d), (c, d))], axis=0)      # nan is not
    a, b, c, d = (q[ok][:, None] for q in (a, b, c, d))
    i, j = np.nonzero(np.add.outer(np.arange(parts), np.arange(parts)) % 3 == 0)      # an even pattern
    u, v = i[:, None] / parts, j[:, None] / parts
    place = ((1 - u) * ((1 - v) * a + v * b) + u * ((1 - v) * c + v * d)).reshape(-1, 4)
    turns, place = place[:, 3], np.rint(place[:, :3]).astype(np.int32)
    inside = (place[:, 0] >= _NOW["low"] - MARGIN) & (place[:, 0] < _NOW["high"] + MARGIN)
    turns, place = turns[inside], place[inside]
    angle = _NOW["way"] * (polar(_NOW["middle"], place)[0] / TURN - _NOW["begin"])
    return place, (number + _NOW["grows"] * np.rint(turns - angle)).astype(np.int16)


def numbers_of(folder, low, high, middle, volume, sense=0, jobs=8):
    """FOLDER/wNNN between two slices: points on them, the number of each around the middle line, and which way the scroll winds"""
    folders = sorted(p for p in Path(folder).glob("w[0-9]*") if (p / "meta.json").exists())
    files = {int(re.search(r"\d+", p.name)[0]): p for p in folders}      # the fitter writes w012 and w012_spliced; the second one is the sheet
    for file in list(files.values())[:1]:
        same_scan(file, volume)
    _NOW.update(files=files, low=low, high=high, middle=middle)
    numbers = sorted(files)
    inner = [n for n in numbers[len(numbers) // 4:-len(numbers) // 4 or None] if n - 1 in files and n + 1 in files]
    inner = inner[::max(1, len(inner) // 12)]
    with forked(jobs) as pool:
        starts = dict(zip(numbers, pool.map(_begins, numbers)))
        next_, before = (sum(pool.map(_meets, [(n, n + step) for n in inner])) for step in (1, -1))      # where does the end of a winding lead?
    way = float(np.sign(sum(w for w, _ in starts.values())))
    grows = 1 if next_ > before else -1 if before else sense * way                                      # too few rows to see it: as the catalogue has it
    found = int(grows * way)
    if not found or next_ + before and max(next_, before) < 3 * min(next_, before) + 1 or sense and sense != found:
        raise SystemExit(f"{folder}: no numbered windings (w001, w002, ..., one turn each, growing outwards) that fit slices {low} to {high} of this scroll")
    _NOW.update(way=way, begin=float(np.angle(sum(b for w, b in starts.values() if w == way)) / TURN), grows=grows)
    with forked(jobs) as pool:
        seams = np.concatenate([np.empty(0), *pool.map(_seams, inner)])
    _NOW["begin"] += way * float(np.median(seams)) if len(seams) else 0.0      # in a pressed scroll the angle does not grow evenly, so the first guess is a little off
    with forked(jobs) as pool:
        got = list(filter(None, pool.map(_points, numbers)))
    place, number = (np.concatenate(p) for p in zip(*got)) if got else (np.empty((0, 3), np.int32), np.empty(0, np.int16))
    print(f"{len(numbers)} finished windings, {len(place) / 1e6:.0f} M points on them; {next_} rows end on the next winding, {before} on the one before", flush=True)
    return place, number, found


def count_from(folder, low, high, out, volume, sense=0, jobs=8):
    """FOLDER/wNNN -> OUT/windings/wind.npz and band_LOW_HIGH.npz around the middle line OUT/axis.json; which way the scroll winds"""
    place, number, found = numbers_of(folder, low, high, out / "axis.json", volume, sense, jobs)
    if not len(place):
        raise SystemExit(f"{folder}: no winding between slices {low} and {high}")
    (out / "windings").mkdir(exist_ok=True)
    # link_windings.py takes every third point of a count, so each point stands there three times
    np.savez(out / f"windings/band_{low}_{high}.npz", zyx=np.repeat(place if place.max() > 32767 else place.astype(np.int16), 3, axis=0))
    np.savez(out / "windings/wind.npz", wind=np.repeat(number, 3), sense=found, shift=0)
    return found
