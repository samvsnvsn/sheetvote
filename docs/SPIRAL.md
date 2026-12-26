# Does a spiral fit get better?

The team unrolls whole scrolls with a spiral fit. Its main input are surface patches, and the [tutorial](https://scrollprize.org/tutorial_spiral) asks for patches that people have checked. Only PHerc. Paris 4 has a large set of those. So the question is: can patches that nobody has looked at take their place?

## The test

[OneSheet](https://github.com/praysimanjuntak/onesheet/blob/main/docs/unwrapping.md#evidence-from-fits) published a good test for this, and we use it unchanged, so the numbers can be put side by side:

- PHerc. Paris 4, three windows of 1,000 slices: z 9900 to 10900, 13400 to 14400, 8000 to 9000.
- villa's fitter at commit `5a4388f`, 30,000 steps. Every fit gets the umbilicus, the outer shell, the sheet normals and the winding inference. No surface tracks, no fibres, no points set by people.
- The score is taken on marks that people made and no fit has seen: arcs drawn along a sheet within a slice, fibres that run up the scroll, and marks that count windings. A point is right if it lies within 0.45 windings and 6 voxels of where the fit puts it. The main number is the mean of the three kinds.

## Results so far

Written on 26 December 2026, 09:01 UTC. The fits go on, and the tables grow with them. The first window of Paris 4 has every kind of input by now, the second our cut patches; the third is running.

**In both windows our patches make a better fit than the patches that people checked.** Of the hidden points lie on the right winding:

- z 9900 to 10900: 68 % with ours, 57 % with checked patches, 31 % without patches.
- z 13400 to 14400: 81 % with ours, 74 % with checked patches.

Together that is a gain of 9.6 points over the checked patches (95 % interval +6.4 to +12.9). By the rule of the plan below this becomes a general claim only when all three windows are in. The best that OneSheet has published for the same two windows is 66 and 80 %; with one seed of ours in each window that is no difference to lean on.

![The fit without patches, with checked patches and with ours, in one slice](spiral_fit.png)

*Slice 10343. Blue: the windings of the fit. Dots: points on arcs that people drew along the sheets and no fit has seen, green on the right winding, orange on a wrong one. OneSheet's program picks the place by rule: where these arcs lie densest in the slice.*

![The same winding laid flat in the three fits](spiral_surface.jpg)

*The surface itself at that place: the winding through the middle of the longest of these arcs, laid flat, 29 x 9 mm of plain CT (also by the rule of OneSheet's program). Black are the gaps between the sheets; where many thin lines run side by side the surface cuts through a stack of sheets. 59, 56 and 66 % of the three pieces lie on papyrus. That is a hard place. Over the whole window the surfaces of V and SOCL lie on papyrus equally often (65.0 and 65.5 %); there the difference is that ours is smoother (2.8 against 3.8 voxels away from a smoothed copy of itself, both numbers by OneSheet's `surface_quality.py`).*

What it took, step by step:

- Our patches as they are published, every place once (S): 53 %.
- All confirmed pieces, several deep (SO): 59 %.
- The windings counted, patches that do not agree with the count left out (SOL): 64 %. In the window at z 8000 this costs more than it brings, because it leaves holes.
- The patches cut where the count changes instead of left out (SOCL): 68 %. `sheetvote spiral` does this too, and it lets the pieces keep their rims (SOCR), which changes nothing measurable here.
- All cut pieces stay in the fit, and only those that agree with the count are told their winding (SOCRK): 69 %. That is the best of the four variants with counted windings, so by the plan it goes on to the other windows and scrolls.

<!-- results -->
### PHerc. Paris 4

Share of the hidden points that lie on the right winding, in %: the mean of the three kinds, below it arcs / fibres / marks. Where a fit was run with more than one seed the cell holds the mean and says how many.

| input | patches in the three windows | z 9900 | z 13400 | z 8000 | mean |
|---|---|---|---|---|---|
| **A**: no patches | none | 30.9<br><sub>33 / 16 / 44</sub> | not run | not run |  |
| **V**: patches checked by people | 9,424 / 14,775 / 12,246 | 56.6<br><sub>74 / 29 / 66</sub> (2 seeds) | 73.5<br><sub>88 / 44 / 88</sub> | 74.6<br><sub>99 / 49 / 75</sub> | 68.3 |
| **S**: ours without repeats | 1,780 / 2,044 / 1,791 | 53.4<br><sub>72 / 29 / 59</sub> (2 seeds) | 72.4<br><sub>93 / 43 / 82</sub> | 67.8<br><sub>93 / 43 / 68</sub> | 64.6 |
| **SL**: ... with counted windings | 702 / 1,013 / 767 | 58.4<br><sub>67 / 33 / 75</sub> | not run | not run |  |
| **SO**: ours, several deep | 8,494 / 9,674 / 8,816 | 59.4<br><sub>76 / 37 / 66</sub> | 70.5<br><sub>89 / 45 / 78</sub> | 72.7<br><sub>94 / 50 / 74</sub> | 67.5 |
| **SOL**: ... with counted windings | 3,221 / 4,370 / 3,503 | 63.7<br><sub>75 / 37 / 80</sub> | 75.6<br><sub>93 / 49 / 85</sub> | 69.1<br><sub>79 / 46 / 82</sub> | 69.5 |
| **SOCL**: ... cut where the count changes | 6,236 / 7,504 / 6,065 | 68.1<br><sub>84 / 40 / 81</sub> | 81.3<br><sub>98 / 50 / 95</sub> | not run |  |
| **SOCR**: ... and with their rims | 6,236 / 7,504 / 6,065 | 67.6<br><sub>84 / 39 / 80</sub> | not run | not run |  |
| **SOCRK**: SOCR, but all pieces stay, windings told where the count agrees | 11,037 / 11,863 / 11,257 | 68.9<br><sub>84 / 39 / 83</sub> | not run | not run |  |
| **SK**: S, windings told where the count agrees | 1,780 / 2,044 / 1,791 | 62.7<br><sub>75 / 36 / 78</sub> | not run | not run |  |
| **SOK**: SO, windings told where the count agrees | 8,494 / 9,674 / 8,816 | 67.2<br><sub>82 / 39 / 80</sub> | not run | not run |  |
| *published by OneSheet: no patches* | | 28.5 | 29.2 | 41.7 | 33.1 |
| *published by OneSheet: patches checked by people* | | 55.5<br><sub>73 / 29 / 64</sub> | 73.8<br><sub>89 / 44 / 88</sub> | 74.8<br><sub>99 / 49 / 76</sub> | 68.0 |
| *published by OneSheet: OneSheet's grown patches* | | 56.8<br><sub>72 / 25 / 74</sub> | 70.5<br><sub>94 / 44 / 73</sub> | 70.2<br><sub>96 / 41 / 73</sub> | 65.8 |
| *published by OneSheet: ... checked and with counted windings* | | 65.6<br><sub>81 / 36 / 80</sub> | 80.4<br><sub>94 / 53 / 94</sub> | 78.0<br><sub>99 / 47 / 88</sub> | 74.7 |

Differences over the windows that both have, with the 95 % interval when whole marks are drawn again (computed with OneSheet's own `fit_pooled.py`):

| | points | 95 % interval | windows |
|---|---|---|---|
| SOCRK against V | +12.3 | +7.5 to +17.1 | 1 |
| SOCL against V | +9.6 | +6.4 to +12.9 | 2 |
| SOCR against V | +11.0 | +6.5 to +15.7 | 1 |
| SOL against V | +1.2 | -2.9 to +4.4 | 3 |
| SO against V | -0.7 | -3.5 to +2.4 | 3 |
| V against A | +25.7 | +19.9 to +31.5 | 1 |
| S against A | +22.5 | +17.7 to +27.3 | 1 |
| SO against S | +3.0 | +0.6 to +6.0 | 3 |
| SOL against SO | +2.0 | -2.9 to +5.3 | 3 |
| SOCL against SOL | +5.0 | +3.0 to +7.4 | 2 |
| SOCR against SOCL | -0.5 | -2.2 to +1.1 | 1 |
| SOCRK against SOCR | +1.3 | -0.1 to +2.6 | 1 |
| SOCRK against SOCL | +0.8 | -1.0 to +2.6 | 1 |
| SK against SL | +4.2 | +1.1 to +7.5 | 1 |
| SOK against SOL | +3.5 | +1.4 to +5.7 | 1 |
| SOCRK against SOK | +1.7 | +0.2 to +3.3 | 1 |
| SOCL against SO | +9.7 | +6.2 to +13.0 | 2 |
| SOCL against S | +11.8 | +8.8 to +14.8 | 2 |

### The finished surfaces, by a second judge

[spiralfiteval](https://github.com/jo-tud/spiralfiteval) by Johannes Pfeffer knows nothing of the fit. It takes the surface of every winding as the fitter writes it out and holds it against the winding marks and the hidden fibres. Cells: how often the surface slips to a neighbouring sheet from one winding to the next / how many pairs of marks are exactly the right number of windings apart / jumps to another sheet per 1,000 voxels along the fibres.

| input | z 9900 | z 13400 | z 8000 |
|---|---|---|---|
| **V**: patches checked by people | 15.4 % / 77 % / 12.3 |  |  |
| **SOCL**: ... cut where the count changes | 4.2 % / 89 % / 10.8 |  |  |
| **SOCRK**: SOCR, but all pieces stay, windings told where the count agrees | 3.0 % / 89 % / 10.6 |  |  |
| *published by OneSheet: patches checked by people* | 12.9 % / 78 % / 12.4 | 2.2 % / 96 % / 9.3 | 5.5 % / 76 % / 9.8 |
| *published by OneSheet: OneSheet's grown patches, checked and with counted windings* | 8.2 % / 84 % / 10.9 | 0.0 % / 100 % / 9.2 | 2.9 % / 95 % / 8.8 |

### PHerc. 800, z 11000 to 12500

Share of the area of the ATLAS-15k patches, which no fit has read, that lies on one winding of the fit.

| input | patches | on one winding |
|---|---|---|
| **A**: no patches, only sheet normals and sheet density | none | 32.0 % |
| **OL**: ... with counted windings | 3,419 | 68.4 % |
<!-- /results -->

Notes:

- OneSheet was the first to show that patches nobody has checked can beat checked ones: by 6.7 points over the three windows (4.4 to 8.9), with patches grown from the team's surface tracks and the same count of the windings. New here are patches that need nothing but the surface prediction, and the cut.
- In the three windows of Paris 4 the windings are counted on the team's surface tracks. `sheetvote spiral` counts on tracks of its own, and by the marks of people that count is as good (table at the end of this page).
- The numbers in italics are OneSheet's own, from its documentation. Our run of the checked patches and of the fit without patches comes out within 2.4 points of them.
- A different seed moves the main score of a window by about one point.
- PHerc. 332 is no such success. The team already has a good fit there, made from tens of thousands of small patches. With our 2,941 added, 55.4 % of the hidden fibre points lie within a quarter winding, without them 55.2 %.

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

Added on 26 December 2026, 08:43 UTC. Known by then: in the first window everything above except SOK and F, in the other two S, SO, SOL and V, **A** on PHerc. 800. Not known: anything named here:

- In the first window SOCRK is ahead (68.9 %; SOCL 68.1, SOCR 67.6). Unless SOK beats it, it is the one that goes on to the other windows and scrolls.
- **CMD**: the input that `sheetvote spiral PHercParis4 --z 9900 10900` writes, version 1.3.0 as published, nothing done by hand. Its windings are counted on tracks that it draws itself; in the arms above they are counted on the team's tracks.
- **GL**, **GCL**: does the cut help somebody else's patches too? 13,600 patches grown by OneSheet v0.20 in the first window, as many as in its own test. GL: linked by its `link_windings.py` as they are. GCL: cut where the count changes, then linked.
- **UL**: those patches and ours together, all cut, then linked.
- The second judge, spiralfiteval, scores the surfaces of every fit from now on. That was decided when it had judged V and SOCL in the first window.

Added on 26 December 2026, 09:54 UTC. Known by then, besides the scores above: SOK in the first window (67.2 %, so SOCRK goes on), SOCL at z 13400 (81.3 %), and on PHerc. 800 **OL**, OneSheet's patches (68.4 %). Not known: our patches on any prize scroll, and any fit of the two scrolls named here:

- **PHerc. 813 and PHerc. 826, z 6000 to 7500**, as far as the time allows: **A**, **OL** and **SOCRK** as on PHerc. 800, judged by the ATLAS-15k patches there.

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

It needs [uv](https://docs.astral.sh/uv), a scroll with a masked scan and sheet normals in the same voxels, and memory for the count: about 20 GB for 1,500 slices. A window of 400 slices of PHerc. 358 took 16 minutes on 12 cores, 1,500 slices of PHerc. 1447 took 77, of which 50 are the count. The files of the [data set](DATASET.md) go into a fit without any of this, since every patch is a tifxyz folder: unzip them into `verified_patches/`.

The winding numbers hold between neighbours, not from the middle of the scroll outwards. We held those of our cut patches on Paris 4 (z 9900 to 10900) against what people drew there: 99 % of the points on their arcs along a sheet and 93 % of their marks that count windings lie on a patch with the right number, as far as they lie on one at all (79 and 74 %). But two counts of the same slices of PHerc. 800, one on the team's tracks and one on ours, drift apart by up to seven windings from one side of the scroll to the other.
