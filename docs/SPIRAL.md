# Does a spiral fit get better?

The team unrolls whole scrolls with a spiral fit. Its main input are surface patches, and the [tutorial](https://scrollprize.org/tutorial_spiral) asks for patches that people have checked. Only PHerc. Paris 4 has a large set of those. So the question is: can patches that nobody has checked take their place?

## In short

**Yes.** `sheetvote spiral` makes the whole input of a fit from public data, without a hand-set point or a checked patch.

- **PHerc. Paris 4, three windows.** Hidden marks of people that lie on the right winding of the fit, the mean of three kinds of marks and three windows: **76.5 %** with our patches and the winding numbers of sheetwalk (`--windings`), **73.5 %** with a count of our own in which the team's winding model votes (`--model-votes`), 68.3 % with the patches that people checked, 60.5 % with the fibre strips of the team's networks, 33.0 % with the winding inference alone. With the fibre strips beside our patches the first becomes **77.8 %**, with OneSheet's patches as well **79.0 %** ([how](#results-one-by-one)). Against the checked patches the first is 8.2 points ahead (95 % interval +6.1 to +10.5), the second 5.3 (+3.2 to +7.4), and both are ahead in each of the three windows. A second judge, which looks at the finished surfaces, puts the second ahead of the checked patches in all nine cells of [its table](#the-finished-surfaces-by-a-second-judge), and the first in slips and in pairs of marks, but not in jumps along the fibres.
- **Where the winding numbers come from.** [sheetwalk](https://github.com/musicowololo-source/sheetwalk) has numbered the sheets of 21 whole scrolls with rays and minimum cuts. It shares the surface prediction with us and nothing else. Cut and numbered by its windings our patches reach 5.2 points more than with our own count (+2.9 to +7.5), in minutes and without a graphics card. The patches count too: with sheetwalk's own patches and the same numbers (WW) it is 72.2 %, 4.3 points less than with ours (+2.8 to +6.0).
- **Our own count needs nobody's windings.** It reaches 71.3 %, still 3.0 points more than checked patches (+1.2 to +5.0). When the team's winding model votes in it, in about 1,100 random cubes for 1,000 slices, that is worth 2.2 points more (+0.6 to +4.0).
- **The count matters more than who looked at the patches.** [OneSheet](https://github.com/praysimanjuntak/onesheet/blob/bcd32d2a878bc2111a65d4cd122cd54badf231a7/docs/unwrapping.md#evidence-from-fits) was the first to show that unchecked patches with counted windings beat checked ones. It has now given the checked patches a count as well, and then they are level with its own. We tried it with sheetwalk's numbers (VW): they bring the checked patches 6.9 points (+4.8 to +9.0), and then they are level with ours (75.1 against 76.5 %, difference +1.3, -0.5 to +3.2).
- **PHerc. 800, a window of a prize scroll, five inputs:** 87.8 % of the area of the hidden ATLAS-15k patches lies on one winding with our patches and sheetwalk's numbers, 85.9 % with our own count, 85.2 % with the input of sheetstack, 75.9 % with 17,493 patches that OneSheet grew and checked, 34.7 % without patches. The first is ahead of each of the others with its whole 95 % interval, of sheetstack's only just (+2.6, +0.1 to +5.4).
- **PHerc. 1447, z 2,500 to 14,500**, for which the team publishes neither surface tracks nor checked patches: 90 % (133 cm² in seven of the eight windows), without our patches 21 and 25 % in the two windows where we tried.

![Share of the hidden marks on the right winding, for the main inputs](spiral_bars.png)

What does not hold, or is not certain, stands on this page as well: a window where the count of the windings failed at first, leads that are smaller without one kind of mark, and seams between windows where the winding numbers drift. Where other tools are ahead stands in the [README](../README.md#where-others-are-ahead).

## What we learned about the spiral fit

Each point with the test behind it. Points are those of the main score on Paris 4, with the 95 % interval.

1. **Patches that nobody has checked can take the place of checked ones.** Made from the surface prediction, the sheet normals and a middle line they are 5.3 points ahead over the three windows (+3.2 to +7.4). OneSheet was the first to show this, with patches grown from the team's surface tracks. With the same numbers for both, sheetwalk's, the difference between ours and the checked ones is +1.3 (-0.5 to +3.2).
2. **The count of the windings is worth most, and it is the weak place too.** The same patches gain 5.8 points from it (+2.0 to +8.4), and with checked patches it is the same: +6.7 in OneSheet's test (+4.6 to +9.1), +6.9 in ours with sheetwalk's numbers (+4.8 to +9.0). It fails in spots, not everywhere: at z 8000 nearly the whole loss of our first fits comes from two sheets that lie 90 voxels apart and carry one number. The same patches with the numbers of a better count, sheetwalk's, gain 5.2 points more (+2.9 to +7.5).
3. **The team's winding model can mend that.** In about 1,100 random cubes it numbers the sheets, also across a wide gap, and pairs of track pieces in a cube vote for the number of windings between them. By the marks of people the count then has 95.5 % of the pairs right instead of 86.1 at z 8000 (+9.5, +4.1 to +16.5), 84.7 instead of 82.4 at z 9900 (+2.3, -0.5 to +6.0), and at z 13400, where it was right everywhere, it stays so. The fits follow: +4.1 points at z 8000 (+1.7 to +7.1), +2.2 over the three windows (+0.6 to +4.0). We have not tried it in a prize scroll yet.
4. **Cut a patch that slips, do not leave it out.** Where the count of the windings changes on a patch, a cut is worth 5.0 points more than dropping the patch (+3.0 to +7.4, two windows). What is dropped leaves a hole.
5. **Fewer wrong numbers do not help if the rays get shorter.** Two stricter rules for what the fit is told about the number of windings between patches told far fewer wrong numbers, by the marks of people. The four fits with them gave +0.4, -0.2, +0.3 and -1.7 points. The rules had also made the rays shorter: 9 instead of 70 windings in the median.
6. **The fibre strips lie on both faces of the sheet.** Beside our patch of the same number a strip that runs along the winding lies 0.8 voxels further out (8 µm, median), one that runs up the scroll 3.4 voxels (33 µm). villa has a setting for that (`pcl_vertical_fiber_radial_offset_voxels`), but not for strips that go in as patches. Moved by villa's own 4 voxels, 72 % of the upright strips lie within 4 voxels of our patch, before it 50 %.
7. **Nobody gets more than 58 % of the hidden fibres right, and that is not a matter of a few fibres on wrong windings.** In every fit nearly nine of ten fibres are partly right, 20 to 80 % of their points. A fibre runs somewhere in the thickness of the sheet; beside the surface of a good fit it wanders by 6 to 8 voxels (60 to 75 µm, standard deviation), and a point counts only within 6. The arcs and the winding marks reach 99 %.
8. **The density maps show 1.1 to 1.6 windings for each one there is.** [sheetstack](https://github.com/brilliantnodes/sheetstack) found this and the formula that puts it right. Between sheets that touch, a fit without patches then has 1.00 and 1.07 windings instead of 1.20 and 1.28 (PHerc. 1447 and 800). With our patches ATLAS-15k stays where it was, 85.4 %, in the one window where we tried both maps.
9. **The middle line of the scroll counts as well.** At z 8500 of PHerc. 1447 the line we used first lies 610 to 750 voxels beside the one we use now. The same command with the better line gives 91.1 instead of 88.3 % ([both lines](#the-middle-line)).
10. **A fit is worst at its ends.** In the last 25 slices of a window 73 % of the ATLAS-15k area lies on one winding, more than 400 slices away 93 % (two windows of PHerc. 1447). Windows that shall be joined should overlap.
11. **Counts of neighbouring windows part, and no judge of a single window sees it.** Each of our eight windows of PHerc. 1447 was fitted with a count of its own. Of the patches of other people that cross a border only 59 % keep their number, and at two borders the difference depends on the side of the scroll. In windings that were counted over the whole height 98 % keep it. So a whole scroll needs one count for all windows ([border by border](#where-two-windows-meet)).

## The test

[OneSheet](https://github.com/praysimanjuntak/onesheet/blob/main/docs/unwrapping.md#evidence-from-fits) published a good test for this, and we use it unchanged, so the numbers can be put side by side:

- PHerc. Paris 4, three windows of 1,000 slices: z 9900 to 10900, 13400 to 14400, 8000 to 9000.
- villa's fitter at commit `5a4388f`, 30,000 steps. Every fit gets the umbilicus, the outer shell, the sheet normals and the winding inference. No surface tracks, no points set by people, and fibres only where it says so. People made the first two. The rays of the winding inference, as [OneSheet points out](https://github.com/praysimanjuntak/onesheet/blob/b4d7142dc733ce1ae481ed17e3192f85290c9e73/docs/unwrapping.md#evidence-from-fits), were placed by the team with a fit that had checked patches; the fitter reads only the rays and where they cross a sheet. That is the same for every row but one: with sheetwalk's rays in their place (WR) our patches reach 76.9 % against 76.5 (difference +0.4, -0.3 to +1.2), so the result does not rest on them.
- The score is taken on marks of people that the fit does not read: arcs drawn along one sheet (within a slice, at z 8000 up the scroll), fibres that run up the scroll, and marks that count windings. A point is right if it lies within 0.45 windings and 6 voxels of where the fit puts it. The main number is the mean of the three kinds.

In the prize scrolls the judge is ATLAS-15k: patches that somebody else traced and no fit has read. Two more judges follow below. There the fits have the settings that `sheetvote spiral` writes, which leave out the outer shell and the winding inference.

## Results, one by one

Written on 28 December 2026, 08:50 UTC.

**Paris 4, next to patches that people checked.** Hidden points on the right winding:

| | z 9900 | z 13400 | z 8000 | mean | against checked patches |
|---|---|---|---|---|---|
| **`sheetvote spiral --windings`: our patches, cut and numbered by sheetwalk's windings (WK)** | **71 %** | **81 %** | **78 %** | **76.5 %** | **+8.2** (+6.1 to +10.5) |
| ... the same with `--patches`: from what is published alone (WS) | 68 % | 79 % | 79 % | 75.4 % | +7.1 (+5.0 to +9.5) |
| **the same as WK, with the team's fibre strips beside our patches (WKF)** | **71 %** | **84 %** | **78 %** | **77.8 %** | **+9.6** (+7.5 to +11.9) |
| **the same as WKF, with the patches that OneSheet's program grew and checked as well (WKA)** | **73 %** | **84 %** | **80 %** | **79.0 %** | **+10.7** (+8.6 to +13.1) |
| **`sheetvote spiral --model-votes`: our patches, windings counted with votes of the team's model (CMV)** | **63 %** | **80 %** | **78 %** | **73.5 %** | **+5.3** (+3.2 to +7.4) |
| `sheetvote spiral`: the same without the votes, no graphics card (CM4) | 62 % | 78 % | 74 % | 71.3 % | +3.0 (+1.2 to +5.0) |
| our patches, windings counted on the team's tracks, whole (SOX) | 67 % | 81 % | 72 % | 73.3 % | +5.1 (+1.9 to +7.8) |
| ... cut where the count changes (SOCRX) | 69 % | 82 % | 68 % | 72.7 % | +4.4 (+0.7 to +8.8) |
| ... cut and mended (SOM) | 69 % | 81 % | 71 % | 73.8 % | +5.5 (+2.6 to +8.4) |
| sheetwalk's own patches, its own numbers (WW) | 62 % | 78 % | 76 % | 72.2 % | +3.9 (+1.4 to +6.5) |
| patches checked by people, sheetwalk's numbers (VW) | 66 % | 79 % | 80 % | 75.1 % | +6.9 (+4.8 to +9.0) |
| patches checked by people (V) | 57 % | 74 % | 75 % | 68.3 % | |
| fibre strips of the team's networks (FS) | 53 % | 63 % | 65 % | 60.5 % | -7.7 (-11.3 to -4.2) |
| winding inference alone (A) | 31 % | 28 % | 40 % | 33.0 % | -35.3 (-39.8 to -29.6) |

In brackets the 95 % interval. What stands behind the means:

- **Window by window** the input with sheetwalk's numbers is +14.0 (+9.4 to +18.7), +7.3 (+3.5 to +11.5) and +3.3 (+1.1 to +6.2) points ahead of the checked patches, with our published patches +11.3 (+6.5 to +16.3), +5.9 (+2.2 to +9.7) and +4.2 (+1.9 to +7.2). The [plan](SPIRAL_PLAN.md) named both inputs and all three windows before the first of them was fitted. But sheetwalk's weights [were chosen](https://github.com/musicowololo-source/sheetwalk/blob/4cabdeae7466ac54f4e6006963312a2b8b83cc1e/docs/how_right.md#is-the-number-right) on slices 8,448 to 11,520 of this scroll. That takes in the window at z 9900 and half of the one at z 8000, but not z 13400. The command with votes is +6.3 (+2.3 to +10.3), +6.5 (+2.6 to +10.6) and +3.0 (+0.6 to +6.0) points ahead. z 9900 picked how patches are cut and kept, and the votes were first tried at z 8000, because the count had failed there. The window at z 13400 had no say in how patches are cut, kept or told, nor in the weight of the votes. It had one in whether the votes come into the command: they had to help over all three windows, and that rule stood in the [plan](SPIRAL_PLAN.md) before the other two were fitted.
- **Without the winding marks** the lead is smaller. These marks helped us to choose what the fit is told. By the arcs and the fibres alone the input with sheetwalk's numbers is 6.1 points ahead (+3.7 to +8.5): 11.6 and 8.2 in the first two windows, but 1.6 behind at z 8000 (-3.6 to +0.9). From published files alone it is 4.4 ahead (+2.0 to +6.9), and 1.7 behind at z 8000 (-3.6 to +0.6). The command with votes is 3.3 points ahead (+1.1 to +5.7): 5.8 and 7.0 in the first two windows, but 2.9 behind at z 8000 (-4.9 to -0.4). Without the votes it is +1.8 (-0.3 to +4.0), for SOX +3.1 (-1.1 to +6.4), SOCRX +1.3 (-3.8 to +7.3), SOM +3.3 (-0.7 to +6.9).
- **OneSheet was the first** to show that unchecked patches can beat checked ones, by 6.4 points over the same windows (4.2 to 8.6), with patches grown from the team's surface tracks. Its patches reach 74.5 in the mean by its own run, more than ours with our own count. With sheetwalk's numbers they [stay at 74.5](https://github.com/praysimanjuntak/onesheet/blob/f657d0e37c21/docs/unwrapping.md#finished-windings-instead-of-a-count), so its own count was as good for them, where ours gain by the exchange; with the team's strips round the scroll beside them they reach 75.8, its best. It has also given the checked patches a count: then they reach 74.7. So the lead over checked patches is a lead of counted windings, and in its test it is gone when both are counted.
- **One fit each.** The intervals cover which marks people happened to draw, not the luck of a single fit. Two inputs were fitted twice, both at z 9900: V gave 57.3 and 55.9 %, S 53.0 and 53.9 %.
- **SOX, SOCRX and SOM** need the team's surface tracks, which exist for 9 of the 13 prize scrolls. They were made after we had seen the window at z 8000 fail. There one place goes wrong: two sheets that lie 90 voxels apart carry the same number, and 43 of the 61 points on one long arc land on the wrong winding (SOCRX). Whole patches carry most of that arc through (SOX, 53 of 61), and the count on our own tracks does not make the mistake (CM4 54, CMV 56).

![One hidden arc of people's marks at z 8000 to 9000, the scan cut along it, and the windings of four fits](spiral_fail.jpg)

*That arc. The scan is cut along it over its whole length, 970 slices; up is towards the middle of the scroll. Dots: the 61 points that people set on this sheet, green on the winding that holds most of them, orange off it. Thick: that winding. Thin: the other windings of the same fit. In the middle of the picture the sheet runs through an empty space, so nothing beside it says how many windings are missing. With the team's tracks the count takes it for the next sheet inwards, and between the two the winding leaves the papyrus. By the score 61, 18, 54 and 56 of the 61 points are right.*

**The team's fibres and winding model.** The prize page asks for this comparison. The winding inference is in every fit of this scroll; alone (A) it reaches 33 %. The fibres that people followed by hand do not help it in the first window, where 52 of them run (F, 28.3 %, without them 30.9, -2.6 points, -6.9 to +1.7). The strips that the team's networks laid along fibres by themselves, 35,498 to 40,541 in a window, bring it to 60.5 % (FS). The command is 13.0 points ahead of that (+9.8 to +16.2), and by the arcs and fibres alone 4.7 (+0.9 to +9.0). On the fibres alone the strips are ahead of everything: 48, 57 and 58 %, with `--model-votes` 38, 49 and 47. So the two were put together (WKF): the strips cut where sheetwalk's windings change, those that run up the scroll moved 4 voxels inwards, and the largest of them laid beside the patches of WK until they are half of what the fitter draws. The [plan](SPIRAL_PLAN.md) named this arm and its rule before the first of the three fits ran, and by that rule it is better than WK: 1.4 points (+0.3 to +2.5), +0.6, +3.1 and +0.5 in the three windows. The gain is on the fibres, where it is now 46, 58 and 52 % in place of 41, 51 and 49. By the arcs and the winding marks alone nothing changes (-0.5, -2.1 to +1.2). OneSheet [found the same](https://github.com/praysimanjuntak/onesheet/blob/f657d0e37c21/docs/unwrapping.md#finished-windings-instead-of-a-count) on the same day with its own patches, sheetwalk's numbers and only the strips that run round the scroll: 75.8 in place of 74.5. The team has published such strips for none of the 13 prize scrolls yet.

**Everything together (WKA).** Last, the patches that OneSheet's program grew and checked in the same windows (13,874, 13,957 and 13,931) were cut where sheetwalk's windings change, like ours, and laid beside the patches and strips of WKF, and the numbers were told anew over our pieces and OneSheet's. That gives 79.0 % in the mean, the highest we know of. Against WK it is 2.5 points (+1.4 to +3.6), against WKF +1.8, +0.1 and +1.6 in the three windows and +1.1 in the mean (-0.0 to +2.2). The [plan](SPIRAL_PLAN.md) had asked for an interval that lies above zero as a whole. This one begins at zero, so by that rule WKA is not better than WKF. The three inputs [can be loaded as they were fitted](https://github.com/samvsnvsn/sheetvote/releases/tag/spiral-v1): `PHercParis4_everything_z*.zip`.

The team's newer [winding surface model](https://huggingface.co/scrollprize/winding_surface_model_v3) is what votes in our count. In about 1,100 random cubes of 192 voxels, a fifth of the window, it numbers the sheets, also across a gap where our tracks see no neighbour. Every pair of track pieces with a clear number in a cube votes for the windings between them, with a quarter of the weight of two tracks that cross. A graphics card needs half an hour for it.

**Next to sheetstack.** [sheetstack](https://github.com/brilliantnodes/sheetstack) 1.1 by Brilliant Nodes (27 December 2026) unrolls whole scrolls without a fit, and publishes inputs for the spiral fit of 22 scrolls as well. Two of them cover windows that are fitted here, so we gave them to the same fitter, with the settings of all other fits (SS).

| | sheetstack's input | our patches, our count | our patches, sheetwalk's numbers |
|---|---|---|---|
| Paris 4, z 13400: hidden points on the right winding | 75.8 % | 80.1 % (CMV) | **80.8 %** |
| ... ahead of sheetstack's input by | | +4.3 (+0.4 to +10.7) | +5.0 (+1.3 to +10.9) |
| PHerc. 800, z 11000: ATLAS-15k on one winding | 85.2 % | 85.9 % (without votes) | **87.8 %** |
| ... ahead of sheetstack's input by | | +0.7 (-1.4 to +2.9) | +2.6 (+0.1 to +5.4) |
| ... ATLAS-30K on one winding | 68 % | 80 % | 81 % |
| ... KOLLEMA, right pairs: near / far / sheets that touch | 90 / 89 / 86 % | 94 / 93 / 92 % | 92 / 90 / 96 % |

Between sheetstack's input and the patches that people checked no difference can be shown on Paris 4 (+2.3, -4.6 to +7.6), nor between it and our command without votes (+2.5, -3.7 to +10.7). Its patches are fewer than ours and more exact ([table](BENCHMARK.md#patches-for-prize-scrolls-next-to-onesheet-and-sheetstack)); 2,905 of its 2,936 reach into the window of PHerc. 800 with 30 vertices or more.

### Next to sheetwalk, and with it

[sheetwalk](https://github.com/musicowololo-source/sheetwalk) (24 December 2026) publishes every winding of 21 whole scrolls, all 13 prize scrolls among them: minimum cuts through the same surface prediction, numbered over the whole height, without a fit. (It publishes inputs for a spiral fit too; the row WW above is made from them.) No fit of ours covers a whole scroll, so here its finished windings stand beside ours where both exist, by one rule for all: how much of the area of patches that somebody else traced lies on one winding, within 6 voxels of it, and how much of what is met at all lies on a wrong one.

| window | ATLAS-15k: our fit, our count | our fit, sheetwalk's numbers | sheetwalk | ATLAS-30K: our fit, our count | our fit, sheetwalk's numbers | sheetwalk | KOLLEMA: our fit, our count | sheetwalk |
|---|---|---|---|---|---|---|---|---|
| PHerc. 1447, z 2500 |  |  |  | 95 % / 0.6 % | 96 % / 1.0 % | 95 % / 0.9 % | 98 / 98 / 98 | 99 / 99 / 98 |
| PHerc. 1447, z 4000 | 86 % / 2.1 % | 89 % / 2.0 % | 97 % / 2.0 % | 96 % / 0.8 % | 97 % / 0.7 % | 98 % / 0.7 % | 98 / 98 / 98 | 99 / 99 / 98 |
| PHerc. 1447, z 5500 | 91 % / 3.8 % | 94 % / 3.6 % | 94 % / 3.9 % | 95 % / 2.2 % | 96 % / 2.3 % | 96 % / 1.8 % | 98 / 98 / 96 | 97 / 97 / 97 |
| PHerc. 1447, z 7000 | 82 % / 4.3 % | 86 % / 6.9 % | 89 % / 6.9 % | 89 % / 3.1 % | 91 % / 3.5 % | 90 % / 2.1 % | 97 / 97 / 96 | 96 / 96 / 96 |
| PHerc. 1447, z 8500 | 93 % / 2.6 % | 92 % / 3.6 % | 93 % / 4.2 % | 92 % / 4.3 % | 93 % / 4.4 % | 93 % / 4.8 % | 96 / 95 / 96 | 96 / 96 / 95 |
| PHerc. 1447, z 10000 | 93 % / 2.4 % | 93 % / 2.8 % | 95 % / 2.7 % | 94 % / 1.5 % | 93 % / 2.9 % | 91 % / 2.1 % | 97 / 96 / 95 | 97 / 97 / 97 |
| PHerc. 1447, z 11500 | 88 % / 3.7 % | 92 % / 3.5 % | 95 % / 3.2 % | 97 % / 0.9 % | 97 % / 0.9 % | 97 % / 0.9 % | 99 / 99 / 98 | 99 / 98 / 98 |
| PHerc. 1447, z 13000 | 86 % / 3.6 % | 90 % / 4.8 % | 93 % / 3.7 % | 95 % / 1.6 % | 96 % / 2.0 % | 93 % / 1.4 % | 97 / 96 / 97 | 97 / 96 / 96 |
| PHerc. 800, z 11000 | 88 % / 3.7 % | 89 % / 5.0 % | 91 % / 5.4 % | 80 % / 7.2 % | 81 % / 9.7 % | 85 % / 9.5 % | 95 / 94 / 94 | 93 / 91 / 94 |
| PHerc. 125, z 8000 |  | 66 % / 15.3 % | 84 % / 10.7 % |  | 82 % / 7.2 % | 85 % / 6.8 % |  |  |
| PHerc. 358, z 3500 |  | 84 % / 7.8 % | 89 % / 6.4 % |  | 86 % / 8.6 % | 90 % / 7.0 % |  |  |
| PHerc. 813, z 6000 |  | 49 % / 20.7 % | 71 % / 10.1 % |  | 70 % / 4.9 % | 86 % / 2.6 % |  |  |
| PHerc. 826, z 6000 |  | 60 % / 17.3 % | 76 % / 16.8 % |  |  |  |  |  |
| PHerc. 1203, z 6000 |  | 78 % / 12.9 % | 85 % / 10.9 % |  | 95 % / 2.7 % | 97 % / 1.7 % |  |  |
| PHerc. 1218, z 11000 |  | 63 % / 14.8 % | 77 % / 13.1 % |  | 80 % / 10.7 % | 82 % / 7.7 % |  |  |
| PHerc. 1545, z 8000 |  | 75 % / 12.3 % | 83 % / 9.5 % |  | 78 % / 6.1 % | 81 % / 6.2 % |  |  |
| **all windows with a count of our own** | **88 % / 3.4 %** |  | **93 % / 4.4 %** | **88 % / 3.9 %** |  | **90 % / 4.9 %** | | |
| **all windows with sheetwalk's numbers in our fit** |  | **84 % / 6.7 %** | **89 % / 6.2 %** |  | **88 % / 5.4 %** | **90 % / 5.1 %** | | |

*Cells: share of the area that lies within 6 voxels of one winding / share of what is met at all that lies on another winding than the rest of its patch ([bench/windings_judge.py](../bench/windings_judge.py)). KOLLEMA: right pairs on one sheet inside a crop / over two crops / on sheets that touch, in %. All measured on the finished surfaces.*

**The numbers are right about equally often, except in the broken PHerc. 813: there a fifth of what our fit meets has a wrong number, against a tenth in sheetwalk's windings. And sheetwalk's windings lie on the papyrus more often than ours:** they follow the prediction voxel by voxel, a fit is smooth. 5 to 38 % of the ATLAS-15k area has no winding of our fits within 6 voxels, 1 to 21 % none of sheetwalk's. Whoever wants a finished flat scroll today finds more there, and for PHerc. 1447 more still in the next table. On Paris 4 the [second judge](#the-finished-surfaces-by-a-second-judge) finds no clear winner between its finished windings and our fits.

On 27 December Forrest published [unrollings of PHerc. 211, 358 and 1447](https://dl.ash2txt.org/community-uploads/forrest/volcomp/) (max-unroll-20261227-vctomo): one numbered surface through the whole scroll, solved from the votes of the team's winding surface model v3, without a fit. The same judge, on its points of grade 2 and 3, moved from the new reconstruction to the scan of 2025 with [HARMOS](https://github.com/AndreasHad04/vctomo-align):

| | max-unroll | sheetwalk | our fits |
|---|---|---|---|
| PHerc. 1447, the seven windows with ATLAS-15k | **98 % / 1.3 %** | 94 % / 3.8 % | 89 % / 3.3 % |
| PHerc. 1447, all eight windows, ATLAS-30K | **99 % / 0.2 %** | 95 % / 1.6 % | 94 % / 1.6 % |
| PHerc. 358, z 3500, ATLAS-15k | 78 % / 3.9 % | **89 % / 6.4 %** | 84 % / 7.8 % |
| PHerc. 358, z 3500, ATLAS-30K | **94 % / 1.2 %** | 90 % / 7.0 % | 86 % / 8.6 % |

*Our fits: with our own count in PHerc. 1447, with sheetwalk's numbers in PHerc. 358.* Where the model sees the sheets, its votes alone give a better surface than these fits. Whether its numbers would make a better input for the fit we have not tried.

So we asked whether the two can help each other. By the marks of people sheetwalk counts better from sheet to sheet, and our tracks follow one sheet better: pairs of marks across the sheets are right in 93 / 99 / 97 % (z 9900 / 13400 / 8000) in sheetwalk's windings and in 82 / 100 / 86 % in our count, places on one sheet in 95 / 99 / 100 and in 99 / 100 / 100 %. So its windings took the place of our count. They cut our patches, and they tell the fit the numbers. Nothing else was changed.

| | z 9900 | z 13400 | z 8000 | mean |
|---|---|---|---|---|
| **our patches, sheetwalk's numbers (WK, `--windings`)** | **71 %** | **81 %** | **78 %** | **76.5 %** |
| our published patches, sheetwalk's numbers (WS, `--patches --windings`) | 68 % | 79 % | 79 % | 75.4 % |
| sheetwalk's own patches, sheetwalk's numbers (WW) | 62 % | 78 % | 76 % | 72.2 % |
| patches checked by people, sheetwalk's numbers (VW) | 66 % | 79 % | 80 % | 75.1 % |
| our patches, our count (CM4) | 62 % | 78 % | 74 % | 71.3 % |
| our patches, our count with votes of the winding model (CMV) | 63 % | 80 % | 78 % | 73.5 % |

That is 5.2 points more than with our own count (+2.9 to +7.5), and 2.9 more than with the votes (+1.2 to +4.7).

**Do the numbers do it all?** For WW the fitter got sheetwalk's own published patches, about 1,000 in a window, with the same numbers. We had written down before these fits ([plan](SPIRAL_PLAN.md), 11:48) that our patches add something if the whole interval of WK minus WW lies above zero. It does: +4.3 points (+2.8 to +6.0). By window it is +8.5, +2.9 and +1.5; the last one is not certain by itself (-0.6 to +4.1). WW is 3.9 points ahead of the checked patches (+1.4 to +6.5), and that lead lies in the marks that count windings. By arcs and fibres alone it is level with them (−0.1, −2.8 to +2.7), where ours are 6.1 ahead (+3.7 to +8.5). So the numbers put the windings in order, and it is the patches that hold a winding on its sheet. The two sets differ in how they were made and in how many they are: about 1,000 against 11,300 to 12,500, which lie several deep. With our published patches, 2,300 to 2,600 in a window, it is still +3.2 (+1.6 to +5.0).

**And patches that people checked, with the same numbers?** In V they are told no windings, so the lead over V holds two things: other patches, and numbers. For VW the checked patches got what ours get: cut and numbered by sheetwalk's windings, and told to the fit through 30,000 rays. That is 6.9 points better than without the numbers (+4.8 to +9.0). WK minus VW is +1.3 points (-0.5 to +3.2), by window +4.5, +1.8 and -2.2 (-4.2 to -0.0): in the last one the checked patches are ahead. By arcs and fibres alone it is +3.3 (+0.9 to +5.7). Its lower end lies above -3: as patches ours are as good as those that people checked. Most of the lead over V comes from the numbers. The rule was in the [plan](SPIRAL_PLAN.md) (14:22) before these fits.

In PHerc. 800 it is 87.8 % of the ATLAS-15k area on one winding with sheetwalk's numbers and 85.9 % with ours (+1.9, +0.3 to +3.4). The two other judges do not see that gain: by ATLAS-30K it is 81 against 80 %, by KOLLEMA 92 / 90 / 96 against 94 / 93 / 92 % right pairs (near / far / on sheets that touch).

### Pictures

![The fit without patches, with checked patches and with ours, in one slice](spiral_fit.png)

*Slice 10343. Blue: the windings of the fit. Dots: points on arcs that people drew along the sheets and no fit has seen, green on the right winding, orange on a wrong one. OneSheet's program picks the place by rule: where these arcs lie densest in the slice.*

![The same winding laid flat in the three fits](spiral_surface.jpg)

*The surface itself at that place: the winding through the middle of the longest of these arcs, laid flat, 29 x 9 mm of plain CT (also by the rule of OneSheet's program). Black are the gaps between the sheets; where many thin lines run side by side the surface cuts through a stack of sheets. 59, 56 and 66 % of the three pieces lie on papyrus. That is a hard place. Over the whole window the surfaces of V and SOCL lie on papyrus equally often (65.0 and 65.5 %); there the difference is that ours is smoother (2.8 against 3.8 voxels away from a smoothed copy of itself, both numbers by OneSheet's `surface_quality.py`).*

### Where two windows meet

The eight windows of PHerc. 1447 lie one above the other, slices 2,500 to 14,500. Each was fitted with a count of its own and knows nothing of its neighbours. One sheet may have another number in the next window, but the difference has to be the same everywhere, or the two cannot be laid together. ATLAS-15k and ATLAS-30K have patches that cross the borders, 25 slices or more to both sides. This is how many keep their number, when every border may have one shift of its own (the most frequent difference counts as the right one):

| border | patches that cross it | a count of its own in every window | one count, sheetwalk's | in sheetwalk's windings |
|---|---|---|---|---|
| z 4000 | 103 | 89 % | **100 % of 103** | 100 % |
| z 5500 | 102 | 66 % | **98 % of 102** | 97 % |
| z 7000 | 131 | 37 % | **95 % of 131** | 99 % |
| z 8500 | 29 | 55 % | **88 % of 34** | 97 % |
| z 10000 | 46 | 76 % | **96 % of 47** | 96 % |
| z 11500 | 118 | 31 % | **92 % of 119** | 98 % |
| z 13000 | 123 | 74 % | **100 % of 123** | 100 % |
| **all** | **652** | **59 %** | **97 % of 659** | **98 %** |

*Of sheetwalk's windings a few more patches can be asked, 660 in all.*

At z 4000, 5500, 10000 and 13000 nearly all of the others are one winding off: one of the two counts has passed over a sheet somewhere. At z 8500 and 11500 the difference depends on the side of the scroll. Between windings 55 and 89 the two fits at z 8500 differ by two or three on one side and by nine or ten on the other, at z 11500 by six or seven one way and by six the other way. By the patches inside a window these fits look as good as the rest (88 to 93 %).

**One count for both sides mends the join.** We announced the test before it ran ([plan](SPIRAL_PLAN.md), 11:13): the windows z 5500 and z 7000 once more, the same tracings, now cut and numbered by sheetwalk's windings, and each window fitted by itself as before. The join counts as mended if at least 90 % of the patches keep their number and neither window loses more than three points.

| | patches that keep their number at z 7000 | window z 5500 | window z 7000 |
|---|---|---|---|
| two counts of our own | 49 of 131 (37 %) | 90.1 % | 82.8 % |
| **one count, sheetwalk's** | **125 of 131 (95 %)** | **90.3 %** | **85.4 %** |

*The last two columns: share of the area of ATLAS-15k on one winding. The middle line was put right in the same step, so a part of the gain at z 7000 may be its. It does not mend a join by itself: at z 10000 both fits of the table above have the better line, and 76 % keep their number.*

![Four windings in the middle slice of eight windows](pherc1447_slices.png)

*Windings 68, 62, 56 and 50 in the middle slice of each of the eight windows.*

**The strip.** The flat papyrus at the top of the [README](../README.md) is made of these eight fits with one count. In the slice that two windows share, every column goes on in the nearest sheet of the next window; nothing else joins them, and no patch of other people had a part in it. 659 of these patches cross a border, and 634 of them run on in the same column of the strip, within 1 cm.


### What it took, step by step

At z 9900, where the method was made:

- Our patches as they are published, every place once (S): 53 %.
- All confirmed pieces, several deep (SO): 59 %.
- The windings counted, patches that do not agree with the count left out (SOL): 64 %. In the window at z 8000 this costs more than it brings, because it leaves holes.
- The patches cut where the count changes instead of left out (SOCL): 68 %. `sheetvote spiral` does this too, and it lets the pieces keep their rims (SOCR), which changes nothing measurable here.
- All cut pieces stay in the fit, and only those that agree with the count are told their winding (SOCRK): 69 %. That was the best of the four variants with counted windings, so by the plan it went on to the other windows and scrolls.
- Nothing is told across a place where the count contradicts itself (SOCRX): 69 % again, half a point more at z 13400, and 1.4 points more at z 8000, the window it was made for.
- Where at least two neighbouring sheets are cut at the same place, the count has slipped and not the patches, so these pieces are put together again (SOM): 69 %. Its lead over the other two is within chance (+0.4 over SOX, -0.5 to +1.6; +1.1 over SOCRX, -3.4 to +3.8).
- Our own tracks instead of the team's (CM4), so that it works for every scroll: 62 %. That costs 1.4 points over the three windows (-5.2 to +1.7), most of it here.
- The votes of the team's winding model in that count (CMV): 63 % here, but +4.1 points at z 8000, where the count is weakest (+1.7 to +7.1).

<!-- results -->
### PHerc. Paris 4

Share of the hidden points that lie on the right winding, in %: the mean of the three kinds, below it arcs / fibres / marks. Where a fit was run with more than one seed the cell holds the mean and says how many.

| input | patches in the three windows | z 9900 | z 13400 | z 8000 | mean |
|---|---|---|---|---|---|
| **A**: no patches | none | 30.9<br><sub>33 / 16 / 44</sub> | 28.4<br><sub>29 / 26 / 31</sub> | 39.6<br><sub>53 / 29 / 36</sub> | 33.0 |
| **F**: 136 fibres traced by hand | 52, 66, 33 fibres | 28.3<br><sub>29 / 14 / 42</sub> | not run | not run |  |
| **FS**: the team's automatic fibre strips | 40,541 / 36,735 / 35,498 | 53.3<br><sub>54 / 48 / 58</sub> | 62.8<br><sub>81 / 57 / 51</sub> | 65.5<br><sub>80 / 58 / 59</sub> | 60.5 |
| **V**: patches checked by people | 9,424 / 14,775 / 12,246 | 56.6<br><sub>74 / 29 / 66</sub> (2 seeds) | 73.5<br><sub>88 / 44 / 88</sub> | 74.6<br><sub>99 / 49 / 75</sub> | 68.3 |
| **S**: ours without repeats | 1,780 / 2,044 / 1,791 | 53.4<br><sub>72 / 29 / 59</sub> (2 seeds) | 72.4<br><sub>93 / 43 / 82</sub> | 67.8<br><sub>93 / 43 / 68</sub> | 64.6 |
| **SL**: ... with counted windings | 702 / 1,013 / 767 | 58.4<br><sub>67 / 33 / 75</sub> | not run | not run |  |
| **SO**: ours, several deep | 8,494 / 9,674 / 8,816 | 59.4<br><sub>76 / 37 / 66</sub> | 70.5<br><sub>89 / 45 / 78</sub> | 72.7<br><sub>94 / 50 / 74</sub> | 67.5 |
| **SOL**: ... with counted windings | 3,221 / 4,370 / 3,503 | 63.7<br><sub>75 / 37 / 80</sub> | 75.6<br><sub>93 / 49 / 85</sub> | 69.1<br><sub>79 / 46 / 82</sub> | 69.5 |
| **SOCL**: ... cut where the count changes | 6,236 / 7,504 / 6,065 | 68.1<br><sub>84 / 40 / 81</sub> | 81.3<br><sub>98 / 50 / 95</sub> | not run |  |
| **SOCR**: ... and with their rims | 6,236 / 7,504 / 6,065 | 67.6<br><sub>84 / 39 / 80</sub> | not run | not run |  |
| **SOCRK**: SOCR, but all pieces stay, windings told where the count agrees | 11,037 / 11,863 / 11,257 | 68.9<br><sub>84 / 39 / 83</sub> | 81.0<br><sub>99 / 51 / 94</sub> | 66.4<br><sub>69 / 48 / 82</sub> | 72.1 |
| **SOCRX**: SOCRK, but nothing is told across a place where the count contradicts itself | 11,037 / 11,863 / 11,257 | 68.6<br><sub>83 / 39 / 83</sub> | 81.5<br><sub>99 / 50 / 96</sub> | 67.9<br><sub>73 / 48 / 83</sub> | 72.7 |
| **SOM**: SOCRX, but put together again where neighbouring sheets are cut at the same place | 10,133 / 11,524 / 10,606 | 69.4<br><sub>84 / 40 / 84</sub> | 80.8<br><sub>98 / 51 / 94</sub> | 71.0<br><sub>83 / 48 / 82</sub> | 73.8 |
| **SOX**: SO, windings told as in SOCRX | 8,494 / 9,674 / 8,816 | 67.2<br><sub>83 / 39 / 80</sub> | 80.9<br><sub>98 / 50 / 95</sub> | 71.8<br><sub>85 / 48 / 82</sub> | 73.3 |
| **SK**: S, windings told where the count agrees | 1,780 / 2,044 / 1,791 | 62.7<br><sub>75 / 36 / 78</sub> | not run | not run |  |
| **SOK**: SO, windings told where the count agrees | 8,494 / 9,674 / 8,816 | 67.2<br><sub>82 / 39 / 80</sub> | not run | not run |  |
| **SOCRW**: SOCRX, but nothing is told across a place where number and distance disagree | 11,037 / 11,863 / 11,257 | not run | not run | 66.1<br><sub>70 / 47 / 81</sub> |  |
| **SOCRV**: SOCRX, but nothing is told across a place with room for one more winding | 11,037 / 11,863 / 11,257 | not run | not run | 68.1<br><sub>73 / 48 / 83</sub> |  |
| **CM4**: what `sheetvote spiral` writes, without a graphics card | 9,249 / 10,804 / 9,573 | 62.1<br><sub>76 / 37 / 72</sub> | 78.3<br><sub>92 / 48 / 95</sub> | 73.5<br><sub>95 / 47 / 79</sub> | 71.3 |
| **CM5**: CM4, windings told as in SOCRW | 9,249 / – / – | 62.5<br><sub>75 / 35 / 77</sub> | not run | not run |  |
| **CM6**: CM4, windings told as in SOCRV | 9,249 / – / – | 61.9<br><sub>76 / 37 / 73</sub> | not run | not run |  |
| **UL**: OneSheet's and ours together, all cut and linked | 19,929 / 21,216 / 19,655 | 70.6<br><sub>88 / 40 / 84</sub> | 81.3<br><sub>99 / 52 / 94</sub> | not run |  |
| **SS**: the spiral input that [sheetstack](https://github.com/brilliantnodes/sheetstack) 1.1 publishes | – / 1,794 / – | not run | 75.8<br><sub>88 / 47 / 92</sub> | not run |  |
| **CMV**: what it writes with `--model-votes`: the team's winding model has a say in the count | 9,278 / 10,865 / 9,634 | 62.8<br><sub>77 / 38 / 73</sub> | 80.1<br><sub>97 / 49 / 94</sub> | 77.6<br><sub>96 / 47 / 90</sub> | 73.5 |
| **WK**: our patches, cut and told by the finished windings of [sheetwalk](https://github.com/musicowololo-source/sheetwalk) in place of a count | 11,318 / 12,533 / 11,355 | 70.6<br><sub>86 / 41 / 85</sub> | 80.8<br><sub>97 / 51 / 94</sub> | 78.0<br><sub>96 / 49 / 88</sub> | 76.5 |
| **WS**: our published patches and sheetwalk's published windings (`--patches`, `--windings`) | 2,397 / 2,609 / 2,344 | 67.9<br><sub>81 / 39 / 84</sub> | 79.4<br><sub>97 / 49 / 92</sub> | 78.9<br><sub>97 / 48 / 91</sub> | 75.4 |
| **WW**: sheetwalk's own published patches, told by the same windings in the same way as WK | 936 / 1,051 / 1,018 | 62.1<br><sub>74 / 31 / 82</sub> | 78.0<br><sub>95 / 46 / 93</sub> | 76.5<br><sub>95 / 44 / 90</sub> | 72.2 |
| **VW**: V, cut and told by the same windings in the same way as WK | 9,321 / 14,926 / 12,513 | 66.0<br><sub>71 / 40 / 87</sub> | 79.1<br><sub>90 / 52 / 95</sub> | 80.2<br><sub>99 / 49 / 92</sub> | 75.1 |
| **WKF**: WK and the team's automatic fibre strips together | 23,283 / 27,066 / 24,319 | 71.2<br><sub>83 / 46 / 84</sub> | 83.9<br><sub>99 / 58 / 95</sub> | 78.4<br><sub>93 / 52 / 90</sub> | 77.8 |
| **WKA**: WKF and the patches that OneSheet grew and checked, all told by sheetwalk's windings | 39,035 / 42,577 / 40,100 | 73.0<br><sub>86 / 46 / 86</sub> | 84.0<br><sub>98 / 58 / 96</sub> | 80.0<br><sub>96 / 52 / 91</sub> | 79.0 |
| **WR**: WK, with sheetwalk's rays in the place of the team's winding inference | 11,318 / 12,533 / 11,355 | 70.5<br><sub>85 / 41 / 86</sub> | 81.9<br><sub>97 / 53 / 96</sub> | 78.2<br><sub>96 / 49 / 89</sub> | 76.9 |
| **WJ**: only what sheetwalk and [vesuvius-wraps](https://github.com/axquiles/vesuvius-wraps) agree on, in patches, told windings and rays | 13,415 / 14,613 / 13,327 | 62.8<br><sub>76 / 33 / 80</sub> | not run | not run |  |
| *published by OneSheet: no patches* | | 28.5 | 29.2 | 41.7 | 33.1 |
| *published by OneSheet: patches checked by people* | | 55.5<br><sub>73 / 29 / 64</sub> | 73.9<br><sub>88 / 44 / 89</sub> | 74.8<br><sub>99 / 49 / 76</sub> | 68.1 |
| *published by OneSheet: ... with counted windings* | | 66.7<br><sub>76 / 40 / 84</sub> | 77.6<br><sub>87 / 54 / 92</sub> | 79.9<br><sub>100 / 48 / 92</sub> | 74.7 |
| *published by OneSheet: OneSheet's grown patches* | | 56.8<br><sub>72 / 25 / 74</sub> | 70.5<br><sub>94 / 44 / 73</sub> | 70.2<br><sub>96 / 41 / 73</sub> | 65.8 |
| *published by OneSheet: ... checked and with counted windings* | | 65.7<br><sub>81 / 36 / 80</sub> | 79.7<br><sub>93 / 53 / 93</sub> | 78.0<br><sub>99 / 47 / 88</sub> | 74.5 |
| *published by OneSheet: ... checked and numbered by sheetwalk* | | 66.0<br><sub>77 / 36 / 85</sub> | 78.9<br><sub>92 / 51 / 94</sub> | 78.7<br><sub>98 / 49 / 89</sub> | 74.5 |
| *published by OneSheet: ... the same and the team's strips round the scroll* | | 67.8<br><sub>78 / 39 / 87</sub> | 81.2<br><sub>96 / 54 / 94</sub> | 78.3<br><sub>97 / 50 / 88</sub> | 75.8 |

The main differences, over the windows that both have, with the 95 % interval when whole marks are drawn again (computed with OneSheet's own `fit_pooled.py`; [all of them](SPIRAL_PLAN.md#all-differences)):

| | points | 95 % interval | windows |
|---|---|---|---|
| SOX against V | +5.1 | +1.9 to +7.8 | 3 |
| SOCRX against V | +4.4 | +0.7 to +8.8 | 3 |
| SOM against V | +5.5 | +2.6 to +8.4 | 3 |
| SOX against SOCRX | +0.6 | -4.3 to +3.8 | 3 |
| SOM against SOCRX | +1.1 | -3.4 to +3.8 | 3 |
| SOM against SOX | +0.4 | -0.5 to +1.6 | 3 |
| SOCRX against A | +39.7 | +35.7 to +44.1 | 3 |
| SOCRX against FS | +12.1 | +8.3 to +16.9 | 3 |
| SOCRX against F | +40.3 | +35.3 to +44.9 | 1 |
| CM4 against V | +3.0 | +1.2 to +5.0 | 3 |
| CM5 against V | +5.9 | +1.5 to +10.8 | 1 |
| CM6 against V | +5.3 | +1.1 to +9.4 | 1 |
| CM4 against FS | +10.7 | +7.0 to +14.6 | 3 |
| CM4 against SOCRX | -1.4 | -5.2 to +1.7 | 3 |
| CMV against CM4 | +2.2 | +0.6 to +4.0 | 3 |
| CMV against V | +5.3 | +3.2 to +7.4 | 3 |
| CMV against FS | +13.0 | +9.8 to +16.2 | 3 |
| WK against V | +8.2 | +6.1 to +10.5 | 3 |
| WK against CM4 | +5.2 | +2.9 to +7.5 | 3 |
| WK against CMV | +2.9 | +1.2 to +4.7 | 3 |
| WK against FS | +15.9 | +13.2 to +18.9 | 3 |
| WS against V | +7.1 | +5.0 to +9.5 | 3 |
| WS against WK | -1.1 | -2.2 to -0.0 | 3 |
| WS against S | +10.8 | +8.7 to +13.2 | 3 |
| WK against WW | +4.3 | +2.8 to +6.0 | 3 |
| WW against V | +3.9 | +1.4 to +6.5 | 3 |
| WK against VW | +1.3 | -0.5 to +3.2 | 3 |
| VW against V | +6.9 | +4.8 to +9.0 | 3 |
| VW against WW | +2.9 | +0.7 to +5.2 | 3 |
| WKF against WK | +1.4 | +0.3 to +2.5 | 3 |
| WKF against V | +9.6 | +7.5 to +11.9 | 3 |
| WKF against FS | +17.3 | +14.4 to +20.5 | 3 |
| WKA against WKF | +1.1 | -0.0 to +2.2 | 3 |
| WKA against WK | +2.5 | +1.4 to +3.6 | 3 |
| WKA against V | +10.7 | +8.6 to +13.1 | 3 |
| WR against WK | +0.4 | -0.3 to +1.2 | 3 |
| WJ against WK | -7.8 | -10.5 to -4.9 | 1 |
| WJ against WR | -7.7 | -10.9 to -4.8 | 1 |
| WR against V | +8.6 | +6.4 to +11.0 | 3 |
| WJ against V | +6.2 | +2.3 to +10.1 | 1 |
| SOCRX against SS | +5.8 | +1.6 to +12.8 | 1 |
| CM4 against SS | +2.5 | -3.7 to +10.7 | 1 |
| SS against V | +2.3 | -4.6 to +7.6 | 1 |
| SOCRW against SOCRX | -1.7 | -3.2 to -0.4 | 1 |
| SOCRV against SOCRX | +0.3 | -10.7 to +5.5 | 1 |
| CM5 against CM4 | +0.4 | -2.3 to +3.7 | 1 |
| CM6 against CM4 | -0.2 | -1.7 to +1.4 | 1 |
| V against A | +35.3 | +29.6 to +39.8 | 3 |
| FS against A | +27.6 | +21.5 to +32.2 | 3 |
| S against V | -3.7 | -6.3 to -1.2 | 3 |
| SO against S | +3.0 | +0.6 to +6.0 | 3 |
| SOCL against SOL | +5.0 | +3.0 to +7.4 | 2 |
| UL against V | +10.9 | +7.6 to +14.2 | 2 |
| UL against SOCRX | +0.9 | -0.4 to +2.1 | 2 |

### The finished surfaces, by a second judge

[spiralfiteval](https://github.com/jo-tud/spiralfiteval) by Johannes Pfeffer knows nothing of the fit. It takes the surface of every winding as the fitter writes it out and holds it against the winding marks and the hidden fibres. Cells: how often the surface slips to a neighbouring sheet from one winding to the next / how many pairs of marks are exactly the right number of windings apart / jumps to another sheet per 1,000 voxels along the fibres.

| input | z 9900 | z 13400 | z 8000 |
|---|---|---|---|
| **F**: 136 fibres traced by hand | 36.7 % / 47 % / 14.3 |  |  |
| **V**: patches checked by people | 15.4 % / 77 % / 12.3 | 2.2 % / 96 % / 9.4 | 5.3 % / 77 % / 9.7 |
| **S**: ours without repeats |  | 5.0 % / 91 % / 9.8 |  |
| **SO**: ours, several deep | 11.4 % / 64 % / 11.9 | 5.8 % / 68 % / 9.5 | 7.4 % / 76 % / 9.9 |
| **SOL**: ... with counted windings | 5.0 % / 89 % / 11.2 |  | 5.2 % / 86 % / 8.9 |
| **SOCL**: ... cut where the count changes | 4.2 % / 89 % / 10.8 | 0.7 % / 99 % / 9.3 |  |
| **SOCRK**: SOCR, but all pieces stay, windings told where the count agrees | 3.0 % / 89 % / 10.6 | 0.0 % / 100 % / 9.3 | 2.4 % / 88 % / 8.6 |
| **SOCRX**: SOCRK, but nothing is told across a place where the count contradicts itself | 4.2 % / 88 % / 10.6 | 0.0 % / 100 % / 9.3 | 3.8 % / 86 % / 8.8 |
| **SOM**: SOCRX, but put together again where neighbouring sheets are cut at the same place | 3.6 % / 88 % / 10.8 | 0.7 % / 99 % / 9.5 | 3.9 % / 87 % / 8.8 |
| **SOX**: SO, windings told as in SOCRX | 5.0 % / 85 % / 10.8 | 0.0 % / 100 % / 9.4 | 4.2 % / 87 % / 8.6 |
| **SOK**: SO, windings told where the count agrees | 5.6 % / 83 % / 10.7 |  |  |
| **SOCRW**: SOCRX, but nothing is told across a place where number and distance disagree |  |  | 3.2 % / 88 % / 9.2 |
| **SOCRV**: SOCRX, but nothing is told across a place with room for one more winding |  |  | 4.1 % / 87 % / 8.7 |
| **CM4**: what `sheetvote spiral` writes, without a graphics card | 6.3 % / 81 % / 8.8 | 0.7 % / 99 % / 8.6 | 4.8 % / 86 % / 7.5 |
| **CM5**: CM4, windings told as in SOCRW | 5.7 % / 86 % / 10.5 |  |  |
| **CM6**: CM4, windings told as in SOCRV | 3.8 % / 82 % / 8.8 |  |  |
| **UL**: OneSheet's and ours together, all cut and linked | 4.1 % / 89 % / 10.8 | 0.0 % / 100 % / 9.1 |  |
| **SS**: the spiral input that [sheetstack](https://github.com/brilliantnodes/sheetstack) 1.1 publishes |  | 0.7 % / 100 % / 9.4 |  |
| **CMV**: what it writes with `--model-votes`: the team's winding model has a say in the count | 3.8 % / 82 % / 9.1 | 0.0 % / 100 % / 8.8 | 2.9 % / 96 % / 7.9 |
| **WK**: our patches, cut and told by the finished windings of [sheetwalk](https://github.com/musicowololo-source/sheetwalk) in place of a count | 7.3 % / 85 % / 12.7 | 2.1 % / 98 % / 9.9 | 2.0 % / 97 % / 11.1 |
| **WS**: our published patches and sheetwalk's published windings (`--patches`, `--windings`) | 8.5 % / 84 % / 12.7 | 0.7 % / 99 % / 10.0 | 2.0 % / 96 % / 11.0 |
| **WW**: sheetwalk's own published patches, told by the same windings in the same way as WK | 9.5 % / 80 % / 13.0 | 0.0 % / 100 % / 10.6 | 2.0 % / 97 % / 11.3 |
| **VW**: V, cut and told by the same windings in the same way as WK | 10.0 % / 83 % / 12.4 | 1.4 % / 99 % / 9.4 | 2.3 % / 95 % / 10.8 |
| **WKF**: WK and the team's automatic fibre strips together | 7.7 % / 85 % / 11.8 | 0.7 % / 100 % / 9.3 | 2.3 % / 96 % / 10.5 |
| **WKA**: WKF and the patches that OneSheet grew and checked, all told by sheetwalk's windings |  |  | 2.3 % / 96 % / 10.6 |
| **WR**: WK, with sheetwalk's rays in the place of the team's winding inference | 8.0 % / 84 % / 12.4 |  | 2.9 % / 96 % / 10.7 |
| **WJ**: only what sheetwalk and [vesuvius-wraps](https://github.com/axquiles/vesuvius-wraps) agree on, in patches, told windings and rays | 8.7 % / 85 % / 11.9 |  |  |
| *published by OneSheet: patches checked by people* | 12.9 % / 78 % / 12.4 | 2.2 % / 96 % / 9.3 | 5.5 % / 76 % / 9.8 |
| *published by OneSheet: ... with counted windings* | 7.1 % / 83 % / 10.5 | 0.7 % / 100 % / 8.9 | 2.5 % / 96 % / 8.8 |
| *published by OneSheet: OneSheet's grown patches, checked and with counted windings* | 7.9 % / 84 % / 10.8 | 0.0 % / 100 % / 9.1 | 2.9 % / 95 % / 8.8 |
| *published by the sheetwalk authors: the finished windings of [sheetwalk](https://github.com/musicowololo-source/sheetwalk) 1.1.0, no fit* | 5.7 % / 87 % / 10.9 | 4.9 % / 97 % / 9.1 | 2.5 % / 97 % / 9.5 |
| *published by Andreas Hadjinicolaou: [VOLUTA](https://github.com/AndreasHad04/voluta-paris4), the whole scroll, no fit* | 7.4 % / 84 % / 9.4 | 0.8 % / 98 % / 7.1 | 0.8 % / 98 % / 8.7 |

VOLUTA leaves more of the papyrus out: 16, 20, 5 % of the points on hidden fibres lie on none of its windings (z 9900, 13400, 8000), against 5, 6, 5 % with SOCRX.

### Prize scrolls

Windows of 1,500 slices. Share of the area of the ATLAS-15k patches, which no fit has read, that lies on one winding of the fit, by villa's own measure: within 0.45 windings and 6 voxels (52 to 56 µm) of it. villa takes one vertex off every edge of a patch before it scores it; a scrap that is gone after that is not judged (20 of 856 in PHerc. 800).

| window | judged on | no patches (A) | OneSheet's patches (OL) | sheetstack's input (SS) | **ours, our own count** | **ours, numbered by sheetwalk (WK)** | our patches |
|---|---|---|---|---|---|---|---|
| PHerc. 1447, z 4000 to 5500 | 198 patches, 20 cm² |  |  |  | **92.8 %** | **93.1 %** | 12,997 |
| PHerc. 1447, z 5500 to 7000 | 357 patches, 39 cm² | 21.2 % |  |  | **90.1 %** | **90.3 %** | 11,888 |
| PHerc. 1447, z 7000 to 8500 | 181 patches, 17 cm² |  |  |  | **82.8 %** | **85.4 %** | 12,864 |
| PHerc. 1447, z 8500 to 10000 | 197 patches, 17 cm² |  |  |  | **91.1 %** | **90.2 %** | 12,868 |
| PHerc. 1447, z 10000 to 11500 | 173 patches, 14 cm² |  |  |  | **93.1 %** | **93.5 %** | 7,413 |
| PHerc. 1447, z 11500 to 13000 | 161 patches, 13 cm² |  |  |  | **89.1 %** | **91.4 %** | 10,486 |
| PHerc. 1447, z 13000 to 14500 | 154 patches, 12 cm² | 25.3 % |  |  | **88.5 %** | **88.0 %** | 8,186 |
| PHerc. 800, z 11000 to 12500 | 836 patches, 79 cm² | 34.7 % | 75.9 % | 85.2 % | **85.9 %** | **87.8 %** | 18,066 |
| PHerc. 125, z 8000 to 9500 | 158 patches, 16 cm² |  |  |  |  | **63.9 %** | 11,028 |
| PHerc. 358, z 3500 to 5000 | 59 patches, 7 cm² |  |  |  |  | **78.7 %** | 18,961 |
| PHerc. 813, z 6000 to 7500 | 136 patches, 16 cm² |  |  |  |  | **56.2 %** | 5,061 |
| PHerc. 826, z 6000 to 7500 | 92 patches, 11 cm² |  |  |  |  | **62.3 %** | 9,708 |
| PHerc. 1203, z 6000 to 7500 | 150 patches, 16 cm² |  |  |  |  | **76.6 %** | 10,485 |
| PHerc. 1218, z 11000 to 12500 | 136 patches, 12 cm² |  |  |  |  | **66.3 %** | 12,040 |
| PHerc. 1545, z 8000 to 9500 | 124 patches, 14 cm² |  |  |  |  | **74.3 %** | 7,897 |

Ours is ahead of OneSheet's in PHerc. 800 by 10.0 points (95 % interval 7.4 to 13.2). With sheetwalk's numbers it is ahead of our own count there by 1.9 (0.3 to 3.4) and of sheetstack's input by 2.6 (0.1 to 5.4). For the interval the hidden patches are drawn again in blocks of 1,500 voxels (13 to 14 mm), because neighbours succeed and fail together.

Counted with the older middle lines, which lie beside the middle in places ([why they were replaced](SPIRAL_PLAN.md)): PHerc. 1447, z 7000, 11500, 13000. In the other windows of the table the old and the new line run close together, or the new one was used.

Other inputs in these windows:

| window | input | patches | on one winding |
|---|---|---|---|
| PHerc. 1447, z 13000 | **SOCR**: ours, cut where the count changes, only the pieces that agree with the count | 7,337 | 88.2 % |
| PHerc. 800, z 11000 | **WZ**: the [published file of the whole scroll](DATASET.md#whole-scrolls-ready-for-the-spiral-fit) as it is | 34,822 | 85.8 % |

Does the cut help? In PHerc. 800, with the same told windings and the density map put right in both fits, whole patches (SOX) reach 83.4 % and cut ones (SOCRX) 85.4 %: -2.0 points for the whole ones (95 % interval -3.1 to -1.0). In the three windows of Paris 4 no difference can be shown (+0.6 points, -4.3 to +3.8). So the command cuts.

### The same fits by two more judges

[KOLLEMA](https://github.com/AndreasHad04/kollema) (Andreas Hadjinicolaou) numbers the sheets in crops of 40 papyri and publishes pairs of points. Two points on one sheet must lie on one winding of the fit, two points on sheets that touch must lie one winding apart. Cells: right pairs on one sheet inside a crop / on one sheet over two crops / on sheets that touch, in %. [ATLAS-30K](https://huggingface.co/datasets/Qualzz20/ATLAS-30K) is the successor of ATLAS-15k; its share of area on one winding, in %, is measured on the written surfaces, with villa's rule. No fit has read either of them.

| window | KOLLEMA: no patches | OneSheet's | sheetstack's | **ours** | **ours, numbered by sheetwalk** | ATLAS-30K: no patches | OneSheet's | sheetstack's | **ours** | **ours, numbered by sheetwalk** |
|---|---|---|---|---|---|---|---|---|---|---|
| PHerc. 1447, z 4000 |  |  |  | **98 / 97 / 98** | 98 / 98 / 99 |  |  |  | **97** | 97 |
| PHerc. 1447, z 5500 |  |  |  | **98 / 96 / 96** | 97 / 96 / 98 |  |  |  | **95** | 96 |
| PHerc. 1447, z 7000 |  |  |  | **97 / 96 / 92** | 95 / 95 / 97 |  |  |  | **88** | 90 |
| PHerc. 1447, z 8500 |  |  |  | **96 / 95 / 96** | 95 / 95 / 96 |  |  |  | **91** | 92 |
| PHerc. 1447, z 10000 |  |  |  | **96 / 95 / 96** | 95 / 95 / 97 |  |  |  | **93** | 93 |
| PHerc. 1447, z 11500 |  |  |  | **98 / 98 / 97** | 98 / 97 / 98 |  |  |  | **96** | 97 |
| PHerc. 1447, z 13000 | 67 / 45 / 91 |  |  | **96 / 94 / 97** | 96 / 94 / 97 | 42 |  |  | **94** | 95 |
| PHerc. 800, z 11000 | 65 / 53 / 84 | 87 / 85 / 94 | 90 / 89 / 86 | **94 / 93 / 92** | 92 / 90 / 96 | 27 | 70 | 68 | **80** | 81 |
| PHerc. 125, z 8000 |  |  |  |  | 92 / 88 / 94 |  |  |  |  | 80 |
| PHerc. 358, z 3500 |  |  |  |  | 89 / 83 / 93 |  |  |  |  | 84 |
| PHerc. 813, z 6000 |  |  |  |  | 92 / 90 / 91 |  |  |  |  | 76 |
| PHerc. 1203, z 6000 |  |  |  |  |  |  |  |  |  | 93 |
| PHerc. 1218, z 11000 |  |  |  |  | 94 / 91 / 92 |  |  |  |  | 78 |
| PHerc. 1545, z 8000 |  |  |  |  | 92 / 89 / 87 |  |  |  |  | 78 |

### The density map, as it is and put right

The fitter learns from the team's Lasagna map how close the sheets lie. That map shows more windings than there are: [sheetstack](https://github.com/brilliantnodes/sheetstack) by Brilliant Nodes measured 1.09 to 1.62 for each real one in 17 scrolls and published a formula that puts it right. We tried it before using it. *Windings between sheets that touch*: median over KOLLEMA's pairs, 1.0 would be right.

| window | input | map | ATLAS-15k | ATLAS-30K | KOLLEMA | windings between sheets that touch |
|---|---|---|---|---|---|---|
| PHerc. 1447, z 13000 | no patches | as published | 25.3 % | 42 % | 67 / 45 / 91 | 1.20 |
| PHerc. 1447, z 13000 | no patches | put right | 27.6 % | 44 % | 73 / 51 / 97 | 1.00 |
| PHerc. 800, z 11000 | no patches | as published | 32.0 % | 22 % | 55 / 42 / 73 | 1.28 |
| PHerc. 800, z 11000 | no patches | put right | 33.5 % | 26 % | 59 / 45 / 87 | 1.07 |
| PHerc. 800, z 11000 | ours | as published | 85.4 % | 79 % | 94 / 93 / 92 | 0.86 |
| PHerc. 800, z 11000 | ours | put right | 85.4 % | 80 % | 94 / 93 / 92 | 0.86 |

### The middle line

Up to version 1.5.0 the command took the middle lines that [yupengtang](https://github.com/yupengtang/vesuvius-3d-ink) published for all 13 prize scrolls. In places they lie beside the middle. Now it takes the hand-drawn line that the team publishes (PHerc. 800, by [Alexey Drobkov](https://github.com/AlexeyDrobkovStrikesBack/herculaneum-umbilici)), or the one that [vesuvius-auto-umbilicus](https://github.com/laoniandisko/vesuvius-auto-umbilicus) found (PHerc. 1447). Windows fitted with both, everything else the same:

| window | input | middle line | ATLAS-15k | ATLAS-30K | KOLLEMA |
|---|---|---|---|---|---|
| PHerc. 800, z 11000 | no patches | before | 33.5 % | 26 % | 59 / 45 / 87 |
| PHerc. 800, z 11000 | no patches | now | 34.7 % | 27 % | 65 / 53 / 84 |
| PHerc. 1447, z 8500 | ours | before | 88.3 % | 78 % | 96 / 94 / 96 |
| PHerc. 1447, z 8500 | ours | now | 91.1 % | 91 % | 96 / 95 / 96 |
<!-- /results -->

### The patches themselves, by 645 fibres

A papyrus fibre never changes its sheet, and the team followed [645 of them](https://dl.ash2txt.org/datasets/spiral_datasets/PHercParis4/eval_fibers/) by hand through this scroll. Where two places of a patch lie on one fibre they must lie on one sheet of the patch too; if they do not, the patch has changed its sheet in between ([how it is counted](BENCHMARK.md)). All three windows together, with the 95 % interval when the patches are drawn again:

| patches | area | wrong pairs, 2 to 4 mm apart | 4 to 8 mm | 8 to 15 mm |
|---|---|---|---|---|
| checked by people (V) | 9,350 cm² | 1.8 % (1.5 to 2.0) | 3.1 % (2.4 to 3.8) | 5.8 % (2.9 to 10.0) |
| ours, several deep (SO) | 7,660 cm² | 1.7 % (1.5 to 1.9) | 2.7 % (2.2 to 3.3) | 6.0 % (3.6 to 8.7) |
| ours, cut where the count changes (SOCRK) | 7,392 cm² | 1.5 % (1.2 to 1.7) | 2.1 % (1.7 to 2.6) | 3.5 % (1.9 to 5.2) |

In these windows the cut patches change the sheet at most as often as the checked ones; over 8 to 15 mm the intervals are too wide to rank them.

### Can one read on it?

In the same window of PHerc. 1447 lie two sheets with known text, w058 and w060. Both were traced by hand, and YoussefMoNader has published [the surfaces and the labels](https://huggingface.co/datasets/YoussefMoNader/ink-8um-pherc1447-surfaces). The input of the fit is what `sheetvote spiral PHerc1447 --z 13000 14500` wrote, nothing else. The fitter writes every winding as a surface, and argus-v3 reads it. A labelled pixel is on a winding if that runs within 3 voxels (26 µm) of the sheet there.

![Known text on a mesh traced by hand, on the fit with our patches, and on the fit without patches](fit_text.jpg)

| | w058 | w060 |
|---|---|---|
| labelled pixels on the best winding, with our patches (next winding) | **65 %** (0.2 %) | **89 %** |
| ... without patches (next windings) | 7 % (6, 5, 4 %) | 10 % (6, 6, 6 %) |
| the ink model on that winding, average precision / AUC | 0.73 / 0.86 | 0.70 / 0.82 |
| ... on the mesh traced by hand, same pixels | 0.74 / 0.86 | 0.69 / 0.80 |

Of all labelled pixels 71 % lie on some winding of the fit with our patches, 48 % on some winding of the fit without; but there the text is spread over a dozen of them.

And once more in a fit of its own, one window lower. The labels of w060 go on in the window z 11500 to 13000. Its fit was made from its own patches and its own count and knows nothing of the first one. Again the text lies on one winding: 72 and 74 % of the labelled pixels of two places, on the next winding 0.1 % and none. argus-v3 reads it there with 0.71 / 0.86 and 0.61 / 0.69 (average precision / AUC), on the mesh traced by hand, same pixels, with 0.68 / 0.86 and 0.57 / 0.63.

Notes:

- In the three windows of Paris 4 the windings are counted on the team's surface tracks, except in CM4 and what is built on it (CM5, CM6, CMV, CMVF, VL), and in WK, WS, WW and VW, which have the numbers of sheetwalk. `sheetvote spiral` counts on tracks of its own; CM4 is what it makes there, and so are the inputs of the prize scrolls with our own count. By the marks of people that count is as good near a place (table at the end of this page) and somewhat worse over a distance: of the pairs that the fit of z 9900 is told, 97, 89, 76, 79 and 100 % are right when the two sheets are 1, 2 to 3, 4 to 7, 8 to 15 and more windings apart, against 97, 92, 90, 93 and 100 % with the team's tracks. That costs 6.5 points in the first window and 3.3 in the second; in the third our own tracks bring 5.6 (CM4 in the table).
- The numbers in italics are OneSheet's own, from its documentation. Our run of the checked patches and of the fit without patches comes out within 2.4 points of them.
- A different seed moves the main score of a window by about one point.
- PHerc. 332 is no such success. The team already has a good fit there, made from tens of thousands of small patches. With our 2,941 added, 55.4 % of the hidden fibre points lie within a quarter winding, without them 55.2 %.

## Repeat the tests

- **Paris 4.** [PHercParis4_windows.zip](https://github.com/samvsnvsn/sheetvote/releases/download/spiral-v1/PHercParis4_windows.zip) (232 MB) holds the inputs WK and WS of all three windows exactly as they were fitted, with the settings of each fit. The rest of the test is [OneSheet's](https://github.com/praysimanjuntak/windcon/tree/f8f20418da602dd1c4a83c181fef6c6ebc5c5018/experiments/spiral_fit): it fetches the team's part of the input, hides the marks of people and scores a fit by them. Four fits side by side take about 1.6 hours on one RTX 4090.
- **Paris 4, everything together (WKA, 79.0 %).** The same for the input with the highest mean, one file a window: [z 9900](https://github.com/samvsnvsn/sheetvote/releases/download/spiral-v1/PHercParis4_everything_z09900.zip) (196 MB), [z 13400](https://github.com/samvsnvsn/sheetvote/releases/download/spiral-v1/PHercParis4_everything_z13400.zip) (238 MB), [z 8000](https://github.com/samvsnvsn/sheetvote/releases/download/spiral-v1/PHercParis4_everything_z08000.zip) (216 MB). The name of a piece says where it comes from: `ss_` ours, `os_` OneSheet's, `fs_` the team's strips.
- **Prize scrolls, by villa's own measure.** [bench/atlas15k.py](../bench/atlas15k.py) writes the ATLAS-15k patches of a scroll as tifxyz, with `--z` cut to a window. Take a copy of the `dataset` folder, put them in the place of `verified_patches`, leave out `drawn_control_points.json`, and start the same fit once more with `FIT_SPIRAL_RESUME_PATH` set to its last checkpoint. It has no steps left to do, and writes to `satisfied_fitted.json` how much of each patch lies on one winding.
- **Finished windings of anybody.** [bench/windings_judge.py](../bench/windings_judge.py) asks the same of a folder with one surface a winding: of a fit, of sheetwalk's release, of your own unrolling. It takes 15 seconds a window on 12 cores, and no graphics card.
- **The numbers of a whole scroll.** [bench/numbers_judge.py](../bench/numbers_judge.py) takes a [whole-scroll input](DATASET.md#whole-scrolls-ready-for-the-spiral-fit), unpacked, and says which share of its winding numbers is right, by the same patches: the last column of that table, a minute a scroll.

## The plan

What would be compared, and what a result must look like to count, was written down before the first fit with our patches. More experiments came in as results did. Each addition carries its time and says which scores were known then, and a table at the end says what became of each. The fitter never reads the marks it is scored on, but we did see the scores of two windows while we worked on the rules; the third (z 13400) had no say in how patches are cut. [The plan, with all inputs and all differences](SPIRAL_PLAN.md)

## Make such an input yourself

```bash
sheetvote spiral PHerc1447 --z 5500 7000 --out spiral/PHerc1447
```

writes a complete input for villa's `fit_spiral.py` and prints the commands that come after it: start the fit, make the flat windings. It is written for both forms that fitter has had. Since 9 November 2026 it reads patches and points from an object store and the rest from a manifest; we tried villa of 26 December (commit `c8f4980`) with one whole window, PHerc. 1447, z 5500 to 7000, and it comes out the same: on the written surfaces 92.1 % of the area of ATLAS-15k lies on one winding and 95.0 % of ATLAS-30K, with the older villa 92.7 and 94.8 %. Before that day it read one folder (commit `5a4388f`, the one all other fits here were made with). The first start with an object store takes about half an hour, because each of the 330,000 points is linked to its patch; the store keeps the links. Everything comes from public files. No patch has to be checked, and until the fit itself no graphics card is needed. What happens:

1. **Patches**, several deep: `sheetvote atlas --overlap` for the window.
2. **Tracks** ([tracks.py](../sheetvote/tracks.py)): the middle line of every sheet of the surface prediction, in every eighth slice and in every sixteenth plane along x and y. The store has the format of the team's tracks, so other tools take it too; `sheetvote tracks` makes it alone. For a scroll without published tracks (PHerc. 1203, 1218, 1447 and 1545 among the prize scrolls) this is what makes a count possible. Near a place they serve as well as the team's, over a distance somewhat worse (see the notes above). With each of the two, lattice-unroll counted the windings of Paris 4, z 9900 to 10900, and we held the numbers against what people drew there.

   | tracks | arcs along a sheet | fibres up the scroll | marks that count windings |
   |---|---|---|---|
   | the team's | 98.0 % right (90 % near a track) | 69.0 % (69 %) | 88.7 % (87 %) |
   | ours | 99.2 % (96 %) | 72.5 % (70 %) | 82.8 % (95 %) |
   | ours, and every confirmed patch votes that its vertices share a winding | 99.2 % (96 %) | 74.7 % (70 %) | 77.1 % (96 %) |

   The votes of the patches help by the fibres and hurt by the marks, so the command does without them.

3. **The count**: [lattice-unroll](https://github.com/mrwatts88/lattice-unroll) by Matt Watts gives every track its winding, with the settings of `link_windings.py` of [OneSheet](https://github.com/praysimanjuntak/onesheet). By itself lattice-unroll keeps all its steps in memory, 24 to 34 GB for the windows here. [count.py](../sheetvote/count.py) does the steps slab by slab around its solver and comes to the same numbers with 5 to 10 GB. It runs alone too, on any store of tracks: `uv run --python 3.13 count.py STORE AXIS.json OUT SENSE JOBS`.

   **With `--model-votes`** the team's [winding surface model v3](https://huggingface.co/scrollprize/winding_surface_model_v3) has a say in it ([vote.py](../sheetvote/vote.py)). It looks at random cubes of the window, 11 for every 10 slices, and says for two tracks in a cube how many windings lie between them. One such vote weighs a quarter of a crossing of two tracks. On Paris 4 that is worth +2.2 points. It needs a graphics card with 4 GB free, fetches 1.2 GB of weights once, and takes about 40 minutes for 1,500 slices on an RTX 4090. The judge KOLLEMA took its pairs from the same model, so it cannot judge a fit that was made with these votes.
4. **The cut** ([spiral.py](../sheetvote/spiral.py)): where the count changes on a patch, the patch is cut.
5. **The links** ([links.py](../sheetvote/links.py)): `link_windings.py` once more, on the pieces, finds those that agree with the count. Then 30,000 rays go outwards from the middle line, and the fitter is told how many windings lie between the pieces that a ray meets, but not across a place where the count contradicts itself, which is where the next sheet outwards carries the same number again. The pieces that do not agree with the count stay in the fit without a winding.
6. The team's sheet normals for the window and their density map. That map says how many windings one crosses on the way outwards, and it shows 1.1 to 1.6 for each one there is; it is put right with the formula that [sheetstack](https://github.com/brilliantnodes/sheetstack) found ([what this changes](#the-density-map-as-it-is-and-put-right)). Then settings that suit the window (without the outer shell and the winding inference, which the test on Paris 4 has), and the middle line: the one that was drawn by hand and that the team publishes with the scans (PHerc. 125, 211, 358, 800, 813, 826 and 1203 of the 13 prize scrolls), else the one that [vesuvius-auto-umbilicus](https://github.com/laoniandisko/vesuvius-auto-umbilicus) found by itself (your own with `--middle`). Up to version 1.5.0 the command took the lines that [yupengtang](https://github.com/yupengtang/vesuvius-3d-ink) published for all 13. In places they lie beside the middle of the scroll ([how far](SPIRAL_PLAN.md)).

After the fit

```bash
sheetvote windings PHerc1447 spiral/PHerc1447/fit/meshes/fitted --spiral spiral/PHerc1447 --out spiral/PHerc1447/windings
```

makes one flat surface of every winding ([windings.py](../sheetvote/windings.py)), a tifxyz folder that an ink model can read. It takes a minute and no graphics card. The fitter spaces its vertices evenly in its round model; in the pressed scroll they lie 25 to 30 voxels apart, unevenly, so letters come out narrow. Here rows and columns are moved so that they are 20 apart in the median. The windings of the fitter also run on where the papyrus has ended; these stop with the masked scan. The first row is the top of the scroll and the normal points away from the writing, as in the published sheets. `support.tif` marks where a patch lies on the winding, within 3 voxels: there the surface is a traced sheet, elsewhere it is the fitter's guess. `windings.csv` lists area and support. `--add` shifts the numbers, so that windows on top of each other can share them ([bench/join_windows.py](../bench/join_windows.py)).

It needs [uv](https://docs.astral.sh/uv), a scroll with a masked scan and sheet normals in the same voxels, and about 10 GB of memory (measured with 8 processes; tracing takes more with more of them). If it stops half way, start the same command again: it goes on from what is there. A window of 400 slices of PHerc. 358 took 16 minutes on 12 cores, 1,500 slices of PHerc. 1447 took 77, of which 50 are the count. The files of the [data set](DATASET.md) go into a fit without any of this, since every patch is a tifxyz folder: unzip them into `verified_patches/`.

### In minutes, from published files

```bash
sheetvote spiral PHerc0358 --z 3500 5000 --patches --windings --out spiral/PHerc0358
```

`--patches` takes the patches of [our data set](DATASET.md) in place of new tracings. `--windings` takes finished windings in place of a count: those that [sheetwalk](https://github.com/musicowololo-source/sheetwalk) has published for 21 scrolls, all 13 prize scrolls among them. The program fetches both. The cut and the links stay as they are. From a fresh installation this took 7 minutes for 1,500 slices, without a graphics card. The numbers of sheetwalk run through the whole height of a scroll, so windows on top of each other get the same ones. Since version 1.9.2 they are read off at one height, where a winding is one turn, and no longer along the rows of the file, because in a few windings of PHerc. 813 a row goes round the scroll twice. In the window of PHerc. 800 that changed 0.5 % of the points, all in the innermost windings, in the one of Paris 4 at z 13400 0.001 %.

`--windings` alone traces new patches, more of them on top of each other than the data set holds, and leaves only the count to sheetwalk: 15 minutes for 1,500 slices of PHerc. 1447 on 12 cores, with 9 GB of memory (measured with version 1.9.2, installed afresh, downloads included). Both options also take a path: `--patches` a zip or a folder that `sheetvote export` made, `--windings` a folder with one tifxyz surface a winding, w001, w002 and so on outwards, each one turn from the first column to the last. The windings of an earlier fit are such a folder.

**With other people's surfaces beside ours.** On Paris 4 the fit gets better still with the team's automatic fibre strips beside our patches (WKF in the tables above). [bench/add_strips.py](../bench/add_strips.py) lays them into a window that the command has made:

```bash
sheetvote spiral PHercParis4 --z 9900 10900 --windings --out spiral/Paris4
python bench/add_strips.py spiral/Paris4 all_strips
```

`all_strips` is the unpacked file of [the team's strips](https://dl.ash2txt.org/datasets/spiral_datasets/PHercParis4/fiber_strips/101526/) (29 GB). The strips take the winding numbers of the window and are cut where these change; a strip that runs up the scroll is moved 4 voxels inwards, from the back of the papyrus to its front; then the largest pieces go in until the fit draws one of them as often as one of ours. From our patches of WK at z 13400 to 14400 the script makes the input that was fitted, the same 14,533 pieces with every vertex in the same place. Any folder of tifxyz surfaces in the voxels of the window will do, but nothing else has been tried. The team has published no such strips for the 13 prize scrolls yet.

The winding numbers hold between neighbours, not from the middle of the scroll outwards. We held those of our cut patches on Paris 4 (z 9900 to 10900) against what people drew there: 99 % of the points on their arcs along a sheet and 93 % of their marks that count windings lie on a patch with the right number, as far as they lie on one at all (79 and 74 %). But two counts of the same slices of PHerc. 800, one on the team's tracks and one on ours, drift apart by up to seven windings from one side of the scroll to the other.
