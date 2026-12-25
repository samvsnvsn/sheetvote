# The patches

Confirmed patches of papyrus surface, made by `sheetvote atlas` from the published surface predictions (`surface-20260413222639-surface-m7`). No patch was drawn, chosen or corrected by hand.

## Files

| file | what |
|---|---|
| `SCROLL_s2.zip` | the default: every patch as a tifxyz folder. Take this one. |
| `SCROLL_s4.zip` | the strict version: fewer mistakes, less area, smaller patches |
| `SCROLL_npz.zip` | the same patches in one compact file per 3072 slices (`SCROLL_zNNNNN_sX.npz`), strictness 2, 3 and 4 |

`sheetvote export` turns the compact files into tifxyz, `--least 1` keeps only patches of 1 cm² and more. In Python:

```python
from sheetvote import tifxyz
patches, meta = tifxyz.unpack("PHerc1447_z03072_s2.npz")
net, votes, agreement = patches[0]     # net: rows, columns, (z, y, x), nan = no vertex
full = net * 2 ** meta["level"]        # voxels of the full scan
```

## One patch

- `x.tif`, `y.tif`, `z.tif`: voxels of the full-size scan named as `volume` in `meta.json`; -1 = no vertex. Vertices are 20 voxels of about 9 µm apart (0.19 mm).
- `votes.tif`: how many *other* tracings lie on this vertex.
- `meta.json`: `scale`, `bbox`, `area_cm2`, `votes_median` and `agreement`, the share of *yes* among all votes about this patch. Sort by it if you want the safest first.

VC3D opens the folders as segments, `vc_tifxyz2obj`, `vc_render_tifxyz` and villa's spiral fitting read them as they are.

The coordinates belong to the older reconstructions of each scan, the ones the surface predictions were made on. To use the patches on the volumes of 23 December 2026, move the folders with [HARMOS](https://github.com/AndreasHad04/vctomo-align); it covers ten of the 13 prize scrolls, the other three have no new volume.

Patches come largest first. A place of a sheet is given once; neighbours may overlap a little, a patch keeps up to 30 % of area that an earlier one already has.

## Which slices are reserved

The 2027 ink detection prize reserves the third of each of the 13 scrolls with the highest z for judging. Whoever trains for that prize must leave out the patches there. The z range of every patch is in its `bbox` and in the file name of the compact files.

## How good are they

Measured with hand-made truth on four scrolls (see [BENCHMARK.md](BENCHMARK.md)): 1 to 4 % wrong pairs for spots 2 to 4 mm apart at strictness 2, except PHerc. 814, which is much harder (14 %). For the 13 prize scrolls there is little or no hand-made truth, so there is no such number. The table in the README gives a hint instead: the share of the traced area that the other tracings confirm. It is high where a scroll is easy to follow and falls where sheets are pressed together.
