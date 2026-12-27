# /// script
# requires-python = ">=3.12"
# dependencies = [
#   "lattice-unroll @ git+https://github.com/mrwatts88/lattice-unroll@43945167dbd502e277c56dca75ba97e78144ce6a",
#   "torch>=2.6", "timm>=1.0", "einops", "huggingface-hub", "numpy", "scipy", "numcodecs", "urllib3",
# ]
# ///
"""The team's winding surface model has a say in the winding count.

    uv run --python 3.13 vote.py SCAN LEVEL TRACK_STORE AXIS.json OUT.npz [CUBES]        SCAN = Zarr folder, URL or key of the open-data bucket

In a cube of 192 voxels the model (https://huggingface.co/scrollprize/winding_surface_model_v3) gives every voxel a phase: a whole
number on every sheet, one less on the next sheet outwards.  Two traces in one cube then have a vote for how many windings lie
between them, up to five.  count.py takes these votes beside its own: i, j = points of the traces, d = windings that j lies further
out than i.  The cubes are drawn at random, 11 for every 10 slices: they reach about a fifth of the traces (docs/SPIRAL.md).

Needs an NVIDIA card with 4 GB free and one to two seconds a cube.  Network code: laoniandisko/trigeo-ink-3d (MIT), fetched at a
fixed commit; its normalisations are done slab by slab here, the same numbers with 3.6 GB instead of 12."""
import hashlib
import json
import os
import sys
import time
import types
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
from count import load, owner
from huggingface_hub import hf_hub_download
from scipy.spatial import cKDTree
from volume import Volume

WEIGHTS = dict(repo_id="scrollprize/winding_surface_model_v3", filename="winding_surface_model_v3.pt", revision="c465422ef757649cbe3e4c9e0c98316129453e71")
CHECKSUM = "f4a8747c12cf499ead3cb25ece58ee812b20f88eb102768046b8b601c720e0d9"
CODE = "https://raw.githubusercontent.com/laoniandisko/trigeo-ink-3d/d6f332edade849b72b4ac7a0882d9dc9bd9bc160/"
FILES = ["atlas_ink_3d/models/" + name for name in ("wsm_v2.py", "atlas_blocks.py", "dinovol/__init__.py", "dinovol/dinov2_eva.py", "dinovol/patch_encode_decode.py", "dinovol/point_embeddings.py", "dinovol/rope.py", "dinovol/vendor_model.py")]
CUBE, EDGE, BOX = 192, 14, 144                                   # voxels: of a cube, of its rim that says nothing, between places to draw a cube
INNER = 150                                                      # voxels around the middle line, where the direction outwards is unsure
REACH, FAR, MOST = 120.0, 5, 8                                   # voxels and windings between two traces with a vote; votes of a trace
T0 = time.time()


def log(*a):
    print(f"{time.time() - T0:.0f} s", *a, flush=True)


# ---- the model

def slabs(x):
    return [x[:, :, a:a + 16] for a in range(0, x.shape[2], 16)]


def layer_norm(self, x):
    w, b = self.weight[None, :, None, None, None], self.bias[None, :, None, None, None]
    for part in slabs(x):
        y = part.float()
        y -= y.mean(1, keepdim=True)
        y /= (y.pow(2).mean(1, keepdim=True) + self.eps).sqrt()
        part.copy_(y * w + b)
    return x


def group_norm(self, x):
    groups, count = self.num_groups, x[0].numel() / self.num_groups
    flat = lambda part: part.float().reshape(1, groups, -1)
    mean = sum(flat(p).double().sum(2) for p in slabs(x)) / count
    var = sum((flat(p).double() - mean[..., None]).pow(2).sum(2) for p in slabs(x)) / count
    wide = lambda t: t.float().repeat_interleave(x.shape[1] // groups, 1)[:, :, None, None, None]
    w, b = self.weight[None, :, None, None, None] / (wide(var) + self.eps).sqrt(), self.bias[None, :, None, None, None]
    for part in slabs(x):
        part.copy_((part.float() - wide(mean)) * w + b)
    return x


def block(self, x):
    y = F.silu(self.norm_first(self.first(x)), inplace=True)
    skip = self.skip(x)
    y = self.norm_second(self.second(y))
    y += skip
    return F.silu(y, inplace=True)


def larger(x, size):
    """Trilinear, eight channels at a time: autocast would keep all of them in 32 bits."""
    return torch.cat([F.interpolate(c.float(), size=(size,) * 3, mode="trilinear", align_corners=False).to(x.dtype) for c in x.split(8, 1)], 1)


class WindingModel:
    def __init__(self):
        cache = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "sheetvote" / CODE.split("/")[-2]
        for name in FILES:
            if not (cache / name).exists():
                (cache / name).parent.mkdir(parents=True, exist_ok=True)
                part = cache / f"{name}.part"
                part.write_bytes(urllib.request.urlopen(CODE + name).read())
                part.rename(cache / name)
        sys.path.insert(0, str(cache))
        from atlas_ink_3d.models import wsm_v2 as net
        from atlas_ink_3d.models.dinovol.patch_encode_decode import LayerNormNd
        path = os.environ.get("WINDING_MODEL") or hf_hub_download(**WEIGHTS)
        with open(path, "rb") as file:
            if hashlib.file_digest(file, "sha256").hexdigest() != CHECKSUM:
                raise SystemExit(f"{path} is not version 3 of the winding surface model")
        saved = torch.load(path, map_location="cpu", weights_only=True, mmap=True)
        model = net.WindingSurfaceModelV2(pooled_phasor_grid=int(saved["cfg"].get("pooled_phasor_grid", 16)), pooled_phasor_max_turns=float(saved["cfg"].get("pooled_phasor_max_turns", 0.55)))
        model.load_state_dict(saved["ema_model"])
        net._trilinear_up = lambda x, size: larger(x, size[0])
        for part in model.modules():
            if isinstance(part, LayerNormNd):
                part.forward = types.MethodType(layer_norm, part)
            elif isinstance(part, torch.nn.GroupNorm):
                part.forward = types.MethodType(group_norm, part)
            elif type(part).__name__ == "_AtlasBlock":
                part.forward = types.MethodType(block, part)
            elif isinstance(part, torch.nn.SiLU):
                part.inplace = True
        self.code, self.net = net, model.cuda().eval()

    @torch.no_grad()
    def __call__(self, cube):
        """bytes (192, 192, 192) -> the phase, and how likely every voxel lies on a sheet"""
        x = torch.as_tensor(cube).cuda().float()
        inside = x > 0
        v = x[inside]
        x = torch.where(inside, (x - v.mean()) / v.std(unbiased=False).clamp_min(1e-6), 0.0)[None, None]      # as v3 was trained: over the voxels above 0
        with torch.autocast("cuda", dtype=torch.bfloat16):
            phase, band = self._forward(x, inside[None, None])
        return phase.float().cpu().numpy(), band.float().cpu().numpy()

    def _forward(self, x, inside):
        m, size = self.net, x.shape[-1]
        f = m.backbone.forward_features(x)
        token = f.pop("x_norm_patchtokens").transpose(1, 2).reshape(1, 480, *(size // 8,) * 3)
        skips = list(f.pop("embed_skips")[:3])
        del f
        y24, y48, y96, feature = m.decoder(x, token, skips)
        band = m.heads["band"](feature).float().sigmoid()
        with torch.autocast("cuda", enabled=False):
            p = m.heads["phi_24"](y24.float())
            p = larger(p, size // 4) + m.heads["delta_phi_48"](y48.float())
            p = larger(p, size // 2) + m.heads["delta_phi_96"](y96.float())
            del y24, y48, y96
            p = p - p.mean(dim=(2, 3, 4), keepdim=True)
            full, shift, _ = self.code.align_phase_circular_3d(larger(p, size), band)
            half = p - shift.view(-1, 1, 1, 1, 1)
        fine = m.heads["phasor"](feature, x, inside.float(), full, half, band)
        return (full + larger(fine, size))[0, 0], band[0, 0]


# ---- the votes

class Points:
    """The points of all traces, to be found by place."""

    def __init__(self, zyx, side=64):
        box = (zyx // side).astype(np.int32)
        self.zyx, self.side, self.low, self.dim = zyx, side, box.min(0), np.ptp(box, axis=0) + 1
        key = np.ravel_multi_index((box - self.low).T, self.dim)
        self.order = np.argsort(key, kind="stable").astype(np.int32)
        self.start = np.r_[0, np.cumsum(np.bincount(key, minlength=int(np.prod(self.dim))))]

    def inside(self, a, b):
        """the points between two corners, in their order"""
        p, q = np.maximum(a // self.side - self.low, 0), np.minimum((b - 1) // self.side - self.low + 1, self.dim)
        if (p >= q).any():
            return np.zeros(0, np.int64)
        rows = [np.ravel_multi_index((z, y, p[2]), self.dim) for z in range(p[0], q[0]) for y in range(p[1], q[1])]
        i = np.sort(np.concatenate([self.order[self.start[r]:self.start[r + q[2] - p[2]]] for r in rows])).astype(np.int64)
        x = self.zyx[i]
        return i[((x >= a) & (x < b)).all(1)]


def votes(points, atom, distance, corner, phase, band, rng):
    """Pieces of traces with a clear number in this cube -> i, j, windings that j lies further out"""
    i = points.inside(corner + EDGE, corner + CUBE - EDGE)
    if len(i) < 200:
        return None
    here = tuple((points.zyx[i] - corner).T)
    f, b, r = phase[here].astype("f4"), band[here], distance(points.zyx[i])
    outer = r > INNER
    clear = outer & (b > 0.5)
    if outer.mean() < 0.5 or clear.sum() < 200:
        return None
    slope = np.corrcoef(f[clear], r[clear])[0, 1]
    begin = np.flatnonzero(np.r_[True, (np.diff(i) != 1) | (np.diff(atom[i]) != 0)])
    size = np.diff(np.r_[begin, len(i)])
    piece, centre = np.repeat(np.arange(len(begin)), size), begin + size // 2
    middle = f[np.lexsort((f, piece))][centre]                   # the median phase of every piece, and how much the piece strays from it
    off = np.abs(f - middle[piece])
    stray = off[np.lexsort((off, piece))][centre]
    mean = lambda v: np.bincount(piece, v, len(begin)) / size
    good = (size >= 8) & (np.abs(middle - np.rint(middle)) < 0.22) & (stray < 0.1) & (mean(b) > 0.5) & (mean(outer) == 1)
    if not abs(slope) >= 0.5 or good.sum() < 10:
        return None
    at, number = i[centre][good], (np.sign(slope) * np.rint(middle[good])).astype(int)
    place = points.zyx[at].astype(float)
    gap, j = cKDTree(place).query(place, k=min(40, len(at)), distance_upper_bound=REACH)
    i, j = np.repeat(np.arange(len(at)), j.shape[1]), j.ravel()
    ok = np.isfinite(gap.ravel()) & (i != j)
    i, j = i[ok], j[ok]
    ok = np.abs(number[j] - number[i]) <= FAR
    i, j = i[ok], j[ok]
    o = np.lexsort((rng.random(len(i)), i))                      # at most MOST for every piece, drawn at random
    i, j = i[o], j[o]
    begin = np.flatnonzero(np.r_[True, np.diff(i) > 0])
    ok = np.arange(len(i)) - np.repeat(begin, np.diff(np.r_[begin, len(i)])) < MOST
    i, j = i[ok], j[ok]
    return at[i].astype(np.int32), at[j].astype(np.int32), (number[j] - number[i]).astype(np.int8)


def main(scan, level, store, axis, out, cubes=0):
    scan, rng = Volume(scan, int(level)), np.random.default_rng(0)
    low, high = json.load(open(os.path.join(store, "metadata.json")))["z"]
    cubes = int(cubes) or 11 * (high - low) // 10
    zyx, first, _, _ = load(store, low, high)
    points, atom = Points(zyx), owner(first, len(zyx))
    line = sorted(json.load(open(axis))["control_points"], key=lambda c: c["z"])
    lz, ly, lx = (np.array([c[k] for c in line], float) for k in "zyx")
    distance = lambda p: np.hypot(p[:, 1] - np.interp(p[:, 0], lz, ly), p[:, 2] - np.interp(p[:, 0], lz, lx))
    box, filled = np.unique(zyx[::50] // BOX, axis=0, return_counts=True)
    box = rng.permutation(box[filled >= 12])[:cubes]
    centres = [zyx[i[rng.integers(len(i))]] for i in (points.inside(b * BOX, (b + 1) * BOX) for b in box) if len(i)]
    corners = np.clip(np.array(centres), [low + CUBE // 2, CUBE // 2, CUBE // 2], [high - CUBE // 2, *(scan.shape[1:] - CUBE // 2)]).astype(int) - CUBE // 2
    log(f"{len(zyx) / 1e6:.0f} M points of traces, {len(corners)} cubes")
    model, hands, found = WindingModel(), ThreadPoolExecutor(48), []

    def ct(corner):
        p, q = corner // scan.chunk, (corner + CUBE - 1) // scan.chunk + 1
        whole, chunks = np.zeros((q - p) * scan.chunk, "u1"), [np.array(k) for k in np.ndindex(*(q - p))]
        for k, data in zip(chunks, hands.map(lambda k: scan.read(p + k), chunks)):
            if data is not None:
                whole[tuple(slice(a * scan.chunk, (a + 1) * scan.chunk) for a in k)] = data
        return whole[tuple(slice(a, a + CUBE) for a in corner - p * scan.chunk)]

    with ThreadPoolExecutor(4) as ahead:
        waiting = []
        for n, corner in enumerate(corners):
            waiting += [ahead.submit(ct, c) for c in corners[n + len(waiting):n + 8]]
            cube = waiting.pop(0).result()
            if (cube > 0).mean() > 0.3:
                found.append(votes(points, atom, distance, corner, *model(cube), rng))
            if n % 100 == 99:
                log(f"{n + 1} cubes, {sum(len(f[0]) for f in found if f):,} votes")
    found = [f for f in found if f]
    if not found:
        raise SystemExit("no votes: is the middle line right?")
    i, j, d = (np.concatenate(p) for p in zip(*found))
    np.savez(f"{out}.part.npz", i=i, j=j, d=d)
    os.replace(f"{out}.part.npz", out)
    log(f"{len(i):,} votes from {len(found)} cubes -> {out}")


if __name__ == "__main__":
    main(*sys.argv[1:])
