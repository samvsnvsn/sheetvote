"""A small made-up scroll: parallel wavy sheets, two of which are glued together in one spot.  No download, about a minute.

A tracer that walks through the glued spot may come out on the wrong sheet.  Votes must find exactly those places.
"""
import json
import re
import tarfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest
import tifffile
from numcodecs import get_codec

from sheetvote import atlas, clean, cli, cut, facing, judge, links, numbered, scrolls, spiral, surface, tifxyz, tracer, tracks, volume, windings
from sheetvote.fields import THIN, UNKNOWN, Fields
from sheetvote.scrolls import Scroll
from sheetvote.surface import Surface, Walls
from sheetvote.votes import LINKS, STEP, Voters

SPACING = 16.0                                                   # voxels between two sheets
SHAPE = (640, 256, 640)


def sheet_height(z, x, k):
    return 40 + SPACING * k + 6 * np.sin(z / 90.0) + 5 * np.cos(x / 70.0)


def sheet_number(p):
    """Which sheet a point lies on (a float; whole numbers are the middles of the sheets)."""
    return (p[..., 1] - sheet_height(p[..., 0], p[..., 2], 0)) / SPACING


@pytest.fixture(scope="module")
def scroll():
    z, x = np.meshgrid(np.arange(SHAPE[0]), np.arange(SHAPE[2]), indexing="ij")
    volume = np.zeros(SHAPE, bool)
    for k in range(11):
        h = sheet_height(z, x, k)
        for d in range(-3, 4):
            volume[z, np.rint(h + d).astype(int), x] = True
    # a bridge from sheet 5 to sheet 6: the prediction leads from one to the other, and both sheets have a hole behind it
    bridge = (np.abs(z - 320) < 90) & (np.abs(x - 320) < 45)
    zb, xb = z[bridge], x[bridge]
    t = np.clip((xb - 275) / 90.0, 0, 1)
    low, high = sheet_height(zb, xb, 5), sheet_height(zb, xb, 6)
    for d in range(-12, 29):
        volume[zb, np.rint(low + d).astype(int), xb] = False
    for d in range(-3, 4):
        volume[zb, np.rint(low + (high - low) * t + d).astype(int), xb] = True
    return Surface(np.packbits(volume, axis=2), np.zeros(3, int), int(volume.sum()))


@pytest.fixture(scope="module")
def tracings(scroll):
    return atlas.trace_many(scroll, 60, seed=1, jobs=4)


def wrong_pairs(number):
    """Share of pairs of places that lie on different sheets."""
    number = np.rint(number[np.isfinite(number)])
    share = np.unique(number, return_counts=True)[1] / max(len(number), 1)
    return 1 - (share ** 2).sum()


def test_reading_a_surface_leaves_nothing_in_memory():
    class Volume:
        chunk = 64

        def read(self, k):
            return np.full((64, 64, 64), 200, "u1")

    held = lambda: open("/proc/self/maps").read().count("/dev/zero")   # arrays that are shared with the workers
    before = held()
    found = surface.load_surface(Volume(), np.array(list(np.ndindex(2, 2, 2))), 2)
    assert found.voxels == 128 ** 3 and held() == before + 1
    del found
    assert held() == before


def test_tracer_follows_a_free_sheet(scroll):
    centre = np.array([320.0, sheet_height(320, 320, 2), 320.0])
    net, _ = tracer.grow(scroll.bits, tracer.seed_net(centre, np.array([0, 1.0, 0]), np.array([1.0, 0, 0])))
    number = sheet_number(net)
    assert np.isfinite(number).sum() > 1500
    assert np.nanmax(np.abs(number - 2)) < 0.25


def test_votes_cut_the_wrong_turn(scroll, tracings):
    judged = atlas.judge_all(tracings, Voters(tracings), None, np.zeros(3), [2.0], 4)
    assert not atlas._NOW                                        # nothing holds the big arrays any longer
    before, after = [], []
    for net, (cuts, *_) in zip(tracings, judged):
        number = sheet_number(net[::STEP, ::STEP])
        before.append((np.isfinite(number).sum(), wrong_pairs(number)))
        for k in range(cuts[0].max() + 1):
            after.append(((cuts[0] == k).sum(), wrong_pairs(number[cuts[0] == k])))
    before, after = np.array(before), np.array(after)
    rate = lambda t: (t[:, 0] * t[:, 1]).sum() / t[:, 0].sum()
    assert rate(before) > 0.02, "the made-up scroll is too easy: nothing went wrong"
    assert rate(after) < 0.2 * rate(before)
    assert after[:, 0].sum() > 0.6 * before[:, 0].sum(), "too much was thrown away"


def test_choice_has_no_repeats(scroll, tracings):
    judged = atlas.judge_all(tracings, Voters(tracings), None, np.zeros(3), [2.0], 4)
    chosen = atlas.choose(tracings, [j[0][0] for j in judged], scroll.shape, 0, SHAPE[0], least=300)
    assert chosen
    seen = np.zeros([n // 24 + 1 for n in SHAPE], int)
    for i, mask, _ in chosen:
        cell = np.unique((tracings[i][mask] // 24).astype(int), axis=0)
        seen[tuple(cell.T)] += 1
    assert np.mean(seen[seen > 0] > 2) < 0.1                     # neighbouring sheets share cells, repeats would pile up
    everything = atlas.choose(tracings, [j[0][0] for j in judged], scroll.shape, 0, SHAPE[0], least=300, overlap=True)
    assert sum(m.sum() for _, m, _ in everything) > 2 * sum(m.sum() for _, m, _ in chosen)


def test_contraction_sums_the_evidence():
    # 0-1 and 2-3 belong together; one strong link 1-2 is outvoted by three links that say no
    a, b = np.array([0, 2, 1, 0, 0, 1]), np.array([1, 3, 2, 2, 3, 3])
    group = cut.contract(4, a, b, np.array([5.0, 5.0, 3.0, -2.0, -2.0, -2.0]))
    assert group[0] == group[1] and group[2] == group[3] and group[0] != group[2]


def test_files_round_trip(tmp_path, tracings):
    net = tifxyz.resample(tracings[0], tifxyz.SPACING / tracer.NODE)
    votes, agree = np.full(net.shape[:2], 7), np.full(net.shape[:2], 0.9)
    tifxyz.pack(tmp_path / "a.npz", [(net, votes, agree, 1.0, 3.0)] * 2, dict(level=0))
    patches, meta = tifxyz.unpack(tmp_path / "a.npz")
    assert len(patches) == 2 and np.nanmax(np.abs(patches[1][0] - net)) <= 1 / 32 + 1e-3 and patches[1][3] == 3
    assert (np.isfinite(patches[1][0]) == np.isfinite(net)).all()
    tifxyz.write_tifxyz(tmp_path, "patch", tifxyz.tifxyz_files(net, spacing=20, um=9.6, votes=votes))
    back, head = tifxyz.read_tifxyz(tmp_path / "patch")
    assert np.nanmax(np.abs(back - net)) < 1e-3 and head["scale"] == [0.05, 0.05]


def test_a_hole_does_not_pull_at_its_neighbours():
    row, column = np.meshgrid(np.arange(8.0), np.arange(8.0), indexing="ij")
    net = np.stack([row, column, 0 * row], -1) * 20 + 10000
    net[4, 4] = np.nan
    got = tifxyz.sample(net, [3.005, 3.5], [3.995, 2.5])
    assert np.isnan(got[1, 0]).all() and np.isfinite(got[:, 1]).all()
    assert np.abs(got[0] - 10000 - 20 * np.array([[3.005, 3.995, 0], [3.005, 2.5, 0]])).max() < 0.2


@pytest.mark.parametrize("band", [3072, 250])                    # the trace in one go, and in three bands of slices
def test_clean_cuts_a_foreign_trace(tmp_path, scroll, monkeypatch, band):
    """A trace that changes from sheet 5 to sheet 6 comes back in pieces that do not."""
    z, x = np.meshgrid(np.arange(60, 580, 20.0), np.arange(60, 580, 20.0), indexing="ij")
    k = np.clip((x - 275) / 90, 0, 1)
    y = sheet_height(z, x, 5) + SPACING * k
    trace = np.stack([z, y, x], -1)
    tifxyz.write_tifxyz(tmp_path, "trace", tifxyz.tifxyz_files(trace, spacing=20, um=9.6))
    tifxyz.write_tifxyz(tmp_path, "strip", tifxyz.tifxyz_files(trace[:1], spacing=20, um=9.6))   # too narrow to judge

    class Volume:
        chunk, shape = 64, np.array(SHAPE)

        def __init__(self, *_):
            pass

    monkeypatch.setattr(clean, "Volume", Volume)
    monkeypatch.setattr(clean, "BAND", band)
    monkeypatch.setattr(clean, "load_surface", lambda *_: scroll)
    monkeypatch.setattr(clean, "starts_needed", lambda *_: 40)
    clean.clean([str(tmp_path / "trace"), str(tmp_path / "strip")], Scroll("made-up", "", 0, 9.6, ""), str(tmp_path / "out"), jobs=4)
    pieces = []
    for folder in (p for p in (tmp_path / "out").iterdir() if p.is_dir()):
        assert folder.name.startswith("trace_p")
        net, head = tifxyz.read_tifxyz(folder)
        row, column = head["first_row_column"]
        pieces.append(np.full(trace.shape, np.nan))
        pieces[-1][row:row + net.shape[0], column:column + net.shape[1]] = net
        assert np.nanmax(np.abs(pieces[-1] - trace)) < 1e-3      # no vertex has moved
    assert len(pieces) >= 2
    on_the_way = (x > 275) & (x < 365)                           # between the sheets there is no right answer
    assert wrong_pairs(np.where(on_the_way, np.nan, sheet_number(trace))) > 0.4
    assert max(wrong_pairs(np.where(on_the_way, np.nan, sheet_number(p))) for p in pieces) < 0.02


@pytest.mark.parametrize("rows", [1, 2, 3, 40])
def test_climbs_of_narrow_strips(rows):
    """Any strip gets an answer; one too narrow for the coarse grid gets "unknown"."""
    class Flat(Fields):
        frame = staticmethod(lambda p: p[..., ::-1])
        sample = staticmethod(lambda p: (np.broadcast_to([0, 1.0, 0], p.shape), np.full(p.shape[:-1], 0.05)))

    z, x = np.meshgrid(np.arange(rows) * 12.0, np.arange(40) * 12.0, indexing="ij")
    climbs = object.__new__(Flat).climbs(np.stack([z, 0 * z, x], -1))
    assert set(climbs) == set(LINKS)
    assert (np.concatenate([c.ravel() for c in climbs.values()]) == UNKNOWN).all() == (rows <= THIN)


def test_patches_that_are_no_papyrus(monkeypatch):
    """The scan is masked below y = 160 and has a holder below z = 64; sheets begin at y = 224."""
    cells = {"scan": np.full((40, 40, 40), 100, "u1"), "surface": np.full((40, 40, 40), 64, "u1")}
    cells["scan"][:, :10] = 0
    cells["scan"][4:8] = 0
    cells["surface"][:, :14] = 20

    class Volume:
        chunk, shape = 40, np.full(3, 40)

        def __init__(self, root, _):
            self.read = lambda k: cells[root]

    monkeypatch.setattr(surface, "Volume", Volume)
    walls = Walls(Scroll("made-up", "", 0, 9.6, "surface", scan="scan", scan_level=4), (0, 0, 0), (640, 640, 640))
    z, x = np.meshgrid(np.arange(160, 560, 20.0), np.arange(160, 560, 20.0), indexing="ij")
    at = lambda y, dz=0: np.stack([z + dz, 0 * z + y, x], -1)
    assert walls.has(at(120.0)) and walls.has(at(165.0))         # outside, on the wall
    assert not walls.has(at(200.0)) and not walls.has(at(400.0))
    assert walls.has(at(400.0)[:3] * [0, 1, 1] + [30, 0, 0])     # in the holder
    cells["surface"][:] = 64                                     # sheets right at the wall: this is the outermost one
    walls = Walls(Scroll("made-up", "", 0, 9.6, "surface", scan="scan", scan_level=4), (0, 0, 0), (640, 640, 640))
    assert not walls.has(at(165.0))


@pytest.mark.parametrize("scanned", [True, False])               # with the scan, and by the shape of the scroll alone
def test_every_patch_shows_the_written_side(scanned):
    """A roll of papyrus around y = x = 256: sheets 8 voxels thick, 20 apart.  Some patches come back to front."""
    y, x = np.mgrid[0:512, 0:512] - 256.0
    roll = np.where(np.hypot(y, x) % 20 < 8, 120, 60).astype("u1")

    class Scan:
        chunk = 64

        def read(self, k):
            return np.repeat(roll[None, k[1] * 64:(k[1] + 1) * 64, k[2] * 64:(k[2] + 1) * 64], 64, 0)

    random, patches = np.random.default_rng(0), []
    for k in range(5, 12):                                       # on the inner face of sheet k
        for start in np.arange(0, 6.2, 0.9):
            h, t = np.meshgrid(np.arange(20, 230, 6.0), start + np.arange(0, 120, 6.0) / (20 * k), indexing="ij")
            net = np.stack([h, 256 + 20 * k * np.sin(t), 256 + 20 * k * np.cos(t)], -1)
            net = net[:, ::-1] if random.integers(2) else net
            patches.append((net, *(np.zeros(net.shape[:2]),) * 2, 1.0))
    outward = lambda net: (np.cross(np.gradient(net, axis=0), np.gradient(net, axis=1)) * (net - [0, 256, 256]))[..., 1:].sum() > 0
    assert 10 < sum(outward(p[0]) for p in patches) < len(patches) - 10
    for top_down in (None, True, False):                         # False: the last slice is the top of the scroll, and the first row too
        for net, _, _, _, odds in facing.turned(patches, Scan() if scanned else None, top_down):
            assert outward(net) and odds > 2 and (net[-1, 0, 0] > net[0, 0, 0]) == (top_down is not False)


@pytest.fixture
def store(tmp_path, scroll, monkeypatch):
    class Volume:
        chunk = 64

        def __init__(self, *_):
            self.stored = list

    monkeypatch.setattr(tracks, "Volume", Volume)
    monkeypatch.setattr(tracks, "load_surface", lambda *_: scroll)
    return tracks.tracks(Scroll("made-up", "", 0, 9.6, ""), 100, 500, str(tmp_path), jobs=2)


def test_tracks_run_along_the_sheets(store):
    assert not tracks._NOW
    points = np.fromfile(f"{store}/coordinates.i32", "<i4").reshape(-1, 3)
    ends, family = np.fromfile(f"{store}/offsets.i64", "<i8"), np.fromfile(f"{store}/family_codes.i8", "i1")
    assert ends[-1] == len(points) and np.diff(ends).min() >= tracks.SHORTEST and points[:, 0].min() >= 100 and points[:, 0].max() < 500
    number = sheet_number(points.astype(float))
    across = np.repeat([np.ptp(points[a:b, 1]) > 0 for a, b in zip(ends, ends[1:])], np.diff(ends))   # planes along y run along these sheets
    free = across & (np.abs(points[:, [0, 2]] - 320).max(1) > 110)   # away from the glued spot
    assert np.mean(np.abs(number - np.rint(number))[free] * SPACING < 3) > 0.99
    for lines in (0, 1):                                         # within slices, and upright
        on = np.repeat(family == lines, np.diff(ends))
        assert set(np.rint(number[on & free]).astype(int)) >= set(range(11))
    whole = [np.ptp(points[a:b, 2]) for a, b, f in zip(ends, ends[1:], family) if f == 0]
    assert np.median(whole) > 500                                # a line runs through the whole slice


@pytest.mark.parametrize("sense", (1, 0))
def test_count_gives_the_numbers_of_lattice_unroll(tmp_path, store, monkeypatch, sense):
    lattice = pytest.importorskip("lattice_unroll.lattice")     # pip install git+https://github.com/mrwatts88/lattice-unroll
    from sheetvote import count

    axis = tmp_path / "axis.json"
    axis.write_text(json.dumps({"control_points": [dict(x=320, y=-900, z=0), dict(x=330, y=-880, z=640)]}))
    monkeypatch.setattr(count, "STEP", 1000)                     # many short stretches, so that their borders are tried too
    count.main(store, axis, tmp_path / "mine", sense, 2)
    band, = (tmp_path / "mine").glob("band_*.npz")
    settings = "--w-cross 8 --w-near 4 --split-rounds 2 --tail-rel 0.0005 --hold-mod 0 --no-surfaces".split()
    mine = np.load(tmp_path / "mine/wind.npz")
    lattice.main([str(store), str(axis), *band.stem.split("_")[1:], str(tmp_path / "its"), "--sense", str(int(mine["sense"])), *settings])
    its = np.load(tmp_path / "its/wind.npz")
    assert (mine["wind"] == its["wind"]).all() and mine["shift"] == its["shift"]
    assert (np.load(band)["zyx"] == np.load(tmp_path / "its" / band.name)["zyx"]).all()
    known = mine["wind"] > -30000                                # and they are the numbers of the sheets
    assert known.mean() > 0.9 and np.mean(np.abs(np.diff(np.unique(mine["wind"][known]))) == 1) == 1


def test_votes_from_outside_join_what_the_traces_do_not(tmp_path, scroll, monkeypatch):
    """No trace crosses slices 290 to 310.  Below and above are numbered together only when somebody else says how they lie to each other."""
    pytest.importorskip("lattice_unroll.lattice")
    from sheetvote import count

    monkeypatch.setattr(tracks, "Volume", type("Volume", (), dict(chunk=64, __init__=lambda self, *_: None, stored=lambda self, rows: list(rows))))
    monkeypatch.setattr(tracks, "load_surface", lambda *_: scroll)
    parts = [tracks.tracks(Scroll("made-up", "", 0, 9.6, ""), low, high, str(tmp_path / str(low)), jobs=2) for low, high in ((100, 290), (310, 500))]
    both = tmp_path / "both"
    both.mkdir()
    for name, kind in (("coordinates.i32", "<i4"), ("z_bounds.i32", "<i4"), ("family_codes.i8", "i1"), ("offsets.i64", "<i8")):
        first, second = (np.fromfile(f"{part}/{name}", kind) for part in parts)
        np.concatenate([first, first[-1] + second[1:]] if name == "offsets.i64" else [first, second]).tofile(both / name)
    points = np.fromfile(both / "coordinates.i32", "<i4").reshape(-1, 3)
    (both / "metadata.json").write_text(json.dumps(dict(z=[100, 500], point_count=len(points))))
    (tmp_path / "axis.json").write_text(json.dumps({"control_points": [dict(x=320, y=-900, z=0), dict(x=330, y=-880, z=640)]}))
    zyx, *_ = count.load(both, 100, 500)
    sheet, rng = np.rint(sheet_number(zyx.astype(float))).astype(int), np.random.default_rng(0)
    i, j = rng.choice(np.flatnonzero(zyx[:, 0] < 290), 3000), rng.choice(np.flatnonzero(zyx[:, 0] > 310), 3000)
    np.savez(tmp_path / "votes.npz", i=i, j=j, d=(sheet[j] - sheet[i]).astype(np.int8))
    alone, joined = ({}, {})
    for found, *votes in ((alone,), (joined, tmp_path / "votes.npz")):
        count.main(both, tmp_path / "axis.json", tmp_path / f"out{len(votes)}", 1, 2, *votes)
        wind = np.load(tmp_path / f"out{len(votes)}/wind.npz")["wind"].astype(int)
        found.update(known=(wind > -30000).mean(), right=np.unique((wind - sheet)[wind > -30000], return_counts=True)[1].max() / (wind > -30000).sum())
    assert alone["known"] < 0.6 and joined["known"] > 0.9 and joined["right"] > 0.97


def test_only_the_density_is_put_right(tmp_path):
    values, zlib = np.random.default_rng(0).integers(0, 256, (3, 2, 64, 64, 64), "u1"), get_codec({"id": "zlib"})
    for name, chunks in zip(("nx", "ny", "density"), values):
        for k, chunk in enumerate(chunks):
            (tmp_path / name / "2" / str(k) / "0").mkdir(parents=True)
            (tmp_path / name / "2" / str(k) / "0" / "0").write_bytes(zlib.encode(chunk.tobytes()))
        head = {"shape": [128, 64, 64], "chunks": [64] * 3, "dtype": "|u1", "compressor": {"id": "zlib"}, "dimension_separator": "/"}
        (tmp_path / name / "2" / ".zarray").write_text(json.dumps(head))
    made_up = Scroll("made-up", "", 0, 8.64, "", fields=tuple(str(tmp_path / n) for n in ("nx", "ny", "density")), fields_level=2)
    spiral.copy_normals(made_up, 0, 512, tmp_path / "copy")
    copies = [volume.Volume(str(tmp_path / "copy" / f"las_008_{n}.ome.zarr"), 2) for n in ("nx", "ny", "grad_mag")]
    copied = np.array([[v.read((k, 0, 0)) for k in (0, 1)] for v in copies])
    assert (copied[:2] == values[:2]).all()
    shown, real = values[2].ravel(), copied[2].ravel()
    assert (real[shown == 0] == 0).all() and (real[shown > 0] > 0).all()     # 0 = nothing known
    assert (real[shown == 100] == 78).all()                      # 0.1 windings a voxel shown, 0.0776 there
    assert (np.diff(real[np.argsort(shown, kind="stable")].astype(int)) >= 0).all() and (real[shown > 9] < shown[shown > 9]).all()


def test_both_forms_of_the_fit_input(monkeypatch, tmp_path):
    """villa's fitter wants the three kinds of points all on or all off; the commands name files that are there; two windows never share a cache."""
    monkeypatch.setattr(spiral, "Volume", lambda root, level: SimpleNamespace(shape=np.array([100, 200, 300])))
    paris, there = scrolls.find("PHercParis4"), lambda name: json.loads((tmp_path / "a" / name).read_text())
    text = spiral.recipe(paris, 0, 50, tmp_path / "a", 1, 3300, "HERE")
    spiral.recipe(paris, 50, 100, tmp_path / "b", 1, 3300, "HERE")
    new, old = there("overrides.json"), there("overrides_5a4388f.json")
    roles = {k for k in new if "_pcl_" in k and k.startswith("input_use")}
    assert len(roles) == 3 and all(new[k] and not old[k] for k in roles) and {k for k in new if new[k] != old.get(k)} == roles | {"input_use_patch_overlaps"}
    assert there("dataset/spiral-inputs.json")["volume_uuid"] in text and there("dataset/spiral-inputs.json")["volume_uuid"].endswith("-level2")
    made = {name for name in re.findall(r"HERE/([\w./-]+json)", text)}
    assert made >= {"overrides.json", "overrides_5a4388f.json", "dataset/spiral-inputs.json"}
    assert all((tmp_path / "a" / name).exists() for name in made - {"dataset/drawn_control_points.json"})
    assert len({(tmp_path / k / "dataset/lasagna_inputs/window.lasagna.json").read_text() for k in "ab"}) == 2      # its hash is the name in the fitter's cache


def test_middle_line(monkeypatch, tmp_path):
    """A published middle line is in full voxels of the scan, the patches of PHerc. Paris 4 are two levels deeper.  Your own file stays as it is."""
    line = json.dumps({"control_points": [dict(x=40, y=80, z=400), dict(x=4, y=8, z=0)]}).encode()
    monkeypatch.setattr(spiral, "fetch", lambda url: line)
    (tmp_path / "own.json").write_bytes(line)
    for own, points in ((None, [dict(x=1, y=2, z=0), dict(x=10, y=20, z=100)]), (tmp_path / "own.json", [dict(x=4, y=8, z=0), dict(x=40, y=80, z=400)])):
        spiral.middle_line(scrolls.find("PHercParis4"), own, tmp_path / "line.json")
        assert json.loads((tmp_path / "line.json").read_text())["control_points"] == points


def test_patches_are_cut_where_the_count_changes(tmp_path):
    """A spiral sheet with 40 voxels between the windings.  One patch stays on its winding, across the place where the angle
    starts again; the other one climbs to the next winding half way."""
    place = lambda z, turn, winding: np.stack([z, 1000 + (400 + 40 * (winding + turn)) * np.sin(2 * np.pi * turn), 1000 + (400 + 40 * (winding + turn)) * np.cos(2 * np.pi * turn)], -1)
    z, turn, winding = np.meshgrid(np.arange(0, 600, 8.0), np.arange(-0.5, 0.5, 0.001), np.arange(8), indexing="ij")
    (tmp_path / "whole/windings").mkdir(parents=True)
    np.savez(tmp_path / "whole/windings/band_0_600.npz", zyx=place(z, turn, winding).reshape(-1, 3))
    np.savez(tmp_path / "whole/windings/wind.npz", wind=winding.ravel().astype(int), sense=1)
    (tmp_path / "whole/axis.json").write_text(json.dumps({"control_points": [dict(x=1000, y=1000, z=0)]}))
    z, turn = np.meshgrid(np.arange(20, 580, 20.0), 0.45 + np.arange(40) * 0.006, indexing="ij")
    good, bad = place(z, turn, 3.0), place(z, turn, 3 + (turn > 0.56))
    for name, net in (("good", good), ("bad", bad)):
        tifxyz.write_tifxyz(tmp_path / "whole/patches", name, tifxyz.tifxyz_files(net, spacing=20, um=9.6))
    spiral.cut_by_count(tmp_path / "whole", tmp_path / "pieces", 9.6, 2)
    found = {}
    for folder in (tmp_path / "pieces/patches").iterdir():
        net, _ = tifxyz.read_tifxyz(folder)
        found.setdefault(folder.name[:-3], []).append(net[np.isfinite(net[..., 0])])
    assert len(found["good"]) == 1 and len(found["good"][0]) == good[..., 0].size
    assert len(found["bad"]) == 2
    for piece in found["bad"]:
        turns = np.arctan2(piece[:, 1] - 1000, piece[:, 2] - 1000) / 2 / np.pi % 1
        assert np.ptp(np.rint((np.hypot(*(piece[:, 1:] - 1000).T) - 400) / 40 - turns)) == 0


def test_strips_beside_our_patches(tmp_path, monkeypatch):
    """The same spiral sheet, a window with one patch of ours, and strips of other people: one runs round the scroll, one up the
    scroll (it lies on the back of the papyrus), one is small, one lies above the window."""
    monkeypatch.syspath_prepend(str(Path(__file__).parents[1] / "bench"))
    from add_strips import add
    place = lambda z, turn, winding: np.stack([z, 1000 + (400 + 40 * (winding + turn)) * np.sin(2 * np.pi * turn), 1000 + (400 + 40 * (winding + turn)) * np.cos(2 * np.pi * turn)], -1)
    grid = lambda low, high, start, end, step: np.meshgrid(np.arange(low, high, step), np.arange(start, end, step / 3260), indexing="ij")      # winding 3 is 3260 voxels long
    z, turn, winding = np.meshgrid(np.arange(0, 600, 8.0), np.arange(-0.5, 0.5, 0.001), np.arange(8), indexing="ij")
    (tmp_path / "window/whole/windings").mkdir(parents=True)
    np.savez(tmp_path / "window/whole/windings/band_0_600.npz", zyx=place(z, turn, winding).reshape(-1, 3))
    np.savez(tmp_path / "window/whole/windings/wind.npz", wind=winding.ravel().astype(int), sense=1)
    (tmp_path / "window/whole/axis.json").write_text(json.dumps({"control_points": [dict(x=1000, y=1000, z=0)]}))
    (tmp_path / "window/request.json").write_text(json.dumps(dict(z=[0, 600])))
    (tmp_path / "window/overrides.json").write_text("{}")
    tifxyz.write_tifxyz(tmp_path / "window/pieces/patches", "ours", tifxyz.tifxyz_files(place(*grid(20, 580, -0.2, 0.05, 20), 3.0), spacing=20, um=9.6))
    for name, box in dict(round=(200, 320, -0.3, 0.3), up=(20, 580, 0.1, 0.14), small=(100, 280, 0.2, 0.23), above=(700, 900, -0.3, 0.3)).items():
        tifxyz.write_tifxyz(tmp_path / "strips/fibres", name, tifxyz.tifxyz_files(place(*grid(*box, 5), 3.0), spacing=5, um=9.6))
    add(tmp_path / "window", tmp_path / "strips", jobs=2)
    off = {}
    for folder in (tmp_path / "window/pieces/patches").iterdir():
        p = tifxyz.read_tifxyz(folder)[0]
        p = p[np.isfinite(p[..., 0])]
        off[folder.name] = np.hypot(*(p[:, 1:] - 1000).T) - 520 - 40 * np.arctan2(p[:, 1] - 1000, p[:, 2] - 1000) / 2 / np.pi
    assert sorted(off) == ["ours", "strip_round_00", "strip_up_00"]      # half of the draws are theirs without the small one
    assert abs(off["strip_round_00"]).max() < 0.1 and np.allclose(off["strip_up_00"], -4, atol=0.1)
    with pytest.raises(SystemExit, match="has its strips already"):
        add(tmp_path / "window", tmp_path / "strips")


def test_rays_stop_where_the_count_contradicts_itself(tmp_path, monkeypatch):
    """A spiral sheet with 40 voxels between the windings, in patches of one winding each.  In a quarter of the scroll the count has
    lost a winding between 4 and 5.  Winding 5 has a slit there: a ray through it cannot see the mistake, the rays beside it can."""
    (tmp_path / "linked").mkdir()
    (tmp_path / "axis.json").write_text(json.dumps({"control_points": [dict(x=1000, y=1000, z=0)]}))
    rows = ["patch,agree,winding,used"]
    for winding in range(8):
        for start in np.arange(-0.5, 0.49, 0.05):
            z, turn = np.meshgrid(np.arange(20, 580, 12.0), start + np.arange(0, 0.08, 12 / (2 * np.pi * (400 + 40 * winding))), indexing="ij")
            out = 400 + 40 * (winding + turn)
            net = np.stack([z, 1000 + out * np.sin(2 * np.pi * turn), 1000 + out * np.cos(2 * np.pi * turn)], -1)
            lost = winding >= 5 and 0 < turn.mean() < 0.25
            if winding == 5:
                net[(np.abs(z - 300) < 150) & (np.abs(turn - 0.12) * 2 * np.pi * out < 12)] = np.nan
            tifxyz.write_tifxyz(tmp_path / "patches", f"{winding}_{start:.2f}", tifxyz.tifxyz_files(net, spacing=12, um=9.6))
            rows.append(f"{winding}_{start:.2f},1.0,{winding - lost},1")
    (tmp_path / "linked/patches.csv").write_text("\n".join(rows))

    def told():
        links.tell(tmp_path, 1, rays=8000, jobs=2)
        steps = []
        for ray in json.loads((tmp_path / "linked/drawn_control_points.json").read_text())["collections"].values():
            x, y, number = np.array([(*p["p"][:2], p["wind_a"]) for p in ray["points"].values()]).T
            steps.append((np.rint(np.diff(np.hypot(x - 1000, y - 1000)) / 40), np.diff(number)))
        true, said = np.concatenate(steps, 1)
        return len(steps), np.mean(np.abs(true) > 3), np.mean(true != said)

    rays, far, wrong = told()
    assert rays == 8000 and far > 0.2 and wrong < 1e-3
    monkeypatch.setattr(links, "CLOSE", 0.0)                     # every ray for itself
    assert told()[2] > 3 * wrong


@pytest.mark.parametrize("top_down, level", [(True, 0), (False, 2)])
def test_windings_of_a_fit_are_flat_and_end_with_the_papyrus(tmp_path, monkeypatch, top_down, level):
    """Two windings as the fitter writes them: vertices 24 and 28 voxels apart, on into the empty scan above slice 640.
    The fit is in voxels of the patches (level 2 of a fine scan); what is written is in full voxels of the scan."""
    place = lambda z, turn, winding: np.stack([z, 1000 + (500 + 40 * (winding + turn)) * np.sin(2 * np.pi * turn), 1000 + (500 + 40 * (winding + turn)) * np.cos(2 * np.pi * turn)], -1)
    for winding in (10, 11):
        z, turn = np.meshgrid(np.arange(103, 1300, 24.0), np.arange(0.95, 0, -28 / (2 * np.pi * (500 + 40 * winding))), indexing="ij")   # from the outside to the inside
        tifxyz.write_tifxyz(tmp_path / "fit", f"w{winding:03d}_spliced", tifxyz.tifxyz_files(place(z, turn, winding), spacing=20, um=10))
    z, turn = np.meshgrid(np.arange(100, 400, 20.0), np.arange(0.2, 0.5, 0.003), indexing="ij")
    tifxyz.write_tifxyz(tmp_path / "made/dataset/verified_patches", "patch", tifxyz.tifxyz_files(place(z, turn, 10), spacing=20, um=10))
    (tmp_path / "made/dataset/umbilicus.json").write_text(json.dumps({"control_points": [dict(x=1000, y=1000, z=0)]}))

    class Volume:
        chunk, shape = 40, np.array([80, 160, 160])

        def __init__(self, *_):
            pass

        def read(self, k):
            return np.full((40, 40, 40), 100 * (k[0] == 0), "u1")

    monkeypatch.setattr(surface, "Volume", Volume)               # voxels of 16: slices 0 to 639 hold papyrus
    made_up = Scroll("made-up", "", level, 10.0, "", scan="scan", scan_level=4 + level, top_down=top_down)
    windings.windings(made_up, tmp_path / "fit", tmp_path / "made", tmp_path / "out", add=5, name="x")
    assert sorted(p.name for p in (tmp_path / "out").iterdir()) == ["windings.csv", "x_w015", "x_w016"]
    for winding in (10, 11):
        net, meta = tifxyz.read_tifxyz(tmp_path / f"out/x_w{winding + 5:03d}")
        assert meta["winding"] == winding + 5 and meta["winding_in_the_fit"] == winding and meta["scale"][0] == 1 / (20 * 2 ** level)
        assert abs(meta["area_cm2"] - np.isfinite(net[..., 0]).sum() * 4e-4) < 1e-3
        net /= 2 ** level
        assert 600 < np.nanmax(net[..., 0]) < 640 and np.nanmin(net[..., 0]) < 104
        for axis in (0, 1):
            assert abs(np.nanmedian(np.linalg.norm(np.diff(net, axis=axis), axis=-1)) - 20) < 0.2
        turn = np.arctan2(net[..., 1] - 1000, net[..., 2] - 1000) / 2 / np.pi % 1
        assert np.nanmax(np.abs(np.hypot(net[..., 1] - 1000, net[..., 2] - 1000) - 500 - 40 * (winding + turn))) < 0.5      # still on its sheet
        outward = (np.cross(np.gradient(net, axis=0), np.gradient(net, axis=1)) * (net - [0, 1000, 1000]))[..., 1:].sum(-1)
        assert np.nanmin(outward) > 0 and (net[-1, 5, 0] > net[0, 5, 0]) == top_down
        support = tifffile.imread(tmp_path / f"out/x_w{winding + 5:03d}/support.tif").astype(bool)
        inside = (net[..., 0] < 390) & (turn > 0.21) & (turn < 0.49)
        assert support.shape == net.shape[:2] and not support[(net[..., 0] > 410) | (turn < 0.19) | (turn > 0.51)].any()
        assert support[inside].all() if winding == 10 else not support.any()
    with pytest.raises(SystemExit, match="already"):             # nothing of two runs in one folder
        windings.windings(made_up, tmp_path / "fit", tmp_path / "made", tmp_path / "out", name="x")


@pytest.mark.parametrize("way, grows", [(1, 1), (-1, 1), (1, -1)])
def test_finished_windings_take_the_place_of_a_count(tmp_path, way, grows):
    """A spiral with 20 voxels between the windings, one surface a turn, vertices 18 voxels apart, a hole in every winding, the ends
    torn, in some of them two rows of which only a crumb is left, in the wrong columns, in others the upper half laid out beside the lower
    one, so that a row goes round twice.  ``way``: does the angle grow along the columns?
    ``grows``: does the last column lead to the next number or to the one before?"""
    rng, first = np.random.default_rng(0), 0.13
    out = lambda number: 300 + 20 * number                       # number = the turns so far
    (tmp_path / "axis.json").write_text(json.dumps({"control_points": [dict(x=1000, y=1000, z=0)]}))
    for winding in range(1, 25):
        z, share = np.meshgrid(np.arange(1, 700, 18.0), np.linspace(0, 1, int(2 * np.pi * out(winding) / 18)), indexing="ij")
        share += 0.6 * share * (1 - share)                       # pressed: the angle does not grow evenly
        radius, angle = out(winding + grows * share), 2 * np.pi * (first + way * share)
        net = np.stack([z, 1000 + radius * np.sin(angle), 1000 + radius * np.cos(angle)], -1)
        net[10:14, 20:30] = np.nan
        for row in range(0, len(net), 5):
            net[row, -rng.integers(1, 60):] = np.nan
        for row, ahead in ((16, 0.4), (17, 0.8)) if winding % 7 == 5 else ():
            shift = int(ahead * net.shape[1])
            crumb = net[row, shift:shift + 4].copy()
            net[row] = np.nan
            net[row, :4] = crumb
        if winding % 7 in (3, 6):
            half = len(net) // 2
            net = np.concatenate([net[:half], np.full((half, 25, 3), np.nan), net[half:2 * half]], axis=1)
        tifxyz.write_tifxyz(tmp_path / "theirs", f"w{winding:03d}", tifxyz.tifxyz_files(net, spacing=18, um=9.4, volume_uuid="v"))
    assert numbered.count_from(tmp_path / "theirs", 200, 500, tmp_path, "v", 0, 2) == way * grows
    place = np.load(tmp_path / "windings/band_200_500.npz")["zyx"].astype(float)
    solved = np.load(tmp_path / "windings/wind.npz")
    assert place[:, 0].min() < 190 and place[:, 0].max() > 510 and len(place) == len(solved["wind"])
    y, x = place[:, 1:].T - 1000
    whole = solved["wind"] + int(solved["sense"]) * np.arctan2(y, x) / 2 / np.pi - (np.hypot(y, x) - 300) / 20      # the same for all points
    assert np.ptp(whole) < 0.2
    line = tmp_path / "axis.json"
    below, above = (dict(zip(map(tuple, p.tolist()), n.tolist())) for p, n, _ in (numbered.numbers_of(tmp_path / "theirs", *z, line, "v", 0, 2) for z in ((100, 340), (320, 600))))
    assert len(below.keys() & above.keys()) > 1000 and all(above[p] == below[p] for p in below.keys() & above.keys())      # windows on top of each other
    with pytest.raises(SystemExit, match="that fit slices"):     # the scroll winds the other way
        numbered.count_from(tmp_path / "theirs", 200, 500, tmp_path, "v", -way * grows, 2)
    with pytest.raises(SystemExit, match="lies in scan v"):
        numbered.count_from(tmp_path / "theirs", 200, 500, tmp_path, "another", 0, 2)


def test_published_patches_of_a_window(tmp_path):
    z, x = np.meshgrid(np.arange(0, 100, 5.0), np.arange(100, 200, 5.0), indexing="ij")
    patch = lambda low: (np.stack([z + low, x, x], -1), np.ones(z.shape, "u1"), np.ones(z.shape), 1.0, 3.0)
    tifxyz.pack(tmp_path / "made_z00000_s2.npz", [patch(1), patch(301), patch(801)], dict(level=2, spacing=5, um=8.0, volume="v"))
    cli.export([str(tmp_path / "made_z00000_s2.npz")], str(tmp_path / "made.zip"))
    cli.export([str(tmp_path / "made_z00000_s2.npz")], str(tmp_path / "made"))
    for source in ("made.zip", "made"):
        (tmp_path / f"from_{source}/left").mkdir(parents=True)        # by a run that was stopped
        numbered.published(tmp_path / source, 350, 500, tmp_path / f"from_{source}", 2, "v")
        (folder,) = (tmp_path / f"from_{source}").iterdir()
        net, meta = tifxyz.read_tifxyz(folder)
        assert folder.name == "made_z00000_s2_00001" and np.allclose(net, patch(301)[0]) and abs(meta["scale"][0] - 1 / 5) < 1e-9
        assert abs(meta["area_cm2"] - 400 * (5 * 8e-4) ** 2) < 1e-3
    with pytest.raises(SystemExit, match="no patch"):
        numbered.published(tmp_path / "made", 5000, 6000, tmp_path / "none", 2, "v")
    with pytest.raises(SystemExit, match="lies in scan v"):
        numbered.published(tmp_path / "made.zip", 350, 500, tmp_path / "other", 2, "another")


def test_what_is_published_is_fetched_once(tmp_path, monkeypatch):
    (tmp_path / "X/windings/w001").mkdir(parents=True)
    for name in ("x.tif", "y.tif", "z.tif", "meta.json", "confidence.tif"):
        (tmp_path / "X/windings/w001" / name).write_text(name)
    with tarfile.open(tmp_path / "X-windings.tar.xz", "w:xz") as archive:
        archive.add(tmp_path / "X", "X")
    (tmp_path / "X_s2.zip").write_bytes(b"the first half")
    for kind, name in (("windings", "{}-windings.tar.xz"), ("patches", "{}_s2.zip")):
        monkeypatch.setitem(numbered.RELEASES, kind, f"{tmp_path.as_uri()}/{name}")
    folder = numbered.download("windings", "X", tmp_path)
    assert sorted(file.name for file in (folder / "w001").iterdir()) == ["meta.json", "x.tif", "y.tif", "z.tif"]
    (tmp_path / "X-windings.tar.xz").unlink()
    assert numbered.download("windings", "X", tmp_path) == folder
    with pytest.raises(SystemExit, match="half way"):
        numbered.download("patches", "X", tmp_path)
    assert not (tmp_path / "patches.zip").exists()


def test_a_folder_is_for_one_window(tmp_path):
    out, request = tmp_path / "out", dict(z=[0, 10])
    spiral.begin(out, request)
    for name in ("whole", "pieces", "dataset"):
        (out / name).mkdir()
    spiral.begin(out, request)                                   # stopped half way: the count stays, what comes after it is made again
    assert (out / "whole").exists() and not (out / "pieces").exists() and not (out / "dataset").exists()
    with pytest.raises(SystemExit, match="something else"):
        spiral.begin(out, dict(z=[5, 10]))
    (out / "overrides.json").touch()
    with pytest.raises(SystemExit, match="ready"):
        spiral.begin(out, request)
    (tmp_path / "foreign/pieces").mkdir(parents=True)
    with pytest.raises(SystemExit, match="another folder"):
        spiral.begin(tmp_path / "foreign", request)
    assert (tmp_path / "foreign/pieces").exists()


def test_a_failed_export_keeps_the_old_zip(tmp_path):
    (tmp_path / "good.zip").write_bytes(b"old")
    for files in (["missing.npz"], ["a/run.npz", "b/run.npz"]):
        with pytest.raises((OSError, SystemExit)):
            cli.export(files, str(tmp_path / "good.zip"))
        assert (tmp_path / "good.zip").read_bytes() == b"old"


def test_folders_are_judged_in_the_voxels_of_their_scan(tmp_path):
    """Patches name their scan: those of PHerc. 1447 are in its full voxels of 8.64 um, those of Paris 4 are looked at two levels deeper."""
    z, x = np.meshgrid(np.arange(1, 400, 20.0), np.arange(1, 400, 20.0), indexing="ij")
    for name, level in (("PHerc1447", 0), ("PHercParis4", 2)):
        scan = scrolls.find(name)
        assert scan.level == level
        tifxyz.write_tifxyz(tmp_path / name, "patch", tifxyz.tifxyz_files(np.stack([z, z, x], -1), spacing=20, um=scan.um / 2 ** level, volume=scan.volume))
        (net, spacing), *_ = (found := judge.read_patches(tmp_path / name, None, None))[0]
        assert found[1:] == (level, scan.um) and spacing == 20 / 2 ** level and np.nanmax(net) == 381 / 2 ** level
    tifxyz.pack(tmp_path / "nothing.npz", [], {})
    assert judge.read_patches(tmp_path / "nothing.npz", None, None)[0] == []
