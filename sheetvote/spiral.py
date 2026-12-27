"""A window of a scroll as a dataset for villa's spiral fitter: from public data alone, without a person and without a graphics card.

    surface prediction -> patches, several deep (atlas.py), and surface tracks (tracks.py) -> the windings counted (lattice-unroll);
       with a graphics card the team's winding model can have a say in it (vote.py)
    -> patches cut where the count changes -> which of them agree with it (link_windings.py of OneSheet)
    -> how many windings lie between those (links.py)
    + the team's sheet normals, a middle line, the reach of the papyrus
Published patches can take the place of the tracings, and somebody's finished windings the place of the count (numbered.py).
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import shlex
import shutil
import subprocess
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import tifffile
from scipy.ndimage import binary_opening, distance_transform_edt, find_objects, label, uniform_filter
from scipy.spatial import cKDTree

from . import tifxyz
from .atlas import make_slab
from .links import polar, tell
from .numbered import RELEASES, count_from, download, published
from .parallel import forked
from .surface import Scan
from .tracks import tracks
from .volume import BUCKET, Volume, fetch

RAW = "https://raw.githubusercontent.com/"
LINK = RAW + "praysimanjuntak/onesheet/3bffbe9260afc81e81a947fa8f36cf47f842d666/src/winding/link_windings.py"
NEAR = 4.0                                                       # voxels; a track closer than this says which winding a vertex is on
REACH = 6                                                        # vertices without a track take the winding of one this close on the patch
LEAST = 60                                                       # vertices, smallest piece
NONE = -99999
_NOW = {}


def middle_line(scroll, file, out):
    """The middle line in voxels of the patches: your own file, or the published one that scrolls.json names (that is in full voxels of the scan)."""
    where, voxel = scroll.middle, 1 if file else 2 ** scroll.level
    data = Path(file).read_bytes() if file else where and fetch(where if where.startswith("http") else BUCKET + where)
    if not data:
        raise SystemExit(f"no published middle line for {scroll.name}; give one with --middle (umbilicus.json in voxels of the patches)")
    points = [{k: float(p[k]) / voxel for k in "xyz"} for p in json.loads(data)["control_points"]]
    out.write_text(json.dumps({"control_points": sorted(points, key=lambda p: p["z"])}))


def reach(scroll, middle, low, high):
    """How far the papyrus reaches from the middle line, in voxels."""
    scan = Scan(scroll.scan, scroll.scan_level, 2 ** (scroll.scan_level - scroll.level), (low, 0, 0), (high, 10 ** 6, 10 ** 6))
    part, count = label(binary_opening(scan.data > 0, iterations=2))
    if not count:
        raise SystemExit(f"{scroll.name}: the masked scan is empty between slices {low} and {high}")
    place = (np.argwhere(part == np.bincount(part.ravel())[1:].argmax() + 1) + scan.low) * scan.voxel
    return polar(middle, place)[1].max()


def real_density(um):
    """What to read for each value of the team's density map.  It shows 1.1 to 1.6 windings for each one there is, too many above all
    where the sheets lie close together.  sheetstack of Brilliant Nodes (Apache 2.0) found that, and this formula is theirs."""
    shown = np.arange(256) / 1000                                # windings a voxel
    real = np.rint(1000 * shown / (1.08 ** 4 + (94 / um * shown) ** 4) ** 0.25)
    return np.where(shown > 0, np.maximum(real, 1), 0).astype("u1")      # 0 says that nothing is known


def copy_normals(scroll, low, high, folder):
    """The part of the team's Lasagna fields that belongs to the window, under the names the fitter looks for; the density put right."""
    if len(scroll.fields) != 3 or scroll.fields_matrix:
        raise SystemExit(f"{scroll.name} has no sheet normals in the voxels of its patches")
    real = real_density(scroll.um)
    for root, name in zip(scroll.fields, ("nx", "ny", "grad_mag")):
        volume = Volume(root, scroll.fields_level)
        step = volume.chunk << scroll.fields_level - scroll.level
        target = folder / f"las_008_{name}.ome.zarr" / str(scroll.fields_level)
        chunks = volume.stored(range(max(0, low // step - 1), min(-(-int(volume.shape[0]) // volume.chunk), high // step + 2)))

        def copy(key):
            (target / key).parent.mkdir(parents=True, exist_ok=True)
            data = volume._get(key)
            if name == "grad_mag" and key != ".zarray":
                data = volume.encode(real[np.frombuffer(volume._decode(data), "u1")])
            (target / key).write_bytes(data)

        with ThreadPoolExecutor(32) as pool:
            list(pool.map(copy, [".zarray"] + [volume.separator.join(map(str, k)) for k in chunks.tolist()]))


# ---- patches and the count of the windings

def _cut(folder):
    """One patch: every vertex takes the winding of the nearest track, the patch is cut where that changes."""
    net, meta = tifxyz.read_tifxyz(folder)
    ok = np.isfinite(net[..., 0]) & (net[..., 0] >= _NOW["low"]) & (net[..., 0] <= _NOW["high"])
    distance, near = _NOW["tree"].query(net[ok], distance_upper_bound=NEAR)
    hit = np.isfinite(distance)
    if hit.sum() < LEAST / 2:
        return 0
    angle, _ = polar(_NOW["middle"], net[ok])
    centre = np.arctan2(np.sin(angle).sum(), np.cos(angle).sum())
    turns = np.rint((angle - centre) / (2 * np.pi)).astype(int)  # the number steps where the angle jumps from pi to -pi
    own = np.full(ok.shape, NONE)
    own[ok] = np.where(hit, _NOW["number"][np.where(hit, near, 0)] + _NOW["sense"] * turns, NONE)
    far, nearest = distance_transform_edt(own == NONE, return_indices=True)
    own = np.where(ok & (far <= REACH), own[tuple(nearest)], NONE)
    windings = np.unique(own[own > NONE])
    votes = np.stack([uniform_filter((own == w).astype("f4"), 5, mode="constant") for w in windings])
    own = np.where(own > NONE, votes.argmax(0), -1)              # the majority of 5 x 5 vertices
    count = 0
    for w in range(len(windings)):
        part, _ = label(own == w)
        for k, box in enumerate(find_objects(part), 1):
            piece = np.where((part[box] == k)[..., None], net[box], np.nan)
            if np.isfinite(piece[..., 0]).sum() < LEAST or min(piece.shape[:2]) < 2:
                continue
            name = f"{Path(folder).name}_{count:02d}"
            tifxyz.write_tifxyz(_NOW["out"], name, tifxyz.tifxyz_files(
                piece, spacing=1 / meta["scale"][0], um=_NOW["um"], uuid=name, source="sheetvote", spiral_patch_erode_cells=0))
            count += 1
    return count


def cut_by_count(folder, out, um, jobs):
    """FOLDER/patches cut by FOLDER/windings, what lattice-unroll wrote -> OUT/patches"""
    out.mkdir()
    solved = np.load(folder / "windings/wind.npz")
    points = np.load(next((folder / "windings").glob("band_*.npz")))["zyx"]
    number = solved["wind"].astype(int)
    known = np.flatnonzero(number > -30000)[::3]
    points = points[known]
    _NOW.update(tree=cKDTree(points), number=number[known], sense=int(solved["sense"]), middle=folder / "axis.json",
                low=points[:, 0].min(), high=points[:, 0].max(), out=str(out / "patches"), um=um)
    patches = sorted(str(p.parent) for p in (folder / "patches").glob("*/meta.json"))
    with forked(jobs) as pool:
        pieces = sum(pool.imap_unordered(_cut, patches, 16))
    print(f"{len(patches)} patches cut into {pieces} pieces, each on one winding by the count", flush=True)
    shutil.copy(folder / "axis.json", out)
    link(folder / "windings", out / "windings")


def link(target, name):
    """A link that still holds when the folder around both is moved."""
    name.symlink_to(os.path.relpath(target.resolve(), name.parent.resolve()))


def recipe(scroll, low, high, out, sense, bounds, here):
    """Settings and manifests for villa's fitter, in the form it reads since 9 November 2026 and in the form before -> what to type, with HERE for the folder OUT"""
    out, data, level = Path(out), Path(out) / "dataset", scroll.fields_level
    facts = dict(name=scroll.name, voxel_size_um=scroll.um, spiral_outward_sense="CW" if sense == 1 else "ACW",
                 lasagna_scale=2 ** (level - scroll.level), base_shape_zyx=Volume(scroll.surface, 0).shape.tolist())
    settings = dict(
        z_begin=low, z_end=high, dense_spacing_mode="grad_mag", model_flow_bounds_radius=bounds, sample_count_relative_winding_pcls=500, loss_weight_unattached_pcl_dt=0,
        input_use_normals=True, input_use_gradient_magnitude=True, input_use_verified_patches=True,
        **{f"input_use_{k}": False for k in ("tracks", "fibers", "fiber_directions", "winding_inference", "outer_shell")})
    roles = [f"input_use_pcl_{k}" for k in ("absolute", "relative", "same_winding")]
    (data / "lasagna_inputs").mkdir(parents=True, exist_ok=True)
    # since then: patches and points in an object store, the rest named by a manifest
    volume, same = scroll.volume + (f"-level{scroll.level}" if scroll.level else ""), uuid.uuid5(uuid.NAMESPACE_URL, f"sheetvote {scroll.name} {low} {high}")
    (data / "lasagna_inputs/window.lasagna.json").write_text(json.dumps(dict(version=2, window=[scroll.name, low, high], groups={
        k: dict(zarr=f"las_008_{k}.ome.zarr/{level}", scaledown=level, channels=[k]) for k in ("nx", "ny", "grad_mag")})))
    (data / "spiral-inputs.json").write_text(json.dumps(dict(
        schema_version=1, volume_uuid=volume, scroll=facts, umbilicus=dict(path="umbilicus.json"), lasagna=dict(manifest="lasagna_inputs/window.lasagna.json"))))
    # before: everything in one folder
    (data / "spiral-scroll.json").write_text(json.dumps(dict(schema_version=1, normal_zarr_group=str(level), **facts)))
    (out / "overrides_5a4388f.json").write_text(json.dumps(settings | dict.fromkeys(roles, False)))
    (out / "overrides.json").write_text(json.dumps(settings | dict.fromkeys(roles, True) | {"input_use_patch_overlaps": False}))      # the last file: with it the folder is ready
    return f"""In villa/spiral-fitting (vc_object_ingest is a program of villa/vc_object_store):
  vc_object_ingest --db {here}/input.vcobj --author sheetvote --derive-uuids {same} --volume-uuid {volume} --scale-factor 1 --surface {here}/dataset/verified_patches --point-collections {here}/dataset/drawn_control_points.json
  FIT_SPIRAL_CONFIG_OVERRIDES="$(cat {here}/overrides.json)" FIT_SPIRAL_RUN_DIR={here}/fit python fit_spiral.py --inputs {here}/dataset/spiral-inputs.json --object-store {here}/input.vcobj --cache {here}/cache
Or with villa as it was before 9 November 2026 (commit 5a4388f, as for the fits in docs/SPIRAL.md):
  python pack_resident_pools.py {here}/dataset/lasagna_inputs --what normals,grad_mag --normal-group {level}
  FIT_SPIRAL_CONFIG_OVERRIDES="$(cat {here}/overrides_5a4388f.json)" FIT_SPIRAL_RUN_DIR={here}/fit python fit_spiral.py --dataset {here}/dataset
And after the fit, one flat surface for every winding:
  sheetvote windings {scroll.name} {here}/fit/meshes/fitted --spiral {here} --out {here}/windings"""


def begin(out, request):
    """A folder is for one window.  A stopped run goes on where it was, but takes nothing over from another window or middle line."""
    file, half = out / "request.json", [out / "pieces", out / "dataset"]
    if file.exists():
        if json.loads(file.read_text()) != request:
            raise SystemExit(f"{out} was begun for something else ({file.read_text()}); take another folder")
        if (out / "overrides.json").exists():
            raise SystemExit(f"{out} is ready")
        for folder in half:
            shutil.rmtree(folder, ignore_errors=True)
    elif any(folder.exists() for folder in [out / "whole", *half]):
        raise SystemExit(f"{out} holds something else already; take another folder")
    out.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps(request))


def dataset(scroll, low, high, out, *, middle=None, rows=16, tracings=5.0, patches=None, windings=None, model_votes=False, jobs=8, say=print):
    """Everything for villa's fit_spiral.py: OUT/dataset and OUT/overrides.json.  patches, windings: a path, or True for what is published"""
    if not scroll.scan or not scroll.fields or scroll.fields_matrix or not shutil.which("uv"):
        raise SystemExit("this needs uv (https://docs.astral.sh/uv) and a scroll that has a masked scan and sheet normals in the same voxels")
    out, whole, pieces, data = Path(out), Path(out) / "whole", Path(out) / "pieces", Path(out) / "dataset"
    line = hashlib.sha256(Path(middle).read_bytes()).hexdigest() if middle else scroll.middle
    ready = {name: RELEASES[name].format(scroll.name) if source is True else os.path.abspath(source) for name, source in (("patches", patches), ("windings", windings)) if source}
    begin(out, dict(scroll=scroll.name, surface=scroll.surface, z=[low, high], middle=line, rows=rows, tracings=tracings, **ready, **dict(model_votes=True) if model_votes else {}))
    whole.mkdir(parents=True, exist_ok=True)
    middle_line(scroll, middle, whole / "axis.json")
    patches, windings = (download(kind, scroll.name, out) if source is True else source for kind, source in (("patches", patches), ("windings", windings)))
    if patches:
        published(patches, low, high, whole / "patches", scroll.level, scroll.volume)
    chunk = Volume(scroll.surface, 0).chunk
    for row in () if patches else range(low // chunk, -(-high // chunk), rows):
        for file in make_slab(scroll, str(out / "atlas"), row, rows=min(rows, -(-high // chunk) - row), tracings=tracings, jobs=jobs, overlap=True):
            for k, (net, *_) in enumerate(tifxyz.unpack(file)[0]):
                z = net[..., 0]
                if np.nanmax(z) >= low and np.nanmin(z) < high:
                    name = f"{Path(file).stem}_{k:05d}"
                    tifxyz.write_tifxyz(whole / "patches", name, tifxyz.tifxyz_files(net, spacing=tifxyz.SPACING, um=scroll.um, uuid=name))
    known = {True: ["--sense", "-1"], False: ["--sense", "1"], None: []}[scroll.top_down]
    store, axis, votes, here = whole / "tracks.dbm.vctracks", whole / "axis.json", whole / "votes.npz", Path(__file__).parent
    run = lambda *command: subprocess.run(["uv", "run", "--python", "3.13", *map(str, command)], check=True)
    if windings:
        count_from(windings, low, high, whole, scroll.volume, int(known[1]) if known else 0, jobs)
    elif not (whole / "windings/wind.npz").exists():             # a run that was stopped goes on from here
        if not (store / "metadata.json").exists():
            tracks(scroll, low, high, whole, jobs)
        if model_votes and not votes.exists():
            run(here / "vote.py", scroll.scan, scroll.level, store, axis, votes)
        run(here / "count.py", store, axis, whole / "windings", known[1] if known else 0, jobs, *[votes] * model_votes)

    def agree(folder):
        shutil.rmtree(folder / "linked", ignore_errors=True)     # of a run that was stopped here
        run(LINK, folder, "--rays", 1, *known)                   # which patches agree is all that is taken from it; its rays are replaced below

    cut_by_count(whole, pieces, scroll.um, jobs)
    agree(pieces)                                                # which pieces agree with the count
    sense = int(np.load(whole / "windings/wind.npz")["sense"])
    tell(pieces, sense, jobs=jobs)
    copy_normals(scroll, low, high, data / "lasagna_inputs")
    shutil.copy(whole / "axis.json", data / "umbilicus.json")
    # all pieces stay in the fit; the points say how many windings lie between those that agree with the count
    for name, target in (("verified_patches", pieces / "patches"), ("drawn_control_points.json", pieces / "linked/drawn_control_points.json")):
        link(target, data / name)
    bounds = max(3200, math.ceil(reach(scroll, whole / "axis.json", low, high) / 100) * 100 + 100)
    say("Ready.  " + recipe(scroll, low, high, out, sense, bounds, shlex.quote(os.path.abspath(out))))
