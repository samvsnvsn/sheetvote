# How the numbers were made

Everything here can be repeated with `sheetvote judge` and public data. Nothing was tuned on PHerc. 332, Paris 4 or 814; the two evidence tables (`sheetvote/evidence.npz`) were learned once on PHerc. 139 and then left alone.

**Wrong pairs** is the measure everywhere: take two spots of one patch that the judge knows; how often are they on two different sheets? A patch that never leaves its sheet has 0 %. A patch that is half on one sheet and half on the next has 50 %.

## The judges

| judge | what it is | made by |
|---|---|---|
| fibres | papyrus fibres followed by hand through the scan; a fibre never changes the sheet | Vesuvius Challenge team ([PHerc. 332](https://dl.ash2txt.org/datasets/spiral_datasets/PHerc0332/20251211183505/), 303 fibres; [Paris 4](https://dl.ash2txt.org/datasets/spiral_datasets/PHercParis4/eval_fibers/), 645) |
| hand-made sheets | the published windings, traced and corrected by hand | Vesuvius Challenge team |
| unrolled scroll | PHerc. 139 unrolled into 108 turns | [AndreasHad04/pherc139-unrolled](https://github.com/AndreasHad04/pherc139-unrolled) |

Judges make mistakes too. On Paris 4 the hand-made windings, judged by one another, have 13.7 % wrong pairs, exactly what they say about our patches (13.6 %), while the fibres give the same patches 1.4 %. There the windings measure their own noise, so on Paris 4 only the fibres are used. On PHerc. 139 the hand-made sheets and the unrolled scroll disagree in places; "hand-made sheets" below means the places where the two agree, about 55 % of the area. These are the easier places.

## Same starts, same prediction: PHerc. 139

295 random starts that both tracers could use, in one region of the 9.4 µm scan (z 3538 to 6042, y 3265 to 4921, x 1538 to 3590). GrowPatch is `vc_grow_seg_from_seed` of VC3D (54e1f07) with the published prediction and normal grids, `mode=seed`, `step_size=20`, `generations=66`. Both tracers may grow to the same size.

| | area kept | mean patch | wrong pairs, hand-made sheets | wrong pairs, unrolled scroll |
|---|---|---|---|---|
| GrowPatch | 223 cm² | 1.94 cm² | 13.3 % | 22.1 % |
| GrowPatch + `clean`, strictness 1 | 197 | 1.33 | 2.7 % | 7.2 % |
| **GrowPatch + `clean`, 2 (default)** | **189** | **1.25** | **1.9 %** | **5.2 %** |
| GrowPatch + `clean`, 3 | 177 | 1.09 | 1.1 % | 3.6 % |
| GrowPatch + `clean`, 4 | 155 | 0.86 | 0.8 % | 2.5 % |
| our tracer, uncut | 914 | 3.75 | 23.4 % | 40.3 % |
| **sheetvote, strictness 2 (default)** | **816** | **2.06** | **1.5 %** | **11.0 %** |
| sheetvote, 3 | 763 | 1.84 | 0.9 % | 9.3 % |
| sheetvote, 4 | 661 | 1.44 | 0.3 % | 7.5 % |
| sheetvote, 5 | 525 | 0.82 | 0.1 % | 4.7 % |

Mean patch = mean over the area, so it answers "how big is the patch I am standing on". The unrolled scroll judges nearly all of the area, the hard places too, and has mistakes of its own; the truth lies between the two columns.

Time per start: GrowPatch 19.5 s (6 threads), our tracer 3 to 4 s of one core. The votes need about five tracings on every place, so 15 to 20 core seconds for each place in the end.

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

Uncut, both tracers are equally wrong here. After the vote ours keeps nearly twice the area; the GrowPatch pieces are smaller and, far apart, better.

One number to be careful with: far apart there are few fibres. Leaving out 300 of the 1,428 voting tracings at random moves "8 to 15 mm" of our tracer from 16.8 % to 13.5 %.

## Is it only because the pieces are smaller?

No. Control: the same cuts, but turned by 180° on every patch. The pieces are as small as before, only cut in the wrong places. On 192 patches of our tracer on PHerc. 139 (unrolled scroll / hand-made sheets):

| | area kept | wrong pairs |
|---|---|---|
| uncut | 100 % | 40.1 % / 22.6 % |
| cut by the votes | 81 % | 8.8 % / 1.1 % |
| the same cuts, turned | 81 % | 26 to 33 % / 12 to 18 % |

## Next to the patches that are used today

PHerc. 332, the whole scroll, judged by the 303 fibres. The two other sets are the ones in the team's [public fitting data](https://dl.ash2txt.org/datasets/spiral_datasets/PHerc0332/20251211183505/).

| | patches | area | mean patch | 2 to 4 mm | 4 to 8 mm | 8 to 15 mm |
|---|---|---|---|---|---|---|
| patches of the current best fit (by Will Stevens) | 50,788 | 2,050 cm² | 0.06 cm² | 3.4 % | too small | too small |
| graph patches of the team | 600 | 200 cm² | 0.48 cm² | 2.8 % | 5.3 % | 29 % (few) |
| **sheetvote atlas, strictness 2** | **2,941** | **920 cm²** | **1.32 cm²** | **3.1 %** | **5.9 %** | **10.9 %** |

At the same rate of mistakes a sheetvote patch is about 20 times as large as those of the current fit. Theirs add up to more than twice the area. (Eight tracings per place here, five in all other runs.)

## More scrolls

Whole slabs of `sheetvote atlas`, strictness 2, 3 and 4.

| slab | judge | area without repeats | wrong pairs |
|---|---|---|---|
| PHerc. 139, z 3072 to 6144 | hand-made sheets | 1,309 / 1,182 / 989 cm² | 1.3 / 0.8 / 0.3 % |
| the same | unrolled scroll | | 9.0 / 8.6 / 7.9 % |
| PHerc. Paris 4, z 9216 to 10752 | fibres, 2 to 4 mm | 665 / 494 / 311 cm² | 1.4 / 1.0 / 0.5 % |
| the same | fibres, 4 to 8 mm | | 2.4 / 2.7 / 3.3 % |
| the same | fibres, 8 to 15 mm | | 5.7 / 8.5 / 15.6 % |
| PHerc. 814, z 0 to 3072 | hand-made sheets | 281 / 199 / 122 cm² | 14.4 / 10.3 / 6.4 % |

PHerc. 814 is the hard one. Its hand-made sheets are of the same kind as those of Paris 4, whose own noise is 14 %, so part of the 14.4 % may be theirs.
