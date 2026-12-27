"""What `sheetvote spiral --patches --windings` writes for a window, for a whole scroll from end to end (without the sheet normals: they are the team's).

    python bench/whole_input.py PHerc0358 --out PHerc0358_spiral         -> PHerc0358_spiral/ and PHerc0358_spiral.zip

Slab by slab the published patches whose middle lies there are cut and numbered by sheetwalk's windings.  Every slab numbers the slices around its
border with the one below once more, and the numbers have to be the same up to one whole number.  Then one set of rays goes through all pieces.
"""
import argparse
import csv
import importlib.util
import json
import shutil
import zipfile
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

from sheetvote import scrolls, spiral
from sheetvote.links import TURN, polar, tell
from sheetvote.numbered import RELEASES, download, numbers_of, published
from sheetvote.parallel import forked, usable_cores
from sheetvote.volume import Volume, fetch

HALF = 5                                                         # slices to each side of a border whose numbers are compared
README = """{name}: an input for villa's spiral fit, from slice {low} to slice {high}

dataset/verified_patches            {pieces:,} pieces of papyrus surface as tifxyz folders, in voxels of scan {volume}.
                                    They are the published patches of sheetvote, cut where sheetwalk's windings change. No person has checked them.
dataset/drawn_control_points.json   how many windings lie between them: {rays:,} rays outwards from the middle line, never across a place where the count contradicts itself
dataset/umbilicus.json              the middle line, from {middle}
dataset/*.json, overrides*.json     manifests and settings for fit_spiral.py: spiral-inputs.json and overrides.json for villa since 9 November 2026,
                                    spiral-scroll.json and overrides_5a4388f.json for villa before that day. See below.
windings.csv                        every piece: its turn counted from the middle of the scroll, how many of its vertices agree with that (agree), whether the rays
                                    tell the fit about it (used; {used:,} pieces), its area and its slices

To fit slices LOW to HIGH, fetch the team's sheet normals for them, the one thing that is missing here, and write LOW and HIGH as z_begin and z_end into the overrides file.
HERE is this folder. For other slices take a fresh copy of it.
  sheetvote normals {scroll} --z LOW HIGH --out HERE/dataset/lasagna_inputs
{recipe}

For a window of a scroll one command makes all of this, and puts 30,000 rays into the window alone:
  sheetvote spiral {scroll} --z LOW HIGH --patches --windings --out FOLDER
How good such an input is, and where it was tested: https://github.com/samvsnvsn/sheetvote/blob/main/docs/SPIRAL.md
Nobody has fitted this whole file yet.

Patches: sheetvote, CC BY-NC 4.0, {patches}
Winding numbers: from the windings of sheetwalk by musicowololo-source, CC BY-NC 4.0, {windings}
Which pieces agree with their number: the rule of OneSheet by praysimanjuntak, MIT, {link}
Scan and surface prediction: Vesuvius Challenge, CC BY-NC 4.0, https://scrollprize.org/data
"""


def around(points, number, z):
    """The counted points close to slice z, each packed into one number, and their windings."""
    here = np.abs(points[:, 0] - z) < HALF
    p = points[here].astype(np.int64)
    packed, first = np.unique(p[:, 0] << 40 | p[:, 1] << 20 | p[:, 2], return_index=True)
    return packed, number[here][first].astype(int)


def main():
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("scroll")
    cli.add_argument("--out", type=Path, required=True)
    cli.add_argument("--step", type=int, default=1500, help="slices in a slab")
    cli.add_argument("--rays", type=int, default=10000, help="for each slab")
    cli.add_argument("--jobs", type=int, default=usable_cores())
    a = cli.parse_args()
    scroll, out, data, work = scrolls.find(a.scroll), a.out, a.out / "dataset", a.out.with_name(a.out.name + "_work")
    sense, factor, height = {True: -1, False: 1, None: 0}[scroll.top_down], 2 ** scroll.level, int(Volume(scroll.surface, 0).shape[0])
    work.mkdir(parents=True)
    (out / "linked").mkdir(parents=True)
    (work / "link_windings.py").write_bytes(fetch(spiral.LINK))
    spec = importlib.util.spec_from_file_location("link_windings", work / "link_windings.py")
    linker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(linker)
    axis = out / "axis.json"
    spiral.middle_line(scroll, None, axis)
    patches, windings = (download(kind, scroll.name, work) for kind in ("patches", "windings"))
    with zipfile.ZipFile(patches) as archive:
        table = [(row["name"], float(row["z_low"]) / factor, float(row["z_high"]) / factor) for row in csv.DictReader(archive.read("patches.csv").decode().splitlines())]
    rows, facts, before, borders, slabs = [], [], None, [], 0
    sense = sense or numbers_of(windings, height // 2 - 200, height // 2 + 200, axis, scroll.volume, 0, a.jobs)[2]
    for low in range(0, height, a.step):
        mine = {name: (p, q) for name, p, q in table if low <= (p + q) / 2 < low + a.step}
        if not mine:
            continue
        bottom = max(0, int(min([low - HALF, *(p for p, _ in mine.values())])))
        top = int(max([low + a.step + HALF, *(q for _, q in mine.values())])) + 1
        published(patches, bottom, top, work / "patches", scroll.level, scroll.volume)
        points, number, sense = numbers_of(windings, bottom, top, axis, scroll.volume, sense, a.jobs)
        if len(points) < 1000:
            print(f"== slices {low} to {low + a.step}: {len(mine)} patches left out, no windings here", flush=True)
            if slabs:
                break
            continue
        if before:
            here = around(points, number, low)
            _, i, j = np.intersect1d(here[0], before[0], assume_unique=True, return_indices=True)
            steps, seen = np.unique(here[1][i] - before[1][j], return_counts=True)
            if len(i) < 1000 or seen.max() < 0.99 * len(i):
                raise SystemExit(f"slice {low}: two slabs do not number it alike ({len(i)} points, {dict(zip(steps.tolist(), seen.tolist()))})")
            shift = int(steps[seen.argmax()])
            number = number - shift
            borders.append(dict(slice=low, points=len(i), same=float(seen.max() / len(i)), shift=shift))
        before = around(points, number, low + a.step)
        tree = cKDTree(points, balanced_tree=False, compact_nodes=False)
        spiral._NOW.update(tree=tree, number=number.astype(int), sense=sense, middle=axis, low=points[:, 0].min(), high=points[:, 0].max(), out=str(out / "patches"), um=scroll.um)
        with forked(a.jobs) as pool:
            count = pool.map(spiral._cut, [str(work / "patches" / name) for name in mine], 16)
        names = [f"{name}_{k:02d}" for name, n in zip(mine, count) for k in range(n)]
        parts = [linker.vertices(out / "patches" / name, bottom, top) for name in names]
        owner, vertex = np.repeat(np.arange(len(names)), [len(p) for p in parts]), np.concatenate(parts)
        index, share, seen, middle = linker.number_patches(vertex, owner, polar(axis, vertex)[0], len(names), tree, number, sense)
        used = ((seen >= 30) & (share >= 0.95)).astype(int)      # as in its main()
        rows += zip(names, share.round(4), index, used)
        for name, part, turn, *rest in zip(names, parts, index + sense * middle / TURN, share.round(4), used):
            area = json.loads((out / "patches" / name / "meta.json").read_text())["area_cm2"]
            facts.append([name, f"{turn:.2f}", *rest, f"{area:.4f}", int(part[:, 0].min() * factor), int(part[:, 0].max() * factor)])
        slabs += 1
        print(f"== slices {low} to {low + a.step}: {len(mine)} patches, {len(names)} pieces, {borders[-1] if borders else 'the first'}", flush=True)
    shutil.rmtree(work)
    with open(out / "linked/patches.csv", "w", newline="") as file:
        csv.writer(file, lineterminator="\n").writerows([["patch", "agree", "winding", "used"], *rows])
    with open(out / "windings.csv", "w", newline="") as file:
        csv.writer(file, lineterminator="\n").writerows([["patch", "turn", "agree", "used", "area_cm2", "z_low", "z_high"], *facts])
    (out / "borders.json").write_text(json.dumps(borders, indent=1))
    tell(out, sense, rays=a.rays * slabs, jobs=a.jobs)
    bottom, top = min(f[5] for f in facts) // factor, max(f[6] for f in facts) // factor + 1
    bounds = max(3200, int(np.ceil(spiral.reach(scroll, axis, bottom, top) / 100)) * 100 + 100)
    recipe = spiral.recipe(scroll, bottom, top, out, sense, bounds, "HERE")
    told = len(json.loads((out / "linked/drawn_control_points.json").read_text())["collections"])
    (out / "linked/drawn_control_points.json").rename(data / "drawn_control_points.json")
    (out / "patches").rename(data / "verified_patches")
    axis.rename(data / "umbilicus.json")
    shutil.rmtree(out / "linked")
    (out / "README.txt").write_text(README.format(
        name=scroll.name.replace("PHerc0", "PHerc. ").replace("PHerc1", "PHerc. 1"), scroll=scroll.name, low=bottom, high=top, pieces=len(facts), used=sum(f[3] for f in facts), rays=told, volume=scroll.volume, recipe=recipe,
        middle=scroll.middle if scroll.middle.startswith("http") else "the open data of the Vesuvius Challenge, " + scroll.middle, link=spiral.LINK, **{kind: url.format(scroll.name) for kind, url in RELEASES.items()}))
    shutil.make_archive(str(out), "zip", out)
    print(f"{sum(f[3] for f in facts)} of {len(facts)} pieces lie on one winding.  READY", flush=True)


if __name__ == "__main__":
    main()
