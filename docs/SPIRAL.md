# Does a spiral fit get better?

The team unrolls whole scrolls with a spiral fit. Its main input are surface patches, and the [tutorial](https://scrollprize.org/tutorial_spiral) asks for patches that people have checked. Only PHerc. Paris 4 has a large set of those. So the question is: can patches that nobody has looked at take their place?

## The test

[OneSheet](https://github.com/praysimanjuntak/onesheet/blob/main/docs/unwrapping.md#evidence-from-fits) published a good test for this, and we use it unchanged, so the numbers can be put side by side:

- PHerc. Paris 4, three windows of 1,000 slices: z 9900 to 10900, 13400 to 14400, 8000 to 9000.
- villa's fitter at commit `5a4388f`, 30,000 steps. Every fit gets the umbilicus, the outer shell, the sheet normals and the winding inference. No surface tracks, no fibres, no points set by people.
- The score is taken on marks that people made and no fit has seen: arcs drawn along a sheet within a slice, fibres that run up the scroll, and marks that count windings. A point is right if it lies within 0.45 windings and 6 voxels of where the fit puts it. The main number is the mean of the three kinds.

## The plan

Written on 26 December 2026, 00:28 UTC, before any fit with our patches.

- **S**: the patches of `sheetvote atlas PHercParis4` with its default settings, all of them.
- **SL**: the same patches with counted windings. OneSheet's `link_windings.py` holds every patch against [lattice-unroll](https://github.com/mrwatts88/lattice-unroll)'s count of the windings, leaves out those that do not agree with it, and tells the fitter how many windings lie between the others. Used with its defaults.
- **V**: the patches that people checked, run here again as a control. It should come out near the published 55.5, 73.8 and 74.8 %.
- Seed 1 in all three windows first, seeds 2 and 3 as far as the time allows.
- "Better than checked patches" is claimed only if the 95 % interval of the difference (all windows, whole marks drawn again) lies above zero; "as good as" only if its lower end is above -3 points. Everything is reported, whatever comes out.

Added on 26 December 2026, 01:30 UTC, still before the first score of a fit with our patches:

- **SO** and **SOL**: like S and SL, but with every confirmed piece of every tracing instead of a set without repeats, so the patches lie several deep. OneSheet found that small patches which lie on one another hold each other in a fit. Our data set has no such overlaps, because it was made for reading.

Added on 26 December 2026, 02:41 UTC. The first scores of S and V were known by then, none of a fit with counted windings or with overlapping patches:

- **SK** and **SOK**: all patches of S and SO stay in the fit, also those that do not agree with the count, and only the others are told their windings. `link_windings.py` leaves out more than half of our patches. But on this scroll only 1.4 % of the pairs of places 2 to 4 mm apart in our patches lie on two sheets ([benchmark](BENCHMARK.md)), so where a patch and the count disagree, it should mostly be the count that is wrong.
- The same question on a scroll of the prize, where nobody has drawn anything: **PHerc. 800, z 11000 to 12500**, fitted with nothing but sheet normals and sheet density, with the team's surface tracks, with patches grown from those tracks by OneSheet v0.20 (4,000 of them, with and without counted windings), and with ours. The judge is ATLAS-15k: 856 patches, 109 cm² in the window, which no fit reads. The score is the share of their area that lies on one winding of the fit.

Added on 26 December 2026, 03:56 UTC. Known by then: S and V in all three windows, SO in the first one. Not known: any fit with counted windings or with fibres, and any of PHerc. 800:

- **F**: no patches, but the 136 hand-traced fibres that the team offers as input for this scroll (`scrollprize/datasets/spiral/PHercParis4/fibers`; 52, 66 and 33 of them cross the three windows, none has the name of a hidden one). The team asks for a comparison with its fibre traces and its winding inference. The winding inference is in every fit; **A**, the fit with nothing else, is the base line.
- **VSO**: the checked patches and ours (SO) together, to see whether ours still add something where people have already been.

Added on 26 December 2026, 04:44 UTC. Known by then: S and V in all three windows, SO in two, SL and SOL in the first. Not known: anything about this arm, and any fit of PHerc. 800:

- **SOCL**: `link_windings.py` drops a patch as a whole when less than 95 % of it agrees on one winding, and that takes 55 to 62 % of the patches of SO away. Here a patch is cut where the count changes instead: every vertex takes the number of the nearest surface track (at most 4 voxels away), a vertex without one that of its nearest neighbour on the patch (at most 6 steps), the majority of 5 x 5 vertices decides, and pieces of 60 vertices or more stay. In the first window that keeps 96 % of the vertices. The pieces then go through `link_windings.py` as before.

Added on 26 December 2026, 04:56 UTC, with the same scores known:

- **SOCR**: the patches and links of SOCL, but the fitter keeps their rims. By default it cuts one vertex off every edge, which is wise for a trace that runs on until it fails, and takes a third of the area of small patches. The rims of ours were confirmed by the vote like everything else. villa has a setting for this in the `meta.json` of a patch: `"spiral_patch_erode_cells": 0`.

Added on 26 December 2026, 05:24 UTC, before any fit of this scroll. Known by then, besides the scores above: **A** on PHerc. 800 (32.0 %):

- **PHerc. 1447, z 5500 to 7000**: a scroll of the prize without anything ready made. The team's [spiral datasets](https://dl.ash2txt.org/datasets/spiral_datasets/) have surface tracks for nine of the 13 prize scrolls, and none for PHerc. 1203, 1218, 1447 and 1545. Without tracks there is no count of the windings. So here the tracks are drawn by us too, from the published surface prediction: the middle line of every sheet in every eighth slice, and in every sixteenth plane along x and y. The window is the 1,500 slices below the reserved third with the most ATLAS-15k area: 363 patches, 61 cm². Fits: **A**, and **SOCL** or **SOCR**, whichever does better in the first window of Paris 4.

Added on 26 December 2026, 06:30 UTC. Known by then: A, S, SL, SO, SOL, SK and V in the first window (SK, 62.7 %, does better than SL, 58.4 %), S, SO and V in the other two, **A** on PHerc. 800. Not known: SOCL, SOCR, SOK, and what follows here:

- **SOCRK**: to SOCR what SK is to SL. All cut pieces stay in the fit, with their rims, and those that agree with the count are told their windings.
- What does best in the first window of Paris 4 among SOCL, SOCR, SOCRK and SOK goes on to the other two windows, to PHerc. 800 and to PHerc. 1447. Because it was chosen by the first window, its comparison with the checked patches is also given for the other two alone.
- **PHerc. 1447, z 13000 to 14500**: here, below the reserved third, YoussefMoNader's [public labels](https://huggingface.co/datasets/YoussefMoNader/ink-8um-pherc1447-surfaces) say where ink lies on a sheet that was traced by hand (w058). The input is made by the command below and nothing else, the fitter writes out the surface of every winding, an ink model reads it, and the labels say whether the known text is on it. Beside it the same with **A**.

## Make such an input yourself

```bash
sheetvote spiral PHerc1447 --z 5500 7000 --out spiral/PHerc1447
```

writes a complete dataset for villa's `fit_spiral.py` and prints the two commands that pack the normals and start the fit. Everything comes from public files; nobody has to look at a patch, and until the fit itself no graphics card is needed. What happens:

1. **Patches**, several deep: `sheetvote atlas --overlap` for the window.
2. **Tracks** ([tracks.py](../sheetvote/tracks.py)): the middle line of every sheet of the surface prediction, in every eighth slice and in every sixteenth plane along x and y. The store has the format of the team's tracks, so other tools take it too; `sheetvote tracks` makes it alone. For a scroll without published tracks (PHerc. 1203, 1218, 1447 and 1545 among the prize scrolls) this is what makes a count possible. They serve as well as the team's: with each of the two, lattice-unroll counted the windings of Paris 4, z 9900 to 10900, and we held the numbers against what people drew there.

   | tracks | arcs along a sheet | fibres up the scroll | marks that count windings |
   |---|---|---|---|
   | the team's | 98.0 % right (90 % near a track) | 69.0 % (69 %) | 88.7 % (87 %) |
   | ours | 99.2 % (96 %) | 72.5 % (70 %) | 82.8 % (95 %) |

3. **The count**: [lattice-unroll](https://github.com/mrwatts88/lattice-unroll) by Matt Watts gives every track its winding, called by `link_windings.py` of [OneSheet](https://github.com/praysimanjuntak/onesheet).
4. **The cut** ([spiral.py](../sheetvote/spiral.py)): where the count changes on a patch, the patch is cut.
5. **The links**: `link_windings.py` once more, on the pieces. It leaves out those that do not agree with the count and tells the fitter how many windings lie between the others.
6. The team's sheet normals for the window, the middle line that [yupengtang](https://github.com/yupengtang/vesuvius-3d-ink) published for the 13 prize scrolls (your own with `--middle`), and settings that suit the window.

It needs [uv](https://docs.astral.sh/uv), a scroll with a masked scan and sheet normals in the same voxels, and memory for the count: about 20 GB for 1,500 slices. A window of 400 slices of PHerc. 358 took 16 minutes on 12 cores. The files of the [data set](DATASET.md) go into a fit without any of this, since every patch is a tifxyz folder: unzip them into `verified_patches/`.

The winding numbers hold between neighbours, not from the middle of the scroll outwards. We held those of our cut patches on Paris 4 (z 9900 to 10900) against what people drew there: 99 % of the points on their arcs along a sheet and 93 % of their marks that count windings lie on a patch with the right number, as far as they lie on one at all (79 and 74 %). But two counts of the same slices of PHerc. 800, one on the team's tracks and one on ours, drift apart by up to seven windings from one side of the scroll to the other.
