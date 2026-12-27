# How the numbers were made

The two evidence tables (`sheetvote/evidence.npz`) were learned on PHerc. 139 once and then left alone; nothing of the vote was tuned on another scroll. Each table names its judge. To repeat them with public data:

| judge | program |
|---|---|
| fibres; hand-made sheets; the unrolled scroll | `sheetvote judge` (`--fibres`, `--sheets`) |
| the 37 sheets of PHerc. 139, next to OneSheet | [`bench/onesheet_judge.py`](../bench/onesheet_judge.py) and OneSheet's `wraps_check.py` |
| ATLAS-15k | [`bench/atlas15k.py`](../bench/atlas15k.py), then [`bench/atlas15k_judge.py`](../bench/atlas15k_judge.py) |

**Wrong pairs** is the measure everywhere: take two spots of one patch that the judge knows; how often are they on two different sheets? A patch that never leaves its sheet has 0 %. A patch that is half on one sheet and half on the next has 50 %. How far apart the two spots may lie is not the same for every judge and stands with the table: hand-made sheets and the unrolled scroll take all pairs of a patch, the fibres sort them by distance, ATLAS-15k takes those 0.4 to 6 mm apart.

## The judges

| judge | what it is | made by |
|---|---|---|
| fibres | papyrus fibres followed by hand through the scan; a fibre never changes the sheet | Vesuvius Challenge team ([PHerc. 332](https://dl.ash2txt.org/datasets/spiral_datasets/PHerc0332/20251211183505/), 303 fibres; [Paris 4](https://dl.ash2txt.org/datasets/spiral_datasets/PHercParis4/eval_fibers/), 645) |
| hand-made sheets | the published windings, traced and corrected by hand | Vesuvius Challenge team |
| unrolled scroll | PHerc. 139 unrolled into 108 turns | [AndreasHad04/pherc139-unrolled](https://github.com/AndreasHad04/pherc139-unrolled) |
| ATLAS-15k | 14,678 patches of the writing side in 28 scrolls, 2,306 cm², on the same scans as our data | [Qualzz20/ATLAS-15k](https://huggingface.co/datasets/Qualzz20/ATLAS-15k) |

Judges make mistakes too. A set of hand-made sheets can be tested on itself: cut every sheet into tiles of 1.2 cm and let the other sheets count the wrong pairs inside each tile.

| hand-made sheets of | wrong pairs, judged by one another |
|---|---|
| PHerc. 139, only the places where the unrolled scroll agrees | 5 % |
| PHerc. Paris 4, z 9216 to 10752 | 23 % |
| PHerc. 814 | 27 % |

On Paris 4 and 814 the windings mostly measure their own noise: they give our patches 28 % on both scrolls, while the fibres of Paris 4 give the same patches 1.4 %. So the hand-made sheets are used on PHerc. 139 only, and there only where the unrolled scroll agrees with them (about 55 % of the area; these are the easier places).

## Same starts, same prediction: PHerc. 139

295 random starts that both tracers could use, in one region of the 9.4 µm scan (z 3538 to 6042, y 3265 to 4921, x 1538 to 3590). GrowPatch is `vc_grow_seg_from_seed` of VC3D (54e1f07) with the published prediction and normal grids, `mode=seed`, `step_size=20`, `generations=66`. Both tracers may grow to the same size.

| | area kept | mean patch | wrong pairs, hand-made sheets | wrong pairs, unrolled scroll |
|---|---|---|---|---|
| GrowPatch | 223 cm² | 1.94 cm² | 22.9 % | 22.1 % |
| GrowPatch + `clean`, strictness 1 | 197 | 1.33 | 5.1 % | 7.2 % |
| **GrowPatch + `clean`, 2 (default)** | **189** | **1.25** | **3.5 %** | **5.2 %** |
| GrowPatch + `clean`, 3 | 177 | 1.09 | 2.2 % | 3.6 % |
| GrowPatch + `clean`, 4 | 155 | 0.86 | 1.4 % | 2.5 % |
| our tracer, uncut | 914 | 3.75 | 38.5 % | 40.3 % |
| **sheetvote, strictness 2 (default)** | **816** | **2.06** | **3.1 %** | **11.0 %** |
| sheetvote, 3 | 763 | 1.84 | 1.7 % | 9.3 % |
| sheetvote, 4 | 661 | 1.44 | 0.7 % | 7.5 % |
| sheetvote, 5 | 525 | 0.82 | 0.2 % | 4.7 % |

Mean patch = mean over the area, so it answers "how big is the patch I am standing on". The unrolled scroll judges nearly all of the area, the hard places too, and has mistakes of its own. So the two columns are rates of disagreement with two references, over different parts of the patches; neither is the true rate.

Time per start: GrowPatch 19.5 s (6 threads), our tracer 3 to 4 s of one core. The votes need about five tracings on every place, so 15 to 20 core seconds for each place in the end.

![The same places in the CT slice](sections.png)

*Four of the starts in the CT slice, picked because they show the effect clearly. GrowPatch crosses from sheet to sheet without leaving the papyrus, which is why such a mesh looks fine.*

## Same starts, another scroll: PHerc. 332

237 random starts, z 3072 to 6144, judged by the 303 fibres. "2 to 4 mm" = the two spots are that far apart along the sheet.

| | area kept | mean patch | 2 to 4 mm | 4 to 8 mm | 8 to 15 mm |
|---|---|---|---|---|---|
| GrowPatch | 615 cm² | 4.60 cm² | 16.2 % | 25.3 % | 31.9 % |
| **GrowPatch + `clean`, 2 (default)** | **335** | **0.69** | **3.1 %** | **3.7 %** | **4.0 %** |
| our tracer, uncut | 816 | 4.62 | 17.8 % | 25.6 % | 31.7 % |
| **sheetvote, 2 (default)** | **608** | **1.21** | **4.3 %** | **9.3 %** | **16.8 %** |
| sheetvote, 3 | 478 | 0.80 | 4.2 % | 8.1 % | 12.6 % |
| sheetvote, 4 | 282 | 0.34 | 3.5 % | 6.7 % | 7.9 % |

Uncut, both tracers are equally wrong here. After the vote ours keeps nearly twice the area; the GrowPatch pieces are smaller and, for spots far apart, better.

One number to be careful with: far apart there are few fibres. Leaving out 300 of the 1,428 voting tracings at random moves "8 to 15 mm" of our tracer from 16.8 % to 13.5 %.

## Is it only because the pieces are smaller?

No. Control: the same cuts, but turned by 180° on every patch. The pieces are as small as before, only cut in the wrong places. 238 patches of our tracer on PHerc. 139, strictness 2:

| | area kept | wrong pairs, hand-made sheets | wrong pairs, unrolled scroll |
|---|---|---|---|
| uncut | 100 % | 40.5 % | 40.8 % |
| cut by sheetvote | 86 % | 4.5 % | 11.5 % |
| the same cuts, turned | 75 % | 29.4 % | 31.2 % |

## Next to the patches that are used today

PHerc. 332, the whole scroll, judged by the 303 fibres. The two other sets are the ones in the team's [public fitting data](https://dl.ash2txt.org/datasets/spiral_datasets/PHerc0332/20251211183505/).

| | patches | area | mean patch | 2 to 4 mm | 4 to 8 mm | 8 to 15 mm |
|---|---|---|---|---|---|---|
| patches of the current best fit (by Will Stevens) | 50,789 | 2,050 cm² | 0.06 cm² | 3.4 % | too small | too small |
| graph patches of the team | 600 | 200 cm² | 0.48 cm² | 2.8 % | 5.3 % | 29 % (few) |
| **sheetvote atlas, strictness 2** | **2,941** | **920 cm²** | **1.32 cm²** | **3.1 %** | **5.9 %** | **10.9 %** |

At the same rate of mistakes a sheetvote patch is about 20 times as large as those of the current fit. Theirs add up to more than twice the area. (Eight tracings per place here, five in all other runs.)

## The 37 published sheets of PHerc. 139, next to OneSheet

[OneSheet](https://github.com/praysimanjuntak/onesheet) cuts traces with the sheet normals alone. Its author published a test: the 37 windings w023 to w059, 1,469 cm² of hand-corrected traces, judged by the unrolled scroll. This is his program (`wraps_check.py`), his rule and his published pieces; only the last lines are ours. His numbers came out the same to the last digit.

| | wrong pairs | area kept | mean piece |
|---|---|---|---|
| as published | 30.5 % | 100 % | 42 cm² |
| cut into tiles of 32 × 32 vertices | 16.6 % | 100 % | 0.3 cm² |
| OneSheet | 5.5 % | 60.5 % | 7.3 cm² |
| **`sheetvote clean`, strictness 2 (default)** | **6.7 %** | **81.7 %** | **16.5 cm²** |
| `sheetvote clean`, 3 | 4.8 % | 75.0 % | 13.4 cm² |
| `sheetvote clean`, 4 | 3.1 % | 65.0 % | 8.6 cm² |
| `sheetvote clean`, 5 | 1.7 % | 51.7 % | 3.8 cm² |

One thing speaks for us here: our evidence tables were learned on PHerc. 139, OneSheet was tuned on Paris 4 only.

To repeat it: `sheetvote clean PHerc0139 wraps/w* --out cleaned`, then [`bench/onesheet_judge.py`](../bench/onesheet_judge.py) puts the pieces into the layout that `wraps_check.py` reads.

![sheetvote and OneSheet on the same traces of two scrolls](onesheet.png)

*Both tests side by side: this one and the next.*

## 4,793 unverified traces of Paris 4, next to OneSheet

The other way round: the scroll OneSheet was tuned on, and on which our tables were not. The team publishes its [unverified traces](https://huggingface.co/buckets/scrollprize/datasets/tree/spiral/PHercParis4/unverified_patches) of Paris 4, and the author of OneSheet publishes his cut of all of them. These are the 4,793 traces that lie between z 10,200 and 13,650, where the 645 hand-traced fibres are densest. In brackets: 95 % interval, from drawing the traces anew 400 times.

| | area kept | mean piece | 2 to 4 mm | 4 to 8 mm | 8 to 15 mm |
|---|---|---|---|---|---|
| as published | 1,818 cm² | 0.49 cm² | 6.3 % (5.7 to 7.0) | 10.1 % (8.4 to 11.9) | 7.3 % (2.7 to 13.6) |
| tiles of 32 × 32 vertices | 100 % | 0.29 cm² | 6.5 % (5.7 to 7.2) | 9.9 % (8.1 to 11.9) | too small |
| OneSheet | 58.7 % | 0.34 cm² | 1.5 % (0.9 to 2.1) | 2.9 % (0.9 to 5.4) | 3.9 % (0.0 to 9.2) |
| `sheetvote clean`, 1 | 86.6 % | 0.39 cm² | 1.5 % (1.0 to 1.9) | 2.5 % (1.3 to 4.0) | 3.6 % (0.3 to 9.8) |
| **`sheetvote clean`, 2 (default)** | **81.0 %** | **0.36 cm²** | **1.4 % (1.0 to 1.9)** | **2.2 % (1.1 to 3.5)** | **1.7 % (0.0 to 5.4)** |
| `sheetvote clean`, 3 | 73.0 % | 0.32 cm² | 1.2 % (0.7 to 1.8) | 2.3 % (0.9 to 3.8) | 2.1 % (0.0 to 6.1) |
| `sheetvote clean`, 4 | 61.0 % | 0.28 cm² | 1.0 % (0.5 to 1.5) | 1.9 % (0.4 to 3.9) | 2.4 % (0.0 to 7.8) |

The rate of mistakes is the same; the difference is the area. 1,473 cm² pass instead of 1,068. These traces are short and most of them are clean already, so there is less to gain here than on the long sheets of PHerc. 139.

## More scrolls

Whole slabs of `sheetvote atlas`, strictness 2, 3 and 4.

| slab | judge | area without repeats | wrong pairs |
|---|---|---|---|
| PHerc. 139, z 3072 to 6144 | hand-made sheets | 1,309 / 1,182 / 989 cm² | 2.5 / 1.5 / 0.7 % |
| the same | unrolled scroll | | 9.0 / 8.6 / 7.9 % |
| PHerc. Paris 4, z 9216 to 10752 | fibres, 2 to 4 mm | 665 / 494 / 311 cm² | 1.4 / 1.0 / 0.5 % |
| the same | fibres, 4 to 8 mm | | 2.4 / 2.7 / 3.3 % |
| the same | fibres, 8 to 15 mm | | 5.7 / 8.5 / 15.6 % |

## Before and after the vote, on the prize scrolls

All tracings of a scroll, every pair of spots up to 6 mm apart, judged by ATLAS-15k. The first column is what one gets without the vote. For PHerc. 211, 1203 and 1447 the uncut tracings were not judged.

<!-- before:begin -->
| scroll | uncut | strictness 2 | 3 | 4 |
|---|---|---|---|---|
| PHerc. 125 | 43 % | **5.7 %** | 3.5 % | 2.1 % |
| PHerc. 191 | 38 % | **8.8 %** | 5.5 % | 3.3 % |
| PHerc. 257 | 54 % | **13.3 %** | 9.9 % | 7.0 % |
| PHerc. 358 | 41 % | **6.0 %** | 3.4 % | 1.9 % |
| PHerc. 800 | 35 % | **3.5 %** | 2.2 % | 1.5 % |
| PHerc. 813 | 41 % | **6.5 %** | 4.1 % | 2.2 % |
| PHerc. 826 | 41 % | **6.0 %** | 4.1 % | 2.5 % |
| PHerc. 1218 | 49 % | **7.7 %** | 4.6 % | 2.6 % |
| PHerc. 1545 | 51 % | **7.3 %** | 4.3 % | 2.1 % |
<!-- before:end -->

The tracings overlap about five times, so this is not the table of the finished patches: those are [chosen from the pieces](DATASET.md), the largest first, and come out a little better.

## Patches for prize scrolls, next to OneSheet and sheetstack

Since version 0.20 OneSheet makes patches for these scrolls too: it grows them from the team's surface tracks and drops those that do not agree with a count of the windings. Here are its 4,000 patches for a window of 1,500 slices, made with its own two commands and their defaults, for three of the scrolls also 20,000, and ours in the same slices. In PHerc. 813 and 826 the 20,000 were checked against our count of the windings, not against its own: its command looks for the middle of the scroll by itself and lands beside it there. In PHerc. 826 it stopped at 15,597, because our server ran out of memory. [sheetstack](https://github.com/brilliantnodes/sheetstack) 1.1.0 came out on 27 December 2026 with ready patches for the spiral fit; in PHerc. 800 they fill this window, elsewhere they are few. The judge is ATLAS-15k, for pairs of spots up to 6 mm apart; a patch counts if 30 of its vertices or more lie in the window (of sheetstack's 2,936 patches 2,905). *Covered* is the share of the ATLAS-15k patches that has one of these patches on it. *Mean patch* is taken over the area: how large is the patch that a random spot lies on.

<!-- grown:begin -->
| | patches | area, every place once | covered | mean patch | wrong pairs |
|---|---|---|---|---|---|
| PHerc. 125, z 8,000 to 9,500 | | | | | |
| OneSheet, grown | 4,000 | 315 cm² | 29 % | 0.39 cm² | 8.6 % |
| OneSheet, grown and checked | 3,419 | 270 cm² | 24 % | 0.39 cm² | 5.3 % |
| **sheetvote, strictness 2** | 2,075 | 293 cm² | 31 % | 0.42 cm² | 4.2 % |
| sheetvote, strictness 3 | 1,335 | 178 cm² | 21 % | 0.36 cm² | 2.2 % |
| PHerc. 800, z 11,000 to 12,500 | | | | | |
| OneSheet, grown | 4,000 | 375 cm² | 37 % | 0.32 cm² | 3.1 % |
| OneSheet, grown and checked | 3,419 | 329 cm² | 34 % | 0.32 cm² | 1.9 % |
| OneSheet, grown, 20,000 asked for | 19,989 | 644 cm² | 52 % | 0.30 cm² | 3.3 % |
| OneSheet, grown and checked, 20,000 asked for | 17,166 | 574 cm² | 49 % | 0.31 cm² | 2.1 % |
| **sheetvote, strictness 2** | 3,231 | 613 cm² | 52 % | 0.73 cm² | 3.0 % |
| sheetvote, strictness 3 | 2,556 | 434 cm² | 43 % | 0.60 cm² | 2.0 % |
| sheetstack 1.1, as published | 2,905 | 565 cm² | 66 % | 0.73 cm² | 0.9 % |
| PHerc. 813, z 6,000 to 7,500 | | | | | |
| OneSheet, grown | 4,000 | 237 cm² | 39 % | 0.35 cm² | 7.4 % |
| OneSheet, grown and checked | 3,294 | 202 cm² | 35 % | 0.34 cm² | 6.2 % |
| OneSheet, grown, 20,000 asked for | 18,418 | 374 cm² | 52 % | 0.33 cm² | 7.7 % |
| OneSheet, grown and checked, 20,000 asked for | 16,278 | 332 cm² | 47 % | 0.34 cm² | 6.0 % |
| **sheetvote, strictness 2** | 988 | 170 cm² | 31 % | 0.48 cm² | 3.9 % |
| sheetvote, strictness 3 | 708 | 118 cm² | 25 % | 0.40 cm² | 2.9 % |
| PHerc. 826, z 6,000 to 7,500 | | | | | |
| OneSheet, grown | 4,000 | 237 cm² | 47 % | 0.34 cm² | 10.9 % |
| OneSheet, grown and checked | 3,180 | 195 cm² | 40 % | 0.35 cm² | 9.7 % |
| OneSheet, grown, 20,000 asked for | 15,597 | 361 cm² | 57 % | 0.33 cm² | 9.8 % |
| OneSheet, grown and checked, 20,000 asked for | 12,994 | 313 cm² | 53 % | 0.34 cm² | 8.3 % |
| **sheetvote, strictness 2** | 1,440 | 252 cm² | 36 % | 0.49 cm² | 6.0 % |
| sheetvote, strictness 3 | 1,030 | 170 cm² | 27 % | 0.40 cm² | 4.3 % |
<!-- grown:end -->

**The best patches of this table are those of sheetstack in PHerc. 800**: 66 % covered at 0.9 % wrong pairs, ours cover 52 % at 3.0 or 31 % at 1.4 (strictness 4).

Next to OneSheet ours are larger and fewer. In PHerc. 800 the two tools are level: 49 % covered at 2.1 % wrong pairs with 20,000 of its patches, ours 52 % at 3.0 or 43 % at 2.0. In PHerc. 125 ours cover as much as 4,000 grown ones at half the rate of mistakes. In PHerc. 813 and 826 OneSheet's 20,000, grown and checked, cover half as much again as ours (47 and 53 % against 31 and 36 %), at 1.5 and 1.4 times the rate of wrong pairs.

The tools are made for different things, though. OneSheet's patches lie three to eight deep, because overlapping patches hold each other in a spiral fit. Ours are chosen for reading, so every place is there once; `sheetvote atlas --overlap` keeps them all. Which ones make the better fit is a question of its own, and it has its own page: [SPIRAL.md](SPIRAL.md).

## Can one read on the patches?

PHerc. 1447 has two windings (w058 and w060) with [public hand labels of the ink](https://huggingface.co/datasets/YoussefMoNader/ink-8um-pherc1447-surfaces), 1.76 million labelled pixels on hand-made meshes, z 11,103 to 14,487, below the reserved third. The patches of our data set (strictness 2) that lie on these windings, 11 of them, cover 64 % of the labelled pixels. The same ink model, [argus-v3](https://huggingface.co/ruiconte/argus-v3), which was not trained on this scroll, read both surfaces in the same way: 17 layers one voxel apart, tiles of 256 pixels with overlap, four views, the side that faces the axis of the scroll. Every labelled pixel takes the value of the nearest spot of the surface, at most 3 voxels away. Scores on the 1.13 million pixels that lie on both, 26 % of them ink; in brackets the 95 % interval from drawing the 149 squares of 2.2 mm anew 2,000 times.

| surface | average precision | AUC |
|---|---|---|
| **our patches, traced without anybody looking** | **0.700** | **0.834 (0.80 to 0.86)** |
| the hand-made meshes | 0.692 | 0.821 (0.79 to 0.85) |
| difference | +0.008 (-0.013 to +0.028) | +0.013 (-0.004 to +0.030) |

The interval of the difference holds zero: on these two windings no difference between the surfaces can be shown. The labels were drawn on the hand-made meshes, so if anything the comparison favours those.

![The three patches with the most labelled text](reading_all.png)

*The three patches with the most labelled text. White: no surface, or more than 6 voxels from the hand-made mesh. Right column: black = labelled as ink, grey = labelled as free of ink, light grey = no label.*
