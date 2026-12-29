# The patches

Confirmed patches of papyrus surface, made by `sheetvote atlas` from the published surface predictions (`surface-20260413222639-surface-m7`). No patch was drawn, chosen or corrected by hand. Patches on the holder of the scroll and on the wall of the masked scan are left out.

## Files

| file | what |
|---|---|
| `SCROLL_s2.zip` | the default: every patch as a tifxyz folder, and `patches.csv`. Take this one. |
| `SCROLL_s4.zip` | the strict version: fewer mistakes, less area, smaller patches |
| `SCROLL_spiral.zip` | the whole scroll as an input for the spiral fit ([below](#whole-scrolls-ready-for-the-spiral-fit)) |

`patches.csv` lists every patch with its area (cm²), its lowest and highest slice, how many other tracings lie on it (median), how far they agree, and how sure its [side](#which-way-a-patch-faces) is. Use it to take only what you need, for example patches of 1 cm² and more.

<!-- data:begin -->
| scroll | scan | voxel | `_s2`: patches | area | confirmed | wrong pairs (area judged) | `_s4`: patches | area | confirmed | wrong pairs (area judged) |
|---|---|---|---|---|---|---|---|---|---|---|
| PHerc. 125 | `20250821151825` | 9.362 µm | 18,401 | 3,815 cm² | 61 % | 5.1 % (83 cm²) | 7,957 | 1,266 cm² | 26 % | 1.9 % (36 cm²) |
| PHerc. 191 | `20250821151635` | 9.362 µm | 12,371 | 2,373 cm² | 59 % | 7.4 % (4.2 cm²) | 5,219 | 786 cm² | 25 % | 1.9 % (1.6 cm²) |
| PHerc. 211 | `20250821151803` | 9.362 µm | 10,958 | 2,413 cm² | 62 % | 4.5 % (10 cm²) | 5,259 | 937 cm² | 29 % | 1.3 % (6.1 cm²) |
| PHerc. 257 | `20250821151750` | 9.362 µm | 7,589 | 1,174 cm² | 53 % | 10.5 % (1.0 cm²) | 1,811 | 232 cm² | 17 % | not judged |
| PHerc. 268 | `20251110183117` | 8.64 µm | 5,093 | 781 cm² | 62 % | not judged | 1,627 | 183 cm² | 25 % | not judged |
| PHerc. 358 | `20250821151737` | 9.362 µm | 12,011 | 2,338 cm² | 58 % | 5.2 % (7.1 cm²) | 4,846 | 766 cm² | 23 % | 1.4 % (4.5 cm²) |
| PHerc. 800 | `20250521135224` | 8.64 µm | 26,790 | 5,580 cm² | 67 % | 3.2 % (191 cm²) | 15,800 | 2,389 cm² | 32 % | 1.4 % (117 cm²) |
| PHerc. 813 | `20250821151723` | 9.362 µm | 9,507 | 1,798 cm² | 58 % | 5.3 % (35 cm²) | 3,674 | 555 cm² | 23 % | 1.9 % (17 cm²) |
| PHerc. 826 | `20250821151701` | 9.362 µm | 11,386 | 2,694 cm² | 67 % | 5.1 % (58 cm²) | 6,560 | 1,185 cm² | 33 % | 2.1 % (32 cm²) |
| PHerc. 1203 | `20250820131727` | 9.362 µm | 12,633 | 2,539 cm² | 63 % | 6.1 % (69 cm²) | 5,299 | 830 cm² | 26 % | 2.6 % (35 cm²) |
| PHerc. 1218 | `20250521120456` | 8.64 µm | 12,370 | 1,724 cm² | 54 % | 6.9 % (44 cm²) | 3,671 | 409 cm² | 18 % | 2.1 % (16 cm²) |
| PHerc. 1447 | `20250521151220` | 8.64 µm | 19,712 | 5,547 cm² | 75 % | 2.9 % (160 cm²) | 15,507 | 3,162 cm² | 46 % | 1.1 % (114 cm²) |
| PHerc. 1545 | `20250821151648` | 9.362 µm | 12,221 | 1,980 cm² | 50 % | 5.5 % (42 cm²) | 3,459 | 464 cm² | 16 % | 1.9 % (14 cm²) |
<!-- data:end -->

*Confirmed* is the share of everything traced in the scroll that passed the vote. It is high where a scroll is easy to follow and falls where sheets are pressed together. *Wrong pairs* is explained [below](#how-good-are-they).

## Whole scrolls, ready for the spiral fit

`SCROLL_spiral.zip` in the release [`spiral-v1`](https://github.com/samvsnvsn/sheetvote/releases/tag/spiral-v1) is what `sheetvote spiral --patches --windings` makes for a window, but for a scroll from end to end:

- the patches of `SCROLL_s2.zip`, cut where the number of their winding changes,
- the number of the winding of every piece, read off the finished windings of [sheetwalk](https://github.com/musicowololo-source/sheetwalk),
- rays that tell the fit how many windings lie between the pieces,
- the middle line, and manifests and settings for villa of today and of before November 2026.

<!-- spiral:begin -->
| scroll | slices | pieces | area | told to the fit | of the area | turns | rays | right numbers (area judged) |
|---|---|---|---|---|---|---|---|---|
| PHerc. 125 | 1,557 to 20,798 | 24,673 | 3,683 cm² | 17,915 | 89 % | 90 | 130,000 | 97.5 % (71 cm²) |
| PHerc. 191 | 1,702 to 18,975 | 16,146 | 2,187 cm² | 11,013 | 85 % | 98 | 120,000 | 97.0 % (3 cm²) |
| PHerc. 211 | 1,445 to 19,369 | 14,474 | 2,327 cm² | 10,127 | 88 % | 80 | 120,000 | 98.0 % (9 cm²) |
| PHerc. 257 | 1,933 to 18,677 | 10,542 | 1,060 cm² | 7,023 | 82 % | 87 | 119,359 | 94.0 % (1 cm²) |
| PHerc. 268 | 890 to 13,668 | 6,756 | 627 cm² | 4,537 | 85 % | 148 | 34,281 | not judged |
| PHerc. 358 | 1,146 to 14,070 | 16,909 | 2,216 cm² | 9,572 | 77 % | 126 | 100,000 | 97.2 % (7 cm²) |
| PHerc. 800 | 1,269 to 23,477 | 34,822 | 5,413 cm² | 26,299 | 92 % | 133 | 160,000 | 99.1 % (168 cm²) |
| PHerc. 813 | 1,669 to 16,924 | 13,017 | 1,676 cm² | 8,392 | 82 % | 98 | 110,000 | 98.0 % (27 cm²) |
| PHerc. 826 | 1,217 to 16,753 | 16,199 | 2,566 cm² | 11,936 | 90 % | 65 | 120,000 | 96.4 % (51 cm²) |
| PHerc. 1203 | 1,533 to 18,932 | 17,100 | 2,437 cm² | 11,863 | 86 % | 90 | 120,000 | 98.0 % (58 cm²) |
| PHerc. 1218 | 1,073 to 22,290 | 16,377 | 1,607 cm² | 11,535 | 85 % | 67 | 150,000 | 97.0 % (36 cm²) |
| PHerc. 1447 | 1,424 to 23,350 | 24,651 | 5,164 cm² | 18,894 | 94 % | 104 | 150,000 | 98.6 % (142 cm²) |
| PHerc. 1545 | 1,447 to 20,949 | 15,962 | 1,858 cm² | 11,556 | 86 % | 82 | 130,000 | 97.3 % (34 cm²) |
| **all 13** | | **227,628** | **32,821 cm²** | **160,662** | **88 %** | | **1,563,640** | **98.2 % (606 cm²)** |
<!-- spiral:end -->

![The middle slice of all 13 prize scrolls with the counted windings](prize_scrolls.jpg)

*The middle slice of each file, all at one scale; the windings and the area named above it are those of the whole file. Colour is the number of the winding: ten blue, ten orange and so on, from the core outwards. Grey: no patch, or one whose number is not sure. In PHerc. 268, and where the sheets of a scroll are pressed together, little is traced so far.*

All 13 files are made with version 1.9.2. The first files of PHerc. 125, 211, 358, 800, 826, 1203, 1218 and 1447, online on 27 December until the afternoon, came from versions 1.9.0 and 1.9.1. They had the number of some pieces wrong, most of them by one: 138 pieces of PHerc. 800, 17 of its 5,413 cm², all within the five innermost windings, and 3 to 47 pieces in each of the others. If you took one of them, please take the new one.

*Told to the fit*: at least 30 vertices of the piece lie on a finished winding, and at least 95 % of them on the same one, so the rays tell the fit its number. The other pieces are in the file too, with their number in `windings.csv`, but no ray tells it. *Turns*: from the innermost to the outermost number, without 0.2 % at both ends. *Right numbers* ([bench/numbers_judge.py](../bench/numbers_judge.py)): the judge is ATLAS-15k. Every vertex of its patches takes the number of our nearest told piece within 6 voxels; right are those with the most frequent number of their patch. That finds a wrong step between neighbouring pieces, within the few millimetres of a patch. It does not find a count that is wrong for a whole side of the scroll. sheetwalk has a page on [where its numbers drift](https://github.com/musicowololo-source/sheetwalk/blob/4cabdeae7466ac54f4e6006963312a2b8b83cc1e/docs/drift.md): near the rim they are two windings short on Paris 4 and up to five too long on PHerc. 139. So trust them between pieces that lie close together, not from the core to the rim. [ATLAS-30K](https://huggingface.co/datasets/Qualzz20/ATLAS-30K), a second set by the same author, has patches in eight of these scrolls. By the same rule 98.6 % of the numbers are right along 551 cm² of it, from 97.1 % in PHerc. 1218 to 99.5 % in PHerc. 813. All areas are rounded row by row.

**A second count, made without this one.** On 27 December Forrest published [unrollings of PHerc. 211, 358 and 1447](https://dl.ash2txt.org/community-uploads/forrest/volcomp/), each as one numbered surface. They are solved from the votes of the team's winding surface model v3, without sheetwalk and without our patches. So the turns of these surfaces can be held against the numbers in our files, wherever a piece lies within 6 voxels of them. One whole number is taken off for the whole scroll.

- PHerc. 1447, slices 2,500 to 14,500, 3,838 cm²: the two counts are the same on 96 % of the area from turn 20 to 50 and on 86 % inside turn 20. Outside turn 50 they are the same on 58 %, and on 31 % they differ by one turn, where nearly always ours is the lower one. So on a part of the scroll one of them loses or gains a turn there. We do not know which.
- PHerc. 358, slices 1,000 to 9,829, 1,201 cm²: the two counts part all the way. In slices 3,500 to 5,000 the other surface has 90 turns between the core and the rim (median over 36 directions at three heights), sheetwalk's windings, which our file follows, have 109. So we counted sheets in the scan itself, as peaks of the grey value along their normal, at 2,400 places drawn evenly from the core to the rim. In PHerc. 1447, where the two counts agree, this gives 4 to 14 % more than they do, depending on how clear a place has to be. With that taken off, the scan of PHerc. 358 shows about 100 to 107 sheets where the counts have 90 and 109. So neither is right all the way across. Trust our numbers in this scroll over a few turns, not from the core to the rim.

The patches themselves pass this check well: where they meet that surface, 96 % of the area of our published patches stays on one turn of it in PHerc. 1447, and 91 % in PHerc. 358. The programs of this comparison are not in the repository yet.

![One slice of PHerc. 1447 with every numbered piece](turns1447.jpg)

*Slice 5,000 of PHerc. 1447 with the 877 pieces of its file that cross it. Every second turn has the other colour: along a sheet the colour stays, from sheet to sheet it changes. (To the right of the middle, where a turn begins, the two swap.) Grey: pieces whose number is not sure enough to tell the fit. Below, the white frame three times as large. Nobody has set a point or checked a patch here. Bars: 1 cm and 2 mm.*

The numbers go through the whole height of the scroll, so fits of slices on top of each other get the same ones. (With a count for every window they [drift apart](SPIRAL.md#where-two-windows-meet).) Slab by slab the program numbers the slices around a border twice. It stops unless they share at least 1,000 points and 99 % of these keep their number, after one shift for the whole border.

In three windows of Paris 4 an input made this way put 75.4 % of people's hidden marks on the right winding, the patches that people checked 68.3 % ([the test](SPIRAL.md)). One window was fitted from a file as it is ([announced before](SPIRAL_PLAN.md), 13:37): PHerc. 800, slices 11,000 to 12,500. 85.8 % of the area of the hidden ATLAS-15k patches lies on one winding, 34.7 % without patches; with an input made for this window alone, from new tracings, it is 87.8 %. Nobody has fitted one of these files over its whole height yet. The team's sheet normals are not in them. `README.txt` says how to fetch them for the slices you fit, and how to start villa's fitter.

For one window it is quicker to make its own input: `sheetvote spiral PHerc0358 --z 3500 5000 --patches --windings --out FOLDER` takes 7 minutes and has only the patches and rays of those slices. Villa of today links every point to its patch when it starts for the first time. For the 330,000 points of a window that took half an hour; the file of a whole scroll has up to 1.5 million. The file of PHerc. 268 (120,000 points) went from the zip to the first step of a fit in 20 minutes, by the words of its `README.txt` and with villa of 26 December: 8 minutes for the sheet normals of 600 slices, 4 for the import, 8 for the first start.

To make one yourself takes 7 to 17 minutes on 12 cores, without a graphics card: `python bench/whole_input.py PHerc0358 --out PHerc0358_spiral`.

## One patch

- `x.tif`, `y.tif`, `z.tif`: voxels of the full-size scan named as `volume` in `meta.json`; -1 = no vertex. Vertices are 20 voxels of about 9 µm apart (0.19 mm).
- `votes.tif`: how many *other* tracings lie on this vertex.
- `meta.json`: `scale`, `bbox`, `area_cm2`, `votes_median`, `side`, and `agreement`, the share of *yes* among all votes about this patch. Sort by it if you want the safest first.

VC3D opens the folders as segments, `vc_tifxyz2obj`, `vc_render_tifxyz` and villa's spiral fitting read them as they are.

The coordinates belong to the older reconstructions of each scan, the ones the surface predictions were made on. To use the patches on the volumes of 23 December 2026, move the folders with [HARMOS](https://github.com/AndreasHad04/vctomo-align); it covers ten of the 13 prize scrolls, the other three have no new volume. We tried it on 300 patches of PHerc. 191: 14 seconds, and at 80 places picked at random the moved patch lies on the same papyrus to 0.06 voxels (median).

Patches come largest first. A place of a sheet is given once; neighbours may overlap a little, a patch keeps up to 30 % of area that an earlier one already has.

## Which way a patch faces

Every patch is laid out like the sheets the team publishes: the first row is the top of the scroll, and the normal (rows × columns, in z, y, x) points into the papyrus, away from the writing. So the layers of a render come in the usual order, and text is upright and not mirrored.

Which end of a scan is the top stands in the team's catalogue. For PHerc. 125 and PHerc. 1203 it does not say; there the rows run with rising z, and text may stand on its head.

Which side a patch lies on, a tracer does not know. [Three witnesses](../sheetvote/facing.py) decide it afterwards:

- The surface prediction follows the written face. Behind it the scan is bright (papyrus), in front of it darker (the gap to the next sheet).
- The written face looks to the middle of the scroll. The middle is found from the patches themselves: it is the place that has the backs of most of them turned to the outside.
- Patches that lie along each other face the same way.

`side` in `patches.csv` is the resulting certainty, 0.5 to 1. The check: of our patches on the 37 hand-made sheets of PHerc. 139 (made without knowing them), 986 face the same way as the sheet and none the other way ([`bench/side.py`](../bench/side.py)). Before the witnesses were asked it was 542 to 444. In the prize scrolls 93 to 99 % of the area (PHerc. 268: 83 %) looks to the middle line, which is not used here (before: 45 to 60 %). It is the hand-drawn line that the team publishes where there is one, else the one that [vesuvius-auto-umbilicus](https://github.com/laoniandisko/vesuvius-auto-umbilicus) found. Against the [lines of yupengtang](https://github.com/yupengtang/vesuvius-3d-ink), which lie beside the middle in places, it was 92 to 97 %; where a patch and those lines disagreed and the scan was clear about it, the scan sided with the patch in 76 to 100 % of the cases.

If you took files before 26 December, 02:35 UTC, please take the new ones. On the 25th half of the patches were laid out the other way round, and after that PHerc. 191, 257, 813 and 1218 still stood on their heads.

## Which slices are reserved

The 2027 ink detection prize reserves the third of each of the 13 scrolls with the highest z for judging. Whoever trains for that prize must leave out the patches there. The z range of every patch is in `patches.csv`.

## How good are they

*Wrong pairs*: take two spots of one patch, 0.4 to 6 mm apart, beside the same patch of the judge and at least one of them on it; how often is the other one on a different sheet? The judge is [ATLAS-15k](https://huggingface.co/datasets/Qualzz20/ATLAS-15k): patches of the writing side that somebody else traced on the same scans, with other tools. Where the two disagree, either can be wrong, so this counts their mistakes too. A patch that never leaves its sheet has 0 %. *Not judged*: less than 0.5 cm² of ours lies on patches of ATLAS-15k.

Scrolls with truth made by hand (fibres, unrolled sheets) are in [BENCHMARK.md](BENCHMARK.md).

To repeat it: [`bench/atlas15k.py`](../bench/atlas15k.py) turns ATLAS-15k into tifxyz folders, [`bench/atlas15k_judge.py`](../bench/atlas15k_judge.py) prints the numbers of the table. (The area there counts vertices, 2 to 6 % more than the sum of `area_cm2`, which counts whole squares between them.)
