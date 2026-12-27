"""sheetvote atlas | clean | export | judge | tracks | spiral | normals | windings | scrolls"""
from __future__ import annotations

import argparse
import dataclasses
import math
import os
import zipfile
from pathlib import Path

import numpy as np

from . import scrolls, tifxyz
from .parallel import usable_cores


def _scroll(args) -> scrolls.Scroll:
    if not args.surface:
        return scrolls.find(args.scroll)
    if not args.um:                                              # a better prediction of a scroll that is known: the rest as published
        return dataclasses.replace(scrolls.find(args.scroll), surface=args.surface)
    return scrolls.Scroll(args.scroll, args.volume or "", 0, args.um, args.surface, args.fields or [], 0)


def _source(parser):
    parser.add_argument("scroll", help="name in scrolls.json, for example PHerc0332")
    parser.add_argument("--surface", help="your own surface prediction instead: Zarr v2 of bytes (folder or URL) with the array in its subfolder 0, surface > 127.  In the voxels of the published one the rest of this scroll stays as it is; for a volume of your own give --um")
    parser.add_argument("--um", type=float, help="voxel size of --surface, when it is a volume of your own")
    parser.add_argument("--volume", help="name of the scan, only written into the results")
    parser.add_argument("--fields", nargs=3, metavar=("NX", "NY", "GRAD_MAG"), help="sheet normals for --surface; without them only the votes decide")
    parser.add_argument("--tracings", type=float, default=5, help="tracings wanted on every place (5)")
    parser.add_argument("--jobs", type=int, default=usable_cores())


def _window(parser):
    parser.add_argument("--z", nargs=2, type=int, required=True, metavar=("LOW", "HIGH"), help="slices of the window, for example 5500 7000")
    parser.add_argument("--out", required=True)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="sheetvote", description="Papyrus sheets by vote: trace many times, keep what the tracings agree on.")
    commands = parser.add_subparsers(dest="command", required=True)

    p = commands.add_parser("atlas", help="confirmed patches of a whole scroll")
    _source(p)
    p.add_argument("--out", required=True)
    p.add_argument("--slabs", help="only these, for example 0-2 (default: all)")
    p.add_argument("--rows", type=int, default=16, help="height of a slab in chunks (16 = 3072 voxels); less needs less memory")
    p.add_argument("--strictness", type=lambda s: [float(v) for v in s.split(",")], default=[2.0], help="2 (default); 3 or 4 = fewer mistakes, less area; a list writes a file for each")
    p.add_argument("--overlap", action="store_true", help="every confirmed piece, also where another one lies already (several deep): for a spiral fit")

    p = commands.add_parser("clean", help="a second opinion about existing traces: cut them where they change the sheet")
    _source(p)
    p.add_argument("traces", nargs="+", help="tifxyz folders")
    p.add_argument("--level", type=int, default=0, help="level of the scan whose voxels the traces are in: 0 = full scan (default), 2 = grown on a level 2 prediction")
    p.add_argument("--out", required=True)
    p.add_argument("--strictness", type=float, default=2.0)
    p.add_argument("--least", type=float, default=0.0, help="smallest piece to write, cm2")

    p = commands.add_parser("export", help="files of the atlas -> tifxyz folders or one zip")
    p.add_argument("files", nargs="+")
    p.add_argument("--out", required=True, help="a folder, or a name that ends with .zip")
    p.add_argument("--least", type=float, default=0.0, help="smallest patch, cm2")

    p = commands.add_parser("judge", help="how often does a patch change the sheet, by hand-traced fibres or sheets")
    p.add_argument("patches", nargs="+", help="files of the atlas or folders with tifxyz patches")
    p.add_argument("--fibres", help="folder of vc3d_fiber json files of the same scan, in full voxels")
    p.add_argument("--sheets", help="folder with tifxyz folders of hand-made sheets of the same scan, in full voxels")
    p.add_argument("--level", type=int, help="for folders: level at which to judge, the one with voxels of about 9 um; without it what scrolls.json says about the scan that the patches name, else 2")
    p.add_argument("--um", type=float, help="for folders: voxel size at that level, found the same way, else 9.6")
    p.add_argument("--jobs", type=int, default=usable_cores())

    p = commands.add_parser("tracks", help="surface tracks of a window of a scroll, for a winding count or a spiral fit")
    _source(p)
    _window(p)

    p = commands.add_parser("spiral", help="a window of a scroll as a dataset for villa's spiral fitter: patches with counted windings, sheet normals, middle line")
    _source(p)
    _window(p)
    p.add_argument("--middle", help="your own middle line (umbilicus.json in voxels of the patches) in place of the published one")
    p.add_argument("--rows", type=int, default=16, help="height of the parts that are traced at once, in chunks; less needs less memory")
    p.add_argument("--patches", nargs="?", const=True, help="published patches in place of new tracings: by itself those of our release for this scroll, else a zip of it, or a folder that `sheetvote export` made")
    p.add_argument("--windings", nargs="?", const=True, help="finished windings in place of a count: by itself those that sheetwalk has published for this scroll (0.2 to 0.7 GB), else a folder with one tifxyz surface a winding (w001, w002, ...)")
    p.add_argument("--model-votes", action="store_true", help="let the team's winding surface model have a say in our count, which made it better in our tests (--windings was better still); needs an NVIDIA card with 4 GB free and half an hour to an hour more")

    p = commands.add_parser("normals", help="sheet normals and density map for a ready spiral input from the release, the density put right; --out WINDOW/dataset/lasagna_inputs")
    p.add_argument("scroll", help="name in scrolls.json")
    _window(p)

    p = commands.add_parser("windings", help="a finished spiral fit as one flat surface a winding: vertices evenly spread, cut to the papyrus, marked where a patch lies on it")
    p.add_argument("scroll", help="name in scrolls.json")
    p.add_argument("fit", help="folder with wNNN_spliced, which villa's fit_spiral.py writes at the end (RUN/meshes/fitted)")
    p.add_argument("--spiral", required=True, help="the folder that `sheetvote spiral` made for this window")
    p.add_argument("--out", required=True)
    p.add_argument("--add", type=int, default=0, help="add this to the winding numbers, so that they fit those of another window (bench/join_windows.py)")

    commands.add_parser("scrolls", help="scrolls with public surface predictions")
    args = parser.parse_args(argv)
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    if "z" in args and not 0 <= args.z[0] < args.z[1]:
        parser.error("--z LOW HIGH: LOW has to be smaller than HIGH")
    if min(getattr(args, "rows", 1), getattr(args, "jobs", 1)) < 1:
        parser.error("--rows and --jobs start at 1")

    if args.command == "scrolls":
        for name, d in scrolls.known().items():
            print(f"{name:12s} {d['volume']} level {d['level']} {d['um']:6.3f} um  {'votes + sheet normals' if d.get('fields') else 'votes only'}")
    elif args.command == "atlas":
        from .atlas import make_slab
        from .volume import Volume
        scroll = _scroll(args)
        volume = Volume(scroll.surface, 0)
        slabs = range(0, -(-int(volume.shape[0]) // volume.chunk), args.rows)
        if args.slabs:
            a, _, b = args.slabs.partition("-")
            slabs = slabs[int(a):int(b or a) + 1]
        for row in slabs:
            make_slab(scroll, args.out, row, rows=args.rows, tracings=args.tracings, strictness=args.strictness, jobs=args.jobs, overlap=args.overlap)
    elif args.command == "clean":
        from .clean import clean
        clean(args.traces, _scroll(args), args.out, level=args.level, tracings=args.tracings, strictness=args.strictness, jobs=args.jobs, least_cm2=args.least)
    elif args.command == "export":
        export(args.files, args.out, args.least)
    elif args.command == "judge":
        from .judge import report
        if not (args.fibres or args.sheets):
            parser.error("judge needs --fibres or --sheets")
        report(args.patches, args.fibres, args.sheets, args.level, args.um, args.jobs)
    elif args.command == "tracks":
        from .tracks import tracks
        print(tracks(_scroll(args), *args.z, args.out, args.jobs))
    elif args.command == "spiral":
        from .spiral import dataset
        dataset(_scroll(args), *args.z, args.out, middle=args.middle, rows=args.rows, tracings=args.tracings, patches=args.patches, windings=args.windings, model_votes=args.model_votes, jobs=args.jobs)
    elif args.command == "normals":
        from .spiral import copy_normals
        copy_normals(scrolls.find(args.scroll), *args.z, Path(args.out))
    elif args.command == "windings":
        from .windings import windings
        windings(scrolls.find(args.scroll), args.fit, args.spiral, args.out, add=args.add)


def export(files, out, least=0.0):
    if len({os.path.basename(file) for file in files}) < len(files):
        raise SystemExit("two of these files have the same name, so their patches would overwrite each other")
    target = zipfile.ZipFile(out + ".part", "w", zipfile.ZIP_STORED) if out.endswith(".zip") else out
    count, total, table = 0, 0.0, "name,area_cm2,z_low,z_high,votes_median,agreement,side\n"
    for file in files:
        patches, meta = tifxyz.unpack(file)
        for k, (net, votes, agree, odds) in enumerate(patches):
            factor, ok = 2 ** meta["level"], np.isfinite(net[..., 0])
            cm2 = float(ok.sum()) * (meta["spacing"] * meta["um"] * 1e-4) ** 2
            if cm2 < least:
                continue
            name, z = f"{os.path.basename(file)[:-4]}_{k:05d}", net[..., 0][ok] * factor
            known = dict(votes_median=int(np.median(votes[ok])), agreement=round(float(agree[ok].mean()), 3),
                         side=round(1 / (1 + math.exp(-odds)), 3))
            tifxyz.write_tifxyz(target, name, tifxyz.tifxyz_files(
                net * factor, spacing=meta["spacing"] * factor, um=meta["um"] / factor, votes=votes, uuid=name, volume=meta["volume"], source="sheetvote", **known))
            table += f"{name},{cm2:.4f},{z.min():.0f},{z.max():.0f},{known['votes_median']},{known['agreement']},{known['side']}\n"
            count, total = count + 1, total + cm2
    if isinstance(target, zipfile.ZipFile):
        target.writestr("patches.csv", table)
        target.close()
        os.replace(out + ".part", out)                           # an older zip stays until the new one is whole
    else:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "patches.csv"), "w") as file:
            file.write(table)
    print(f"{count} patches, {total:.0f} cm2 -> {out}")


if __name__ == "__main__":
    main()
