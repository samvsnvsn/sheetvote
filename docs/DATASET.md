# The patches

Confirmed patches of papyrus surface, made by `sheetvote atlas` from the published surface predictions (`surface-20260413222639-surface-m7`). No patch was drawn, chosen or corrected by hand. Patches on the holder of the scroll and on the wall of the masked scan are left out.

## Files

| file | what |
|---|---|
| `SCROLL_s2.zip` | the default: every patch as a tifxyz folder, and `patches.csv`. Take this one. |
| `SCROLL_s4.zip` | the strict version: fewer mistakes, less area, smaller patches |

`patches.csv` lists every patch with its area (cm²), its lowest and highest slice, how many other tracings lie on it (median) and how far they agree. Use it to take only what you need, for example patches of 1 cm² and more.

<!-- data:begin -->
| scroll | scan | voxel | `_s2`: patches | area | confirmed | wrong pairs (area judged) | `_s4`: patches | area | confirmed | wrong pairs (area judged) |
|---|---|---|---|---|---|---|---|---|---|---|
| PHerc. 125 | `20250821151825` | 9.362 µm | 18,401 | 3,815 cm² | 61 % | 5.2 % (83 cm²) | 7,957 | 1,266 cm² | 26 % | 1.8 % (36 cm²) |
| PHerc. 191 | `20250821151635` | 9.362 µm | 12,371 | 2,373 cm² | 59 % | 6.3 % (4.2 cm²) | 5,219 | 786 cm² | 25 % | 0.8 % (1.6 cm²) |
| PHerc. 211 | `20250821151803` | 9.362 µm | 10,958 | 2,413 cm² | 62 % | 4.0 % (10 cm²) | 5,259 | 937 cm² | 29 % | 1.2 % (6.1 cm²) |
| PHerc. 257 | `20250821151750` | 9.362 µm | 7,589 | 1,174 cm² | 53 % | 9.6 % (1.0 cm²) | 1,811 | 232 cm² | 17 % | 12.1 % (0.3 cm²) |
| PHerc. 358 | `20250821151737` | 9.362 µm | 12,011 | 2,338 cm² | 58 % | 5.2 % (7.1 cm²) | 4,846 | 766 cm² | 23 % | 1.4 % (4.5 cm²) |
| PHerc. 813 | `20250821151723` | 9.362 µm | 9,507 | 1,798 cm² | 58 % | 5.5 % (35 cm²) | 3,674 | 555 cm² | 23 % | 2.0 % (18 cm²) |
| PHerc. 1203 | `20250820131727` | 9.362 µm | 12,633 | 2,539 cm² | 63 % | 6.1 % (69 cm²) | 5,299 | 830 cm² | 26 % | 2.5 % (36 cm²) |
| PHerc. 1447 | `20250521151220` | 8.64 µm | 19,712 | 5,547 cm² | 75 % | 2.9 % (160 cm²) | 15,507 | 3,162 cm² | 46 % | 1.2 % (114 cm²) |
<!-- data:end -->

*Confirmed* is the share of everything traced in the scroll that passed the vote. It is high where a scroll is easy to follow and falls where sheets are pressed together. *Wrong pairs* is explained [below](#how-good-are-they).

## One patch

- `x.tif`, `y.tif`, `z.tif`: voxels of the full-size scan named as `volume` in `meta.json`; -1 = no vertex. Vertices are 20 voxels of about 9 µm apart (0.19 mm).
- `votes.tif`: how many *other* tracings lie on this vertex.
- `meta.json`: `scale`, `bbox`, `area_cm2`, `votes_median` and `agreement`, the share of *yes* among all votes about this patch. Sort by it if you want the safest first.

VC3D opens the folders as segments, `vc_tifxyz2obj`, `vc_render_tifxyz` and villa's spiral fitting read them as they are.

The coordinates belong to the older reconstructions of each scan, the ones the surface predictions were made on. To use the patches on the volumes of 23 December 2026, move the folders with [HARMOS](https://github.com/AndreasHad04/vctomo-align); it covers ten of the 13 prize scrolls, the other three have no new volume.

Patches come largest first. A place of a sheet is given once; neighbours may overlap a little, a patch keeps up to 30 % of area that an earlier one already has.

## Which slices are reserved

The 2027 ink detection prize reserves the third of each of the 13 scrolls with the highest z for judging. Whoever trains for that prize must leave out the patches there. The z range of every patch is in `patches.csv`.

## How good are they

*Wrong pairs*: take two spots of one patch, up to 6 mm apart; how often do they lie on two different sheets? The judge is [ATLAS-15k](https://huggingface.co/datasets/Qualzz20/ATLAS-15k): patches of the writing side that somebody else traced on the same scans, with other tools. Where the two disagree, either can be wrong, so this counts their mistakes too. A patch that never leaves its sheet has 0 %.

Scrolls with truth made by hand (fibres, unrolled sheets) are in [BENCHMARK.md](BENCHMARK.md).

To repeat it: [`bench/atlas15k.py`](../bench/atlas15k.py) turns ATLAS-15k into tifxyz folders, `sheetvote judge --sheets` does the rest.
