# sheetvote

**Trace a scroll many times, keep what the tracings agree on.**

A mesh tracer that slips onto the neighbouring sheet does not notice it. The mesh goes on, smooth and plausible, and the text on it is now two texts. One tracing cannot show where that happened. Several can, because they slip in different places.

sheetvote traces every place about five times from random starts. The tracings vote, spot by spot, whether two spots of a mesh lie on the same sheet; the angle between the mesh and the sheet normals is a second witness. The mesh is cut where the evidence says that it changes the sheet.

![The same four starts with GrowPatch and with sheetvote, before and after the vote](docs/same_starts.png)

*PHerc. 139. Each row is one start. The colour shows on which sheet every spot really lies, judged by [an independent unrolling](https://github.com/AndreasHad04/pherc139-unrolled) that sheetvote never sees. White lines are the cuts: after them blue and orange are separate patches, each on one sheet. Four of 295 starts, picked because they show the effect clearly; the table below counts all of them.*

In short:

- **171,042 confirmed patches, 34,758 cm², in all 13 scrolls** of the 2027 ink detection prize, [ready to load](#the-data). No seeds, no hand work.
- **3 wrong pairs in 100 instead of 23** with GrowPatch from the same starts, on four times the area, judged by sheets that people traced by hand ([how much better](#how-much-better)).
- **Windows of two prize scrolls unrolled without any hand work**, from public data. In both, 85 % or more of the area of hidden check patches lies on one winding, without patches 35 % or less; and in one of them the known text can be read ([next section](#a-window-of-a-prize-scroll-unrolled-without-hand-work)).
- On Paris 4 a spiral fit does better with these patches than with those that people checked: in two windows of three, and over all three 73 to 74 against 68 % ([more](#on-paris-4-next-to-patches-that-people-checked)).

## A window of a prize scroll, unrolled without hand work

The team unrolls whole scrolls with a spiral fit. It wants patches that people have checked, and only Paris 4 has many of those. This command makes the whole input for villa's `fit_spiral.py` from public files, and nobody looks at a patch. It prints the two villa commands that do the fit, and the one that turns the result into flat windings:

```bash
sheetvote spiral PHerc1447 --z 13000 14500 --out spiral/PHerc1447
```

![Known text on a mesh traced by hand, on the fit with our patches, and on the fit without patches](docs/fit_text.jpg)

*PHerc. 1447, where [the text is known](https://huggingface.co/datasets/YoussefMoNader/ink-8um-pherc1447-surfaces). Left: what an ink model ([argus-v3](https://huggingface.co/ruiconte/argus-v3)) sees on each surface. Right: the public hand labels, wherever the surface runs within 26 µm of the sheet they were drawn on. Top: that sheet, traced by hand. Middle: the winding of the fit that runs there. Bottom: the same fit without patches.*

| PHerc. 1447, z 13000 to 14500 | no patches | **with sheetvote** |
|---|---|---|
| area of ATLAS-15k patches, which no fit has read, that lies on one winding | 25 % | **88 %** |
| labelled text on a single winding, two places | 7 % and 10 % | **65 % and 89 %** |
| the ink model finds the text there (average precision) | text in shreds | **0.73 and 0.70** |
| ... on the mesh traced by hand, same pixels | | 0.74 and 0.69 |

*On one winding: within 0.45 windings and 6 voxels (52 µm) of it, villa's own measure. [ATLAS-15k](https://huggingface.co/datasets/Qualzz20/ATLAS-15k) are patches that somebody else traced on the same scan.*

![The windings of both fits in one slice](docs/fit_1447.jpg)

*The middle slice of the window, where the most ATLAS-15k patches cross it. Blue: the windings of the fit. Dots: those patches, green on the winding of their patch, orange on another one.*

![One winding of both fits laid flat](docs/fit_1447_flat.jpg)

*The winding through the largest of these patches, laid flat, 5.2 x 1.2 cm of plain CT. Without patches it runs through many sheets; with ours the fibres run on.*

The same on PHerc. 800, z 11000 to 12500, where two other tools can be put beside it:

| PHerc. 800, z 11000 to 12500 | no patches | OneSheet's patches | sheetstack's input | **with sheetvote** |
|---|---|---|---|---|
| area of ATLAS-15k patches, which no fit has read, that lies on one winding | 32 % | 75 % | **85 %** | **85 %** |
| area of ATLAS-30K patches, by the same rule | 22 % | 68 % | 68 % | **79 %** |
| pairs of points numbered right, sheets that touch ([KOLLEMA](https://github.com/AndreasHad04/kollema)) | 73 % | **93 %** | 86 % | 92 % |

*OneSheet v0.20 grew 20,000 patches here from the team's surface tracks and counted their windings itself; for ours the windings were counted on the same tracks. [sheetstack](https://github.com/brilliantnodes/sheetstack) 1.1 publishes its input ready made. Same fitter, same settings; everything else about these fits: [docs/SPIRAL.md](docs/SPIRAL.md).*

## On Paris 4, next to patches that people checked

Here people have marked how the sheets run, so every fit can be scored on points that it has never seen:

![Three fits of the same slice: without patches, with patches checked by people, with ours](docs/spiral_fit.png)

*Slice 10343. Dots: points on arcs that people drew along the sheets, green on the right winding, orange on a wrong one.*

| hidden points on the right winding, % | z 9900 | z 13400 | z 8000 | mean |
|---|---|---|---|---|
| the team's winding inference alone, no patches | 31 | 28 | 40 | 33 |
| ... and the team's automatic fibre traces | 53 | 63 | 65 | 61 |
| patches checked by people | 57 | 74 | 75 | 68 |
| OneSheet v0.21, as published | 66 | 80 | 78 | 74 |
| sheetstack's published input | | 76 | | |
| **what `sheetvote spiral` makes alone** | 62 | 78 | 74 | **71** |
| **our patches, windings counted on the team's tracks** | 67 | 81 | 72 | **73** |
| **... cut where the count of the windings changes** | 69 | **82** | 68 | **73** |
| **... and mended where neighbouring sheets are cut at the same place** | **69** | 81 | 71 | **74** |

Over the three windows that is 5.1 points more than with the checked patches (95 % interval 1.9 to 7.8), 4.4 with the cut (0.7 to 8.8) and 5.5 with the cut mended (2.6 to 8.4). In the third window ours fall behind, because at one place the count of the windings is off by one.

The patches themselves can be judged there as well, by 645 fibres that the team followed by hand. Of the pairs of places 2 to 4 mm apart on one patch, 1.5 % lie on different sheets in ours and 1.8 % in the patches that people checked; at 4 to 8 mm it is 2.1 against 3.1 % ([table](docs/SPIRAL.md#the-patches-themselves-by-645-fibres)).

The test is [OneSheet's](https://github.com/praysimanjuntak/onesheet/blob/main/docs/unwrapping.md#evidence-from-fits), with villa's fitter unchanged, and its page now [lists our run beside its own](https://github.com/praysimanjuntak/onesheet/blob/main/docs/unwrapping.md#somebody-else-repeated-the-test). OneSheet was also the first to show that patches nobody has checked can beat checked ones, with patches grown from the team's surface tracks. Ours come from the surface prediction alone. The windings were counted on the team's tracks here. `sheetvote spiral` draws its own, for scrolls without any; what the command makes by itself is 3.0 points ahead of the checked patches (1.2 to 5.0). Fits of prize scrolls are running. Every number so far: [docs/SPIRAL.md](docs/SPIRAL.md). The plan, written before the first fit: [docs/SPIRAL_PLAN.md](docs/SPIRAL_PLAN.md).

## What a slip does to the text

![Sheet w046 as published, the same sheet cut by sheetvote, and sheet w045 at the same place](docs/text.png)

*Two published sheets of PHerc. 139, read by the team's ink model (public data). In the middle of w046 the mesh lies on the next sheet: the lines of writing stop at the dashed line, and pieces of another text stand there. sheetvote cuts this piece out (orange; grey: other small pieces) without looking at the ink. Right: the published sheet w045 is on the right sheet here, and the lines go on. The unrolled scroll agrees: turn 42 around the piece, 43 inside it, 42 on w045.*

## How much better

Same random starts, same surface prediction, everything counted. *Wrong pairs*: take two spots of one patch, how often are they on different sheets?

![Area against wrong pairs on two scrolls](docs/chart.png)

| | area | wrong pairs before | after the vote |
|---|---|---|---|
| **PHerc. 139**, GrowPatch, 295 starts | 223 → 189 cm² | 22.9 % | **3.5 %** |
| the same starts, our tracer | 914 → 816 cm² | 38.5 % | **3.1 %** |
| **PHerc. 332**, GrowPatch, 237 starts | 615 → 335 cm² | 16.2 % | **3.1 %** |
| the same starts, our tracer | 816 → 608 cm² | 17.8 % | **4.3 %** |
| **PHerc. 139**, the 37 published sheets | 1,469 → 1,201 cm² | 30.5 % | **6.7 %** |

The judge is always the work of somebody else: hand-made sheets for the starts on PHerc. 139, 303 hand-traced fibres for PHerc. 332 (spots 2 to 4 mm apart), the unrolled scroll for the published sheets.

[OneSheet](https://github.com/praysimanjuntak/onesheet) cuts traces where they change the sheet, too. Its author published a test for that, the 37 sheets of PHerc. 139, and [reports our result beside their own](https://github.com/praysimanjuntak/onesheet/blob/ce98ad22864f1a80e3d0bfd6961d1015787b5532/docs/unwrapping.md#judged-by-someone-elses-unrolling):

| | sheetvote keeps | wrong pairs | OneSheet keeps | wrong pairs |
|---|---|---|---|---|
| the 37 published sheets of PHerc. 139 (our tables were learned on this scroll) | **75.0 %**, strictness 3 | 4.8 % | 60.5 % | 5.5 % |
| 4,793 unchecked traces of Paris 4 (OneSheet was tuned on this scroll) | **81.0 %**, the default | 1.4 % | 58.7 % | 1.5 % |

*Share of the area; [both tests, all settings](docs/BENCHMARK.md#the-37-published-sheets-of-pherc-139-next-to-onesheet).*

Other scrolls, larger distances, a control, and what the judges themselves get wrong: [docs/BENCHMARK.md](docs/BENCHMARK.md).

## What you can do with it

- **Check the meshes you have**: `sheetvote clean` gives a second opinion about GrowPatch or hand-made traces. It moves no vertex. You get the confirmed pieces as tifxyz and the places where it cut as a point collection to look at in VC3D.
- **Trace a whole scroll**: `sheetvote atlas` turns a published surface prediction into confirmed patches, from random starts and without a graphics card.
- **Just take the patches**: [ready data](#the-data) for all 13 scrolls of the 2027 ink detection prize.
- **Unroll a window**: `sheetvote spiral` makes a complete input for villa's `fit_spiral.py` from public data alone, for a window of any of the 13 prize scrolls: patches several deep, surface tracks, counted windings, normals. After the fit `sheetvote windings` makes one flat surface of every winding, ready for an ink model ([docs/SPIRAL.md](docs/SPIRAL.md)).
- **Measure**: `sheetvote judge` scores any set of patches against hand-traced fibres or sheets, the same way as above.

## The data

Confirmed patches for the scrolls of the 2027 ink detection prize, traced without a single hand-set point. *Wrong pairs* is measured with [ATLAS-15k](https://huggingface.co/datasets/Qualzz20/ATLAS-15k), patches that somebody else traced on the same scans.

![One slice of every scroll with its patches, and a close-up](docs/gallery.png)

*One slice of each scroll with the patches that cross it, and below it the white square enlarged. Colours only tell neighbours apart.*

<!-- data:begin -->
| scroll | patches | area | of it below the reserved third | mean patch | wrong pairs (area judged) |
|---|---|---|---|---|---|
| PHerc. 125 | 18,401 | 3,815 cm² | 2,095 cm² | 0.7 cm² | 5.1 % (83 cm²) |
| PHerc. 191 | 12,371 | 2,373 cm² | 1,636 cm² | 0.5 cm² | 7.4 % (4.2 cm²) |
| PHerc. 211 | 10,958 | 2,413 cm² | 1,821 cm² | 0.8 cm² | 4.5 % (10 cm²) |
| PHerc. 257 | 7,589 | 1,174 cm² | 583 cm² | 0.3 cm² | 10.5 % (1.0 cm²) |
| PHerc. 268 | 5,093 | 781 cm² | 629 cm² | 0.4 cm² | not judged |
| PHerc. 358 | 12,011 | 2,338 cm² | 1,636 cm² | 0.5 cm² | 5.2 % (7.1 cm²) |
| PHerc. 800 | 26,790 | 5,580 cm² | 3,977 cm² | 0.7 cm² | 3.2 % (191 cm²) |
| PHerc. 813 | 9,507 | 1,798 cm² | 1,097 cm² | 0.5 cm² | 5.3 % (35 cm²) |
| PHerc. 826 | 11,386 | 2,694 cm² | 1,665 cm² | 0.8 cm² | 5.1 % (58 cm²) |
| PHerc. 1203 | 12,633 | 2,539 cm² | 1,703 cm² | 0.6 cm² | 6.1 % (69 cm²) |
| PHerc. 1218 | 12,370 | 1,724 cm² | 1,398 cm² | 0.3 cm² | 6.9 % (44 cm²) |
| PHerc. 1447 | 19,712 | 5,547 cm² | 4,405 cm² | 1.1 cm² | 2.9 % (160 cm²) |
| PHerc. 1545 | 12,221 | 1,980 cm² | 1,441 cm² | 0.4 cm² | 5.5 % (42 cm²) |
| **all 13** | **171,042** | **34,758 cm²** | **24,087 cm²** | | |
<!-- data:end -->

*Mean patch* is taken over the area: how large is the patch that a random spot lies on. The totals are summed before rounding. *Not judged*: ATLAS-15k has 22 patches in PHerc. 268, in two places, and practically none of ours lie there. The inner turns of that scroll are pressed together; most of our patches are in the outer ones.

The writing is on them:

![An ink model on one of the patches, on the hand-made mesh, and the known text](docs/reading.png)

*PHerc. 1447, the patch with the most known text on it. Left: read by an ink model ([argus-v3](https://huggingface.co/ruiconte/argus-v3)). Middle: the hand-made mesh at the same place, read by the same model. Right: the [public hand labels](https://huggingface.co/datasets/YoussefMoNader/ink-8um-pherc1447-surfaces). Nobody drew or corrected the patch. Our patches cover 64 % of the labelled area; there the model scores an AUC of 0.834 on them and 0.821 on the hand-made mesh, no difference that we can show (-0.004 to +0.030, [how it was measured](docs/BENCHMARK.md#can-one-read-on-the-patches)).*

Files are in the [release](https://github.com/samvsnvsn/sheetvote/releases): `SCROLL_s2.zip` is this table, `SCROLL_s4.zip` the strict version with fewer mistakes and less area. Every patch is laid out with the written side as in the published sheets; of 986 that could be checked on PHerc. 139 none is the wrong way round ([how we know](docs/DATASET.md#which-way-a-patch-faces)). Files from before 26 December, 02:35 UTC, were not, please take the new ones. Format, coordinates, how to load them and how to move them to the reconstructions of 23 December 2026: [docs/DATASET.md](docs/DATASET.md).

## Use

```bash
pip install git+https://github.com/samvsnvsn/sheetvote
```

Python 3.10 or newer on Linux, macOS or WSL. It runs on the CPU and reads the public scans over the net, only the pieces it needs.

Try it on one of the team's unverified traces of Paris 4. By the hand-traced fibres 29 % of its pairs are wrong. Half a minute on 8 cores:

```bash
T=auto_grown_20260421092005954_region_002
for f in x.tif y.tif z.tif meta.json; do
  curl -sfL --create-dirs -o trace/$f https://huggingface.co/buckets/scrollprize/datasets/resolve/spiral/PHercParis4/unverified_patches/$T/$f
done
sheetvote clean PHercParis4 trace --level 2 --out cleaned
# trace: 0.86 cm2, 0.67 cm2 confirmed in 2 pieces      (0.66 to 0.70 with other --jobs)
```

`--level 2`: this trace is in the voxels of level 2 of the scan. Traces in full-scan voxels need no `--level`.

```bash
# a second opinion about your traces (tifxyz folders)
sheetvote clean PHerc0139 my_trace another_trace --out cleaned

# confirmed patches of a whole scroll, slab by slab; here only the first slab
sheetvote atlas PHerc1447 --out atlas/PHerc1447 --slabs 0
sheetvote export atlas/PHerc1447/*_s2.npz --out PHerc1447.zip --least 1

# your own scan: any surface prediction as Zarr, with or without sheet normals
sheetvote atlas MyScroll --surface https://.../surface.zarr --um 9.4 --out atlas/MyScroll

# input for villa's spiral fit, here a scroll that has no published surface tracks; prints the commands for the fit
sheetvote spiral PHerc1447 --z 5500 7000 --out spiral/PHerc1447_z05500

# the same in minutes: our published patches and sheetwalk's published windings, both fetched by the program
sheetvote spiral PHerc0358 --z 3500 5000 --patches --windings --out spiral/PHerc0358_z03500

# and after the fit: one flat surface for every winding, for an ink model
sheetvote windings PHerc1447 spiral/PHerc1447_z05500/fit/meshes/fitted --spiral spiral/PHerc1447_z05500 --out spiral/PHerc1447_z05500/windings

# measure
sheetvote judge atlas/PHercParis4/*_s2.npz --fibres eval_fibers

sheetvote scrolls      # the 36 scrolls whose published predictions it knows by name
```

`clean` writes `NAME_p00`, `NAME_p01`, ... (pieces, vertices untouched), `NAME.report.json` (how many tracings lie on the trace, how much of it is confirmed, the area of each piece) and `NAME.cuts.json` (load it in VC3D as a point collection to see where it cut). Four traces of 2 to 3 cm² take a minute and a half on 14 cores.

`atlas` needs 5 to 13 minutes and up to 60 GB of memory for a slab of 3 cm height with 27 cores, less than two hours for a whole scroll; `--rows 4` makes thinner slabs for a smaller machine. `--strictness 3` or `4` gives fewer mistakes and less area. `--overlap` keeps every confirmed piece, also where another one lies already: that is the better input for a [spiral fit](docs/SPIRAL.md).

## How it works

1. **Trace** ([tracer.py](sheetvote/tracer.py)). A net grows from a random spot of the surface prediction, always on the side that is easiest to continue, with springs that keep it even and smooth. Starts go where few tracings lie so far, until every place has about five.
2. **Vote** ([votes.py](sheetvote/votes.py)). For two spots of a mesh, 36 to 216 voxels apart: every other tracing that lies on the mesh at both says *yes*; one that lies on it at the first and on another sheet at the second says *no*. A mesh never votes about itself.
3. **Second witness** ([fields.py](sheetvote/fields.py)). A mesh that crosses to the next sheet runs at an angle to the sheets for a while. The team's Lasagna fields know the direction of the sheets; the two detectors of [OneSheet](https://github.com/praysimanjuntak/onesheet) measure how far the mesh climbed. Where a scan has no such fields, the votes decide alone.
4. **Cut** ([cut.py](sheetvote/cut.py)). Votes and climbs become one number per pair of spots: how much more likely than not are they on one sheet. Groups join by the *sum* of the evidence between them, the strongest first, so a link that slipped is weighed against all the others between the same two groups.
5. **Choose** ([atlas.py](sheetvote/atlas.py)). The biggest confirmed piece first, others only where nothing lies yet.
6. **Turn** ([facing.py](sheetvote/facing.py)). Every patch is laid out with the written side the same way as in the published sheets, so that a render is neither mirrored nor back to front. The scan, the shape of the scroll and the patches around decide. The first row is the top of the scroll, where the team's catalogue says which end that is (not for PHerc. 125 and 1203).

## What it cannot do

- It works on the surface prediction. Where two sheets are glued together in the prediction over centimetres, all tracings make the same mistake and agree on it.
- It gives patches, not a scroll. `sheetvote spiral` numbers the windings of a window, but these numbers hold between neighbours, not from the middle of the scroll outwards. The middle line itself is an input: for seven of the 13 prize scrolls the team drew it by hand, for the other six, PHerc. 1447 among them, a program found it.
- Confirmed means *several tracings agree*, not *a human has checked*. The error that is left is in the tables.
- It cuts good papyrus too: with GrowPatch traces of PHerc. 332 nearly half of the area does not pass.

## Two fixes for villa

Two faults in the team's tools got in the way of this work: `vc_tomography` draws bands across the slice where two half-scans meet, and `vc_object_store` needs hours to take in new patches. We sent both to villa ([#3157](https://github.com/ScrollPrize/villa/pull/3157), [#3158](https://github.com/ScrollPrize/villa/pull/3158)); pictures and numbers are also in [villa/](villa/README.md).

## Related tools

Sheet switches get a lot of attention at the moment. These tools do something else about them than this one:

- [OneSheet](https://github.com/praysimanjuntak/onesheet) cuts traces by the sheet normals, grows patches from surface tracks and counts windings for a spiral fit. Its `link_windings.py` takes our patches as they are.
- [layerslip](https://github.com/cwklurks/layerslip) moves the part that slipped back onto its sheet instead of cutting it off, without a graphics card.
- [sheet-reseat](https://github.com/hayasheesh/vesuvius-sheet-reseat) does the same for GrowPatch patches with the team's winding-surface model, on a graphics card.
- [skipped-sheets](https://github.com/samvsnvsn/skipped-sheets), also ours, lists the sheets that a set of surfaces leaves out.

## Credits

- Surface predictions, scans, Lasagna fields, spiral datasets, hand-made sheets and fibres: [Vesuvius Challenge](https://scrollprize.org) (data CC BY-NC 4.0). The scans: G. Angelotti, S. Parsons, S. Johnson, E. R. Dal Prà, J. Rudolph, P. Tafforeau, A. Mirone, P. Henderson, H. Schilling, F. McDonald, D. Josey, Y. Nader, C. S. Parker, W. B. Seales, *Vesuvius Challenge - CT Scans of Herculaneum Papyri*, Vesuvius Challenge.
- The count of the windings: [lattice-unroll](https://github.com/mrwatts88/lattice-unroll) by Matt Watts (MIT); the links between patches: `link_windings.py` of OneSheet; middle lines of the scrolls: drawn by the team where there is one, else found by [vesuvius-auto-umbilicus](https://github.com/laoniandisko/vesuvius-auto-umbilicus) (MIT); up to version 1.5.0 those of [yupengtang](https://github.com/yupengtang/vesuvius-3d-ink) (MIT). `sheetvote spiral` fetches these at fixed versions.
- The formula that puts the density map right: [sheetstack](https://github.com/brilliantnodes/sheetstack) by Brilliant Nodes (Apache 2.0).
- Slip detectors: [OneSheet](https://github.com/praysimanjuntak/onesheet) by Pray Apostel, MIT; two functions are included unchanged with their licence.
- The independent judges: [pherc139-unrolled](https://github.com/AndreasHad04/pherc139-unrolled) (CC BY-NC 4.0) and [KOLLEMA](https://github.com/AndreasHad04/kollema) (MIT) by AndreasHad04, [ATLAS-15k](https://huggingface.co/datasets/Qualzz20/ATLAS-15k) and [ATLAS-30K](https://huggingface.co/datasets/Qualzz20/ATLAS-30K) by Qualzz20 (MIT).
- Ink model and labels of the reading test: [argus-v3](https://huggingface.co/ruiconte/argus-v3) by ruiconte (MIT) and [the labels of PHerc. 1447](https://huggingface.co/datasets/YoussefMoNader/ink-8um-pherc1447-surfaces) by YoussefMoNader (CC BY-NC 4.0).
- GrowPatch / VC3D and vc_tomography: [ScrollPrize/villa](https://github.com/ScrollPrize/villa).

The code is MIT. The patches are derived from Vesuvius Challenge data and are CC BY-NC 4.0. The code was written with AI assistance (Claude).
