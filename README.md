# sheetvote

**Trace a scroll many times, keep what the tracings agree on, and give that to the spiral fit.**

On PHerc. Paris 4 the team's spiral fit puts **76.5 %** of the points that people marked on the right winding when it is fed with our patches, cut and numbered with the finished windings of [sheetwalk](https://github.com/musicowololo-source/sheetwalk). With the patches that people checked it is **68.3 %**. (A winding is one turn of the papyrus. The fit never reads these points; the number is the mean over three kinds of them and three windows.) Nobody checks a patch on the way, and one command makes the same input for any of the 13 prize scrolls. What comes out can be [looked at in the browser](https://samvsnvsn.github.io/sheetvote/): whole windings laid flat, down to single fibres.

[![PHerc. 1447, a prize scroll: 8.2 m of papyrus laid flat](docs/pherc1447_strip.jpg)](https://samvsnvsn.github.io/sheetvote/)

*PHerc. 1447, a prize scroll, windings 115 to 10 laid flat: 8.2 m of papyrus, 10.4 cm high, plain CT, nothing touched up. These are eight fits, one above the other, each with the input that one command made, and no fit knew of its neighbours. 659 patches of other people cross the seven borders; 634 of them run on in the same column. The dark bands at the start are the torn outside of the scroll.*

![One slice of PHerc. 1447 with every numbered piece](docs/turns1447.jpg)

*The input for a prize scroll, PHerc. 1447: the 877 pieces of the [published file](docs/DATASET.md#whole-scrolls-ready-for-the-spiral-fit) that cross slice 5,000. Every second turn has the other colour: along a sheet the colour stays, from sheet to sheet it changes. (To the right of the middle, where a turn begins, the two swap.) Grey: pieces whose number is not sure enough to tell the fit. Below, the white frame three times as large. Nobody has set a point or checked a patch here. Bars: 1 cm and 2 mm.*

A mesh can jump to the next sheet of papyrus and still look smooth. Follow it far enough and two texts stand on one page. One tracing cannot show where that happened. Several can, because they slip in different places. So sheetvote traces every place about five times from random starts, lets the tracings vote, spot by spot, whether two spots of a mesh lie on the same sheet, and cuts the mesh where the evidence says that it changes the sheet. Then the pieces get the number of their winding, and the whole input for the team's spiral fit is written.

- **A better input for the spiral fit than patches that people checked:** 8.2 points in the mean of three windows of Paris 4 (95 % interval +6.1 to +10.5), and ahead in each of the three. With the fibre strips of the team's networks the fit reaches 60.5 %, with the winding inference alone 33.0 %. **Our patches with these strips beside them reach 77.8 %,** 1.4 points more than without (+0.3 to +2.5). That gain is all on the fibres, and the team has published such strips for none of the 13 prize scrolls yet. With the patches that OneSheet's program grew and checked as well, everything numbered by sheetwalk, it is **79.0 %**, the highest mean we know of. But the interval of this last step (1.1 points) begins at zero (-0.0 to +2.2), so it is not proven. The highest means that others have published for this test are OneSheet's: 74.5 %, 74.7 for the checked patches with its count of the windings, and since 28 December [75.8](https://github.com/praysimanjuntak/onesheet/blob/f657d0e37c21/docs/unwrapping.md#finished-windings-instead-of-a-count) for its patches with sheetwalk's numbers and the team's fibre strips beside them. Its author, whose test this is, [wrote on 27 December](https://github.com/praysimanjuntak/onesheet/blob/5f052789730971a979f583ca74cdacbe43606625/docs/unwrapping.md#somebody-else-repeated-the-test): "His best input is now ahead of mine".
- **What is ours, and what is not.** The tracings, the votes and the patches are ours. In the best input the numbers of the windings, and the cuts where they change, come from sheetwalk, which has numbered the sheets of 21 whole scrolls. It tests its windings [on our patches](https://github.com/musicowololo-source/sheetwalk/blob/4cabdeae7466ac54f4e6006963312a2b8b83cc1e/docs/how_right.md#by-the-patches-of-sheetvote-on-six-scrolls). As a control the fitter got sheetwalk's own published patches with the same numbers: 72.2 %, 4.3 points less than with ours (+2.8 to +6.0). So the patches count too, not only the numbers. And patches that people checked, with the same numbers, reach 75.1 %, where ours are at 76.5 (difference +1.3, -0.5 to +3.2). So ours are as good as patches that people checked, and nobody had to look at them. With a count of our own, lattice-unroll on tracks that we draw, it is 71.3 %, and 73.5 % when the team's winding model votes in it.
- **For any of the 13 prize scrolls, from public files.** From what is published already one command makes the input for a window in 6 or 7 minutes on 12 cores, without a graphics card (75.4 % in that test). [All 13, each from end to end](docs/DATASET.md#whole-scrolls-ready-for-the-spiral-fit), are ready to download: 32,821 cm² of papyrus surface in 227,628 pieces.
- **171,042 patches, 34,758 cm², in all 13 scrolls,** [ready to load](#the-data).
- **Others build on it.** [sheetlevel](https://github.com/DeepakEz/sheetlevel) by DeepakEz is a second pass after sheetvote and takes out sheet changes that we leave in ([how many](#where-others-are-ahead)). The fit that [OneSheet](https://github.com/praysimanjuntak/onesheet/blob/6c82c3944cea260a265df38d6e6e8ae1cf17da2a/README.md) shows on its first page was made from its patches and ours: in the square with the most marks of its first window none of 239 lies on the wrong sheet, with checked patches 50 do; one place proves little, as its author says. And on 28 December Al5 showed [rows of marks in PHerc. 125](https://discord.com/channels/1079907749569237093/1586925750139756635), read with Reader V5 on two of our patches and on a sheet that ROSSAAT traced.
- **3 wrong pairs in 100 instead of 23** with GrowPatch from the same 295 starts, on 3.7 times the area, judged by sheets that people traced by hand ([how much better](#how-much-better)). It is the place of the cuts that does it: on 238 patches of the same scroll they leave 4.5 wrong pairs in 100, the same cuts turned by 180° leave 29 ([the control](docs/BENCHMARK.md#is-it-only-because-the-pieces-are-smaller)).

Other tools are ahead of this one in some things: [which, and in what](#where-others-are-ahead).

## What the team asks for

The team wants winding constraints that are "precise and fast enough to use widely" ([in depth](https://scrollprize.org/open_problems/winding_annotations)), and [expects](https://scrollprize.org/2026_open_problems) that counting the windings between two places by machine would help most with whole scrolls. Their page lists what an ideal generator would be. This is what we measured on each point:

| | |
|---|---|
| **accurate, or able to say how sure it is** | Along a patch that somebody else traced all our numbers should be the same. 98.2 % are, on 606 cm² of ATLAS-15k, and 98.6 % on 551 cm² of ATLAS-30K ([every scroll, and what this cannot see](docs/DATASET.md#whole-scrolls-ready-for-the-spiral-fit)). Each piece states which share of it lies on its winding, and the fit is told only the numbers of the sure ones: 95 % or more of the piece, which is 88 % of the area. |
| **fast enough for whole scrolls** | All 13 prize scrolls are done, in 7 to 17 minutes each on 12 cores. That counts from traced patches and sheetwalk's finished windings; tracing the patches of a scroll takes under two hours on 27 cores. |
| **easy to verify** | Patches are tifxyz folders and numbers are point collections, both in VC3D's own formats. The judges are [public](docs/SPIRAL.md#repeat-the-tests). |
| **general enough for a global fit** | One count from end to end of a scroll, with manifests for `fit_spiral.py` of today and of before November 2026. Fitted so far: 19 windows of 10 scrolls. |

![The middle slice of all 13 prize scrolls with the counted windings](docs/prize_scrolls.jpg)

*What the 13 files hold: the middle slice of each, all at one scale; the windings and the area named above it are those of the whole file. Colour is the number of the winding: ten blue, ten orange and so on, from the core outwards. Grey: no patch, or one whose number is not sure. In PHerc. 268, and where the sheets of a scroll are pressed together, little is traced so far.*

## An input for the spiral fit, from one command

The team unrolls whole scrolls with a spiral fit. Its main input are patches that people have checked, and only Paris 4 has many of those. This makes one for any prize scroll, from the surface prediction, the masked scan, the sheet normals and a middle line. The middle line was drawn by hand for seven of the 13 scrolls and found by a program for the other six.

```bash
sheetvote spiral PHerc1447 --z 13000 14500 --windings --out spiral/PHerc1447_z13000
```

The numbers of the windings can come from four places. The last column is the test of the next section.

| | it needs | 1,500 slices of PHerc. 1447 take | hidden marks on the right winding |
|---|---|---|---|
| `--windings`: the finished windings of sheetwalk | a CPU, 9 GB of memory | 15 minutes on 12 cores | **76.5 %** |
| `--patches --windings`: the same, with our published patches instead of new tracings | a CPU | 6 minutes on 12 cores | 75.4 % |
| neither: a count on surface tracks that the tool draws itself | a CPU, 10 GB of memory, [uv](https://docs.astral.sh/uv) | 77 minutes on 12 cores | 71.3 % |
| `--model-votes`: that count, and the team's winding surface model v3 has a say in it | also a graphics card, 4 GB | 40 minutes more | 73.5 % |
| *patches that people checked, for comparison* | *people* | | *68.3 %* |

Then the fit runs with villa's own `fit_spiral.py`; the command prints the lines for it, for villa of today and of before November 2026. Four such fits side by side take about 1.6 hours on one RTX 4090. `sheetvote windings` turns the result into one flat surface for every winding.

## Is it better?

**Where people have marked how the sheets run**, in three windows of Paris 4. The number is the mean of three kinds of points: arcs along a sheet, fibres, and marks that count windings. A point is right within 0.45 windings and 6 voxels. The fit reads none of them:

![Share of the hidden marks on the right winding, for the main inputs](docs/spiral_bars.png)

- **In every window.** With `--windings` the input is +14.0, +7.3 and +3.3 points ahead of the checked patches, from published files alone +11.3, +5.9 and +4.2, with `--model-votes` +6.3, +6.5 and +3.0. The 95 % interval of each of these nine leads lies above zero ([all of them](docs/SPIRAL.md#results-one-by-one)).
- **What had a part in choices.** sheetwalk's weights were chosen on slices 8,448 to 11,520 of this scroll, our own choices were made at z 9900 and 8000, except that the votes had to help over all three. z 13400 lies outside both, and there it is 80.8 and 80.1 against 73.5 %. One of the three kinds of points, the marks that count windings, also helped us to choose what the fit is told. Without it the lead is 6.1 points with `--windings` (3.7 to 8.5) and 3.3 with `--model-votes` (1.1 to 5.7), and at z 8000 both are behind, by 1.6 (-3.6 to +0.9) and 2.9 (-4.9 to -0.4).
- **[A second judge](docs/SPIRAL.md#the-finished-surfaces-by-a-second-judge)**, which looks at the finished surfaces, finds in every window that both slip to a neighbouring sheet less often than checked patches do and have more pairs of points the right number of windings apart. Along the fibres `--model-votes` jumps to another sheet less often as well, `--windings` a little more often (12.7, 9.9 and 11.1 times per 1,000 voxels against 12.3, 9.4 and 9.7).
- **Whose test.** It is [OneSheet's](https://github.com/praysimanjuntak/onesheet/blob/main/docs/unwrapping.md#evidence-from-fits), with villa's fitter unchanged. Its author has put our runs beside their own and finds the same starting points within 2.4 points. To repeat it, take [our inputs as they were fitted](docs/SPIRAL.md#repeat-the-tests).

**In prize scrolls** there are no such marks. There the judge is [ATLAS-15k](https://huggingface.co/datasets/Qualzz20/ATLAS-15k), patches that Qualzz20 traced and no fit has read: how much of their area lies on one winding, by villa's own measure (within 0.45 windings and 6 voxels of it)?

| scroll and slices | hidden patches | without our patches | **our patches, our count** | **our patches, numbered by sheetwalk** |
|---|---|---|---|---|
| PHerc. 1447, 2,500 to 14,500 | 133 cm² in seven windows | 21 and 25 %, two windows | **90 %** | **90 %** |
| PHerc. 800, 11,000 to 12,500 | 79 cm² | 35 % | **86 %** | **88 %** |
| PHerc. 125, 8,000 to 9,500 | 16 cm² |  |  | **64 %** |
| PHerc. 358, 3,500 to 5,000 | 7 cm² |  |  | **79 %** |
| PHerc. 813, 6,000 to 7,500 | 16 cm² |  |  | **56 %** |
| PHerc. 826, 6,000 to 7,500 | 11 cm² |  |  | **62 %** |
| PHerc. 1203, 6,000 to 7,500 | 16 cm² |  |  | **77 %** |
| PHerc. 1218, 11,000 to 12,500 | 12 cm² |  |  | **66 %** |
| PHerc. 1545, 8,000 to 9,500 | 14 cm² |  |  | **74 %** |

*Every window we fitted is in this table, whatever it showed; [two more judges](docs/SPIRAL.md#the-same-fits-by-two-more-judges) on that page. PHerc. 813 and 826 are broken and folded at this height. In the seven scrolls with one window (PHerc. 125, 358, 813, 826, 1203, 1218, 1545) the finished windings of sheetwalk hold more: by [one measure for both](docs/SPIRAL.md#next-to-sheetwalk-and-with-it) 84, 89, 71, 76, 85, 77 and 83 % of the area lies on one of them, 66, 84, 49, 60, 78, 63 and 75 % on one of our fits.*

![The middle slice of one window in each fitted prize scroll, with every tenth winding of the fit](docs/prize_slices.jpg)

*The middle slice of one window in each scroll, with every tenth winding of the fit. The percentages are those of the table. Where a scroll is whole, the windings run along its sheets. PHerc. 813 and 826 are broken and folded here, and the windings of a fit, which are smooth, cut across the folds.*

[![Neighbouring windings of each of these fits, laid flat](docs/prize_rows.jpg)](https://samvsnvsn.github.io/sheetvote/)

*Neighbouring windings of each fit laid flat, plain CT. An orange mark shows where a winding begins; the numbers count from the middle of the scroll outwards. A crack, a fold or a hole that runs through the scroll comes back on every winding, one turn further on. We did not choose the places: the middle of each row is the middle of the largest ATLAS-15k patch of the window. Where many thin lines run side by side, the surface cuts through a stack of sheets. [All windings of each fit, to zoom into](https://samvsnvsn.github.io/sheetvote/).*

In PHerc. 800 the same fitter also got two inputs of others: with 17,493 patches that OneSheet grew and checked it reaches 75.9 %, with the input that sheetstack publishes 85.2 %. Ours is at 87.8 %, 2.6 points ahead of the better one (95 % interval +0.1 to +5.4).

![The same winding of PHerc. 800 in fits with different inputs, laid flat and cut down its height](docs/pherc800_four.jpg)

*PHerc. 800: one winding, five times. Four come from the same fitter with different inputs; the fourth row is sheetwalk's finished winding, made without a fit. Left: the winding laid flat, 5.2 x 1.2 cm of plain CT; the numbers say how much of the ATLAS-15k area lies on one winding, by [a judge that can measure finished windings too](docs/SPIRAL.md#next-to-sheetwalk-and-with-it) (the table above has villa's own measure, for fits only). Where many thin lines run side by side the surface cuts through a stack of sheets. Right: the scroll cut down its height at a, b and c, with the surface in colour.*

![The same place in three slices of the scan, with the windings of the fits](docs/pherc800_slices.jpg)

*PHerc. 800, the winding from the picture above at b, in three slices of the scan, 3.7 mm wide, the same crop for all. Thick: that winding. Thin: the other windings of the same fit. With patches it follows one sheet through all slices. Without them it lies on another sheet 600 slices higher, and the fit puts more windings than sheets into the same space.*

## What comes out, laid flat

The strip at the top is eight windows of PHerc. 1447, slices 2,500 to 14,500, 7,481 cm² of surface. The team publishes neither surface tracks nor checked patches for this scroll. ATLAS-15k has patches in seven of them, 133 cm² in all, and 90 % of that area lies on one winding. Without our patches it was 21 and 25 % in the two windows where we tried.

**[Look at the strip in the browser](https://samvsnvsn.github.io/sheetvote/)**, down to single fibres, and see where each point lies in the scan. One window of each of the eight other fitted scrolls is there too.

![A piece of winding 62 through all eight windows](docs/pherc1447_winding.jpg)

*6.9 cm of winding 62 through all eight windows. The marks at the edge show where one fit ends and the next begins. The piece was chosen by hand.*

**One count for all windows.** A window can look good by itself and still not go on in the next one. When each of our eight windows had a count of its own, 59 % of other people's patches kept their number across the seven borders: at slice 8,500 two neighbours differed by two or three windings on one side of the scroll and by nine or ten on the other, and no shift joins that. sheetwalk's windings are numbered over the whole height. When the same tracings are cut and numbered by them, 97 % of 659 patches keep their number ([border by border](docs/SPIRAL.md#where-two-windows-meet)). Before the first two fits we had written down 90 % as the mark.

**Can one read on it?** Two sheets of this scroll were traced by hand and their text is public. In a fit without patches 7 and 10 % of that text lie on a single winding, with ours 65 and 89 %, and [argus-v3](https://huggingface.co/ruiconte/argus-v3) finds it there as well as on the sheet traced by hand, on the same pixels (average precision 0.73 and 0.70 against 0.74 and 0.69):

![Known text on a mesh traced by hand, on the fit with our patches, and on the fit without patches](docs/fit_text.jpg)

*Left: what the ink model sees on each surface. Right: the public hand labels, wherever the surface runs within 26 µm of the sheet they were drawn on. Top: that sheet, traced by hand. Middle: the winding of the fit that runs there. Bottom: the same fit without patches. Surfaces and labels by [YoussefMoNader](https://huggingface.co/datasets/YoussefMoNader/ink-8um-pherc1447-surfaces).*

## Where others are ahead

- **[Forrest's unrollings](https://dl.ash2txt.org/community-uploads/forrest/volcomp/)** (max-unroll, 27 December) came out a few hours before these lines: PHerc. 211, 358 and 1447, each as one numbered surface from the core to the outside, solved from the votes of the team's winding surface model v3, without a fit. The one of PHerc. 1447 is the best surface of that scroll we have measured: in the seven windows with ATLAS-15k 98 % of the area lies on it, 94 % on sheetwalk's windings, 89 % on our fits ([table](docs/SPIRAL.md#next-to-sheetwalk-and-with-it)). Nothing of ours went into it, so it is also the largest independent check our data has had: it meets 98 % of the area of our 12,426 patches there, and 96 % of that stays on one of its turns. In PHerc. 358 the two counts part: 90 turns from the core to the rim in the one, 109 in sheetwalk's windings, and about 100 to 107 sheets if they are counted in the scan itself. Neither is right all the way across that scroll ([how the counts compare](docs/DATASET.md#whole-scrolls-ready-for-the-spiral-fit)).
- **[sheetwalk](https://github.com/musicowololo-source/sheetwalk)** has every winding of 21 whole scrolls, finished and numbered from the core to the outside, without a fit or a graphics card. In the eight windows where we counted ourselves and ATLAS-15k has patches, its numbers are right about as often as in our fits, and its windings lie on the papyrus more often: 93 against 88 % of the area ([window by window](docs/SPIRAL.md#next-to-sheetwalk-and-with-it)). Whoever wants a finished flat scroll finds more there. It also publishes inputs for the spiral fit, and our best one takes its numbers from there.
- **[OneSheet](https://github.com/praysimanjuntak/onesheet)** was the first to show that patches nobody has checked can beat checked ones. In the same test its patches reach 74.5 in the mean with its own count and 75.8 with sheetwalk's numbers and the team's fibre strips beside them; ours reach 73.5 with a count of our own and 76.5 with sheetwalk's numbers. It has also given the checked patches a count of the windings: with it they reach 74.7, level with its automatic ones. So in its test it is the count of the windings that decides, not whether a person looked at the patches.
- **The fibre strips of the team's networks** put more of the hidden fibres on the right winding than any set of patches: 48, 57 and 58 %, ours with `--windings` 41, 51 and 49. Over all three kinds of marks they are 15.9 points behind.
- **[sheetstack](https://github.com/brilliantnodes/sheetstack)** makes the cleaner patches: in PHerc. 800 0.9 % wrong pairs on 66 % of the judge's area, ours 3.0 % on 52 % ([table](docs/BENCHMARK.md#patches-for-prize-scrolls-next-to-onesheet-and-sheetstack)). As an input for the fit it is level with ours there when we count ourselves (85.2 and 85.9 %), and just behind ours with sheetwalk's numbers (87.8 %).
- **[sheetlevel](https://github.com/DeepakEz/sheetlevel)**, run after sheetvote, catches sheet changes that we miss: on 139 traces of Paris 4 it leaves 17.5 % of the known ones inside a piece, sheetvote alone 26.6 % when it keeps the same area. The price is small holes in more of the sound stretches, and on PHerc. 139 it gains little ([its table](https://github.com/DeepakEz/sheetlevel/blob/360f1eb8cd7dbc699694a9cb2e7f7f9ab404efe7/README.md)).
- **[VOLUTA](https://github.com/AndreasHad04/voluta-paris4)** has unrolled all of Paris 4 without a fit. By the judge of finished surfaces it is ahead of us at z 8000: 0.8 against 2.9 % slips from turn to turn (with `--model-votes`). At z 9900 it is behind, 7.4 against 3.8 %, and at z 13400 the two are level.

**What the fits taught us about the spiral fit itself**: count the windings; cut a patch that slips instead of dropping it; exact but short rays do not help; the fibre strips lie on both faces of the sheet; counts drift from window to window, and two fits show it where they meet, without any truth. [Eleven points, each with its test](docs/SPIRAL.md#what-we-learned-about-the-spiral-fit). The [plan](docs/SPIRAL_PLAN.md) says what was decided before which scores were known, and what became of every idea.

## How it works

![The same four starts with GrowPatch and with sheetvote, before and after the vote](docs/same_starts.png)

*PHerc. 139. Each row is one start. The colour shows on which sheet every spot really lies, judged by [an independent unrolling](https://github.com/AndreasHad04/pherc139-unrolled) that sheetvote never sees. White lines are the cuts: after them blue and orange are separate patches, each on one sheet. Four of 295 starts, picked because they show the effect clearly; the table below counts all of them.*

1. **Trace** ([tracer.py](sheetvote/tracer.py)). A net grows from a random spot of the surface prediction, always on the side that is easiest to continue, with springs that keep it even and smooth. Starts go where few tracings lie so far, until every place has about five.
2. **Vote** ([votes.py](sheetvote/votes.py)). For two spots of a mesh, 36 to 216 voxels apart: every other tracing that lies on the mesh at both says *yes*; one that lies on it at the first and on another sheet at the second says *no*. A mesh never votes about itself.
3. **Second witness** ([fields.py](sheetvote/fields.py)). A mesh that crosses to the next sheet runs at an angle to the sheets for a while. The team's Lasagna fields know the direction of the sheets; the two detectors of [OneSheet](https://github.com/praysimanjuntak/onesheet) measure how far the mesh climbed. Where a scan has no such fields, the votes decide alone.
4. **Cut** ([cut.py](sheetvote/cut.py)). Votes and climbs become one number per pair of spots: how much more likely than not are they on one sheet. Groups join by the *sum* of the evidence between them, the strongest first, so a link that slipped is weighed against all the others between the same two groups.
5. **Choose** ([atlas.py](sheetvote/atlas.py)). The biggest confirmed piece first, others only where nothing lies yet.
6. **Turn** ([facing.py](sheetvote/facing.py)). Every patch is laid out with the written side the same way as in the published sheets, so that a render is neither mirrored nor back to front. The scan, the shape of the scroll and the patches around decide. The first row is the top of the scroll, where the team's catalogue says which end that is (not for PHerc. 125 and 1203).

`sheetvote spiral` goes on from there:

7. **Lines** ([tracks.py](sheetvote/tracks.py)). The sheets of the surface prediction become thin lines in slices along all three directions, a hundred million points in a window.
8. **Count** ([count.py](sheetvote/count.py)). Every line gets one whole number, its winding, so that as much of the evidence as possible is kept: lines that cross lie on one winding, the next line outwards lies one further. This is the idea and the arithmetic of [lattice-unroll](https://github.com/mrwatts88/lattice-unroll). With `--model-votes` the team's winding model adds its opinion about how many windings lie between two lines, in a sample of small cubes ([vote.py](sheetvote/vote.py)). With `--windings` steps 7 and 8 are left out: the numbers are read off finished windings, sheetwalk's or your own ([numbered.py](sheetvote/numbered.py)).
9. **Cut again and tell** ([links.py](sheetvote/links.py)). A patch that changes its number is cut there. Then 30,000 rays through the scroll tell the fit how many windings lie between the pieces.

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

## What a slip does to the text

![Sheet w046 as published, the same sheet cut by sheetvote, and sheet w045 at the same place](docs/text.png)

*Two published sheets of PHerc. 139, read by the team's ink model (public data). In the middle of w046 the mesh lies on the next sheet: the lines of writing stop at the dashed line, and pieces of another text stand there. sheetvote cuts this piece out (orange; grey: other small pieces) without looking at the ink. Right: the published sheet w045 is on the right sheet here, and the lines go on. The unrolled scroll agrees: turn 42 around the piece, 43 inside it, 42 on w045.*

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

## What you can do with it

- **Check the meshes you have**: `sheetvote clean` gives a second opinion about GrowPatch or hand-made traces. It moves no vertex. You get the confirmed pieces as tifxyz and the places where it cut as a point collection to look at in VC3D.
- **Trace a whole scroll**: `sheetvote atlas` turns a published surface prediction into confirmed patches, from random starts and without a graphics card.
- **Just take the patches**: [ready data](#the-data) for all 13 scrolls of the 2027 ink detection prize.
- **Unroll a window**: `sheetvote spiral` makes a complete input for villa's `fit_spiral.py` from public data alone, for a window of any of the 13 prize scrolls: patches several deep, counted windings, normals. After the fit `sheetvote windings` makes one flat surface of every winding, ready for an ink model ([docs/SPIRAL.md](docs/SPIRAL.md)).
- **Measure**: `sheetvote judge` scores any set of patches against hand-traced fibres or sheets, the same way as above.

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

# input for villa's spiral fit: new tracings of a window, numbered by sheetwalk's published windings.
# Writes the files for villa of today and of before November 2026 and prints the commands for the fit
sheetvote spiral PHerc1447 --z 5500 7000 --windings --out spiral/PHerc1447_z05500

# the same in minutes, from our published patches
sheetvote spiral PHerc0358 --z 3500 5000 --patches --windings --out spiral/PHerc0358_z03500

# with a count of its own, which needs nobody's windings; with a graphics card add --model-votes
sheetvote spiral PHerc1447 --z 5500 7000 --out spiral/PHerc1447_z05500_own

# and after the fit: one flat surface for every winding, for an ink model
sheetvote windings PHerc1447 spiral/PHerc1447_z05500/fit/meshes/fitted --spiral spiral/PHerc1447_z05500 --out spiral/PHerc1447_z05500/windings

# measure
sheetvote judge atlas/PHercParis4/*_s2.npz --fibres eval_fibers

sheetvote scrolls      # the 36 scrolls whose published predictions it knows by name
```

`clean` writes `NAME_p00`, `NAME_p01`, ... (pieces, vertices untouched), `NAME.report.json` (how many tracings lie on the trace, how much of it is confirmed, the area of each piece) and `NAME.cuts.json` (load it in VC3D as a point collection to see where it cut). Four traces of 2 to 3 cm² take a minute and a half on 14 cores.

`atlas` needs 5 to 13 minutes and up to 60 GB of memory for a slab of 3 cm height with 27 cores, less than two hours for a whole scroll; `--rows 4` makes thinner slabs for a smaller machine. `--strictness 3` or `4` gives fewer mistakes and less area. `--overlap` keeps every confirmed piece, also where another one lies already: that is the better input for a [spiral fit](docs/SPIRAL.md).

## What it cannot do

- It works on the surface prediction. Where two sheets are glued together in the prediction over centimetres, all tracings make the same mistake and agree on it.
- It gives patches, not a scroll. `sheetvote spiral` numbers the windings of a window, but these numbers hold between neighbours, not from the middle of the scroll outwards. The middle line itself is an input: for seven of the 13 prize scrolls it was drawn by hand, for the other six, PHerc. 1447 among them, a program found it.
- The fit does not follow papyrus that is broken and folded. In our windows of PHerc. 813 and 826 only 56 and 62 % of the area of other people's patches lies on one winding: the windings of a fit are smooth, and they cut across the folds.
- A window of 1,500 slices is one fit, and its last 25 slices are its worst. Without `--windings` each window has a count of its own, and the counts of neighbours part: over the borders of our eight windows of PHerc. 1447 59 % of other people's patches keep their number ([border by border](docs/SPIRAL.md#where-two-windows-meet)). With it all windows take their numbers from one count over the whole height.
- Confirmed means *several tracings agree*, not *a human has checked*. The error that is left is in the tables.
- It cuts good papyrus too: with GrowPatch traces of PHerc. 332 nearly half of the area does not pass.

## Two fixes for villa

Two faults in the team's tools got in the way of this work: `vc_tomography` draws bands across the slice where two half-scans meet, and `vc_object_store` needs hours to take in new patches. We sent both to villa ([#3157](https://github.com/ScrollPrize/villa/pull/3157), [#3158](https://github.com/ScrollPrize/villa/pull/3158)); pictures and numbers are also in [villa/](villa/README.md).

## Related tools

Sheet switches get a lot of attention at the moment. These tools do something else about them than this one:

- [OneSheet](https://github.com/praysimanjuntak/onesheet) cuts traces by the sheet normals, grows patches from surface tracks and counts windings for a spiral fit. Its `link_windings.py` takes our patches as they are.
- [sheetwalk](https://github.com/musicowololo-source/sheetwalk) numbers and flattens every winding of 21 whole scrolls with minimum cuts, without a fit. `sheetvote spiral --windings` can take its numbers in place of our own count.
- [sheetstack](https://github.com/brilliantnodes/sheetstack) unrolls bands of a scroll sheet by sheet and publishes inputs for the spiral fit.
- [vesuvius-wraps](https://github.com/axquiles/vesuvius-wraps) and [turncount](https://github.com/YKZidan/turncount) number the windings of a scroll, [SpiraFolia](https://github.com/saksham-loonker/SpiraFolia) numbers and flattens them.
- [layerslip](https://github.com/cwklurks/layerslip) moves the part that slipped back onto its sheet instead of cutting it off, without a graphics card.
- [sheet-reseat](https://github.com/hayasheesh/vesuvius-sheet-reseat) does the same for GrowPatch patches with the team's winding-surface model, on a graphics card.
- [skipped-sheets](https://github.com/samvsnvsn/skipped-sheets), also ours, lists the sheets that a set of surfaces leaves out.

## Credits

- Surface predictions, scans, Lasagna fields, spiral datasets, hand-made sheets and fibres: [Vesuvius Challenge](https://scrollprize.org) (data CC BY-NC 4.0). The scans: G. Angelotti, S. Parsons, S. Johnson, E. R. Dal Prà, J. Rudolph, P. Tafforeau, A. Mirone, P. Henderson, H. Schilling, F. McDonald, D. Josey, Y. Nader, C. S. Parker, W. B. Seales, *Vesuvius Challenge - CT Scans of Herculaneum Papyri*, Vesuvius Challenge.
- The count of the windings: [lattice-unroll](https://github.com/mrwatts88/lattice-unroll) by Matt Watts (MIT); the links between patches: `link_windings.py` of OneSheet; middle lines of the scrolls: the hand-drawn ones that the team publishes, those of PHerc. 358, 800, 813 and 1203 by [Alexey Drobkov](https://github.com/AlexeyDrobkovStrikesBack/herculaneum-umbilici) (MIT), else found by [vesuvius-auto-umbilicus](https://github.com/laoniandisko/vesuvius-auto-umbilicus) (MIT); up to version 1.5.0 those of [yupengtang](https://github.com/yupengtang/vesuvius-3d-ink) (MIT). `sheetvote spiral` fetches these at fixed versions.
- The formula that puts the density map right: [sheetstack](https://github.com/brilliantnodes/sheetstack) by Brilliant Nodes (Apache 2.0).
- `--model-votes`: the [winding surface model v3](https://huggingface.co/scrollprize/winding_surface_model_v3) of the Vesuvius Challenge team, run with the network code of [TriGeoInk3D](https://github.com/laoniandisko/trigeo-ink-3d) by Xiang Lee (MIT). Both are fetched at fixed versions.
- `--windings`: made for and tried with the windings of [sheetwalk](https://github.com/musicowololo-source/sheetwalk) (code MIT, data CC BY-NC 4.0).
- Slip detectors: [OneSheet](https://github.com/praysimanjuntak/onesheet) by Pray Apostel, MIT; two functions are included unchanged with their licence.
- The independent judges: [pherc139-unrolled](https://github.com/AndreasHad04/pherc139-unrolled) (CC BY-NC 4.0) and [KOLLEMA](https://github.com/AndreasHad04/kollema) (MIT) by AndreasHad04, [ATLAS-15k](https://huggingface.co/datasets/Qualzz20/ATLAS-15k) and [ATLAS-30K](https://huggingface.co/datasets/Qualzz20/ATLAS-30K) by Qualzz20 (MIT).
- Ink model and labels of the reading test: [argus-v3](https://huggingface.co/ruiconte/argus-v3) by ruiconte (MIT) and [the labels of PHerc. 1447](https://huggingface.co/datasets/YoussefMoNader/ink-8um-pherc1447-surfaces) by YoussefMoNader (CC BY-NC 4.0).
- GrowPatch / VC3D and vc_tomography: [ScrollPrize/villa](https://github.com/ScrollPrize/villa).

The code is MIT. The patches are derived from Vesuvius Challenge data and are CC BY-NC 4.0. The code was written with AI assistance (Claude).
