# The plan of the spiral fits

What each input is, when it was decided, and what was known by then. The results are in [SPIRAL.md](SPIRAL.md).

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

Added on 26 December 2026, 11:13 UTC, about two hours before its first score. Known by then: SOCRK in all three windows (68.9, 81.0, 66.4 %), A in two; on PHerc. 1447, z 13000 to 14500, both fits (88.2 % with our patches, 25.3 % without); on PHerc. 800 A and OL:

- **SOCRX**: made after we had seen where SOCRK fails, at one place in the window at z 8000. Two sheets there carry the same number. `link_windings.py` takes one piece per number from every ray, so nobody notices, and the fitter is told distances that are wrong by one. SOCRX has the patches of SOCRK, but nothing is told across a place where the count contradicts itself: outwards along a ray the number has to grow from sheet to sheet, and where the next sheet carries the same number again the ray is cut, also when only another ray within 20 voxels saw it. On average every second ray meets such a place itself; with the places that only a ray close by has seen, 64, 80 and 91 % of the rays are cut (z 9900, 13400, 8000; these shares were added at 11:34 UTC). Otherwise as in `link_windings.py`: 30,000 rays, up to 12 pieces of each, at random.
- The window at z 8000 suggested the change, so its score there proves little. What counts is whether the other two windows hold, and PHerc. 800, where SOCRK and SOCRX both run and ATLAS-15k is the judge.

Added on 26 December 2026, 11:57 UTC, before any fit of this arm. Known by then: F in the first window (28.3 %, no better than A). Not known: SOCRX anywhere, and what follows here:

- **FS**: the team's automatic fibre traces. The 136 fibres of F are the ones that people drew. The [prize page](https://scrollprize.org/prizes) links to the [neural fibre tracer](https://github.com/ScrollPrize/villa/tree/main/vesuvius/src/vesuvius/neural_tracing/tracers/fibers), and what that makes of this scroll is published too: 229,201 [strips of sheet](https://dl.ash2txt.org/datasets/spiral_datasets/PHercParis4/fiber_strips/101526/) about 1 mm wide, each laid around one fibre by a second network. All strips that cross the window go into the fit as patches, as published (cut off 200 slices outside the window), the way ours do in S. The two networks learned from fibres and patches that people made on this very scroll, so this is the comparison at its strongest.

Added on 26 December 2026, 12:18 UTC, before any of these fits. The scores are the same as at 11:57:

- **PHerc. 1447, z 2500 to 16000**: the scroll below its reserved third, in nine windows of 1,500 slices, every one fitted from the input that the command below writes and nothing else. No fit knows of its neighbours, so there is a new judge besides ATLAS-15k: do the surfaces of two windows meet at the slice where the windows meet, and with the same difference of the winding numbers all around? The windings are told as in SOCRX. If that does not hold in the first two windows of Paris 4, as in SOCRK. All windings are to be published as tifxyz.

Added on 26 December 2026, 12:30 UTC. Known by then: SOCRK on PHerc. 800 (85.2 %; OL 68.4, A 32.0), UL in the first window of Paris 4 (70.6 %):

- **OL with 20,000 patches** on PHerc. 800. We had OneSheet grow 4,000 for the 1,500 slices. Its own tests used 13,600 to 25,900 for 1,000 slices, so part of its distance to ours may only be the number. The 4,000 stay in, 16,000 are added by the same command, and the windings are linked again.

Added on 26 December 2026, 13:15 UTC, before either of these fits. Known by then: SOCRX at z 8000 (67.9 %, SOCRK 66.4). Not known: SOCRX anywhere else, and what follows here:

- At z 8000 one hidden arc still makes the difference to the checked patches: 18 of its 61 points are right with SOCRX, on the other six arcs 106 of 108. The number of a winding cannot change along a sheet. So where several neighbouring sheets are cut at the same height and the same angle, the count has slipped there, not the patches, and the cut takes away the very thing that would have told the fit so. By the patches that people checked, five in six of the cuts that three or more neighbouring sheets share go through a patch that was right.
- **SOM**: the pieces of SOCRX, put together again where two or more of the ten nearest windings are cut at the same place in the same direction. **SOX**: no cut at all, the patches of SO with the windings told as in SOCRX. Both first at z 8000 only. That window suggested the change, so its score there proves little: what helps on the arc goes on to the other two windows and to PHerc. 800, and only what holds there goes into the command.

Added on 26 December 2026, 13:55 UTC, before any of these fits. Known by then: SOCRX at z 9900 (68.6 %) and z 8000 (67.9 %). Not known: SOCRX at z 13400, SOM, SOX, CMD, and what follows here:

- **CM4**: the command itself, in all three windows: what `sheetvote spiral PHercParis4` writes in the version that is being prepared (1.4.0), links as in SOCRX, nothing done by hand. It reads none of the files that the team made for this scroll's fit except the sheet normals: the windings are counted on tracks that it draws itself. There is a reason to expect more of it than of the arms above. At z 9900 the count changes on our patches 2,690 times when it is made on the team's tracks, and 793 times when it is made on our own; by the patches people checked, about two in three of these changes are wrong in both. Fewer wrong cuts, then, but how much that helps a fit is open.

Added on 26 December 2026, 15:10 UTC, before any of these fits. Known by then: SOCRX in all three windows (68.6, 81.5, 67.9 %) and SOX at z 8000 (71.8 %). Not known: SOM, CM4, and what follows here:

- SOX did help on the arc at z 8000 (53 of 61 points right, 18 with SOCRX), and lost another one (0 of 14, 13 with SOCRX). As planned it goes on to the other two windows and to PHerc. 800.
- **One window on every prize scroll that has enough ATLAS-15k patches to judge a fit.** PHerc. 800, 813, 826 and 1447 are named above. The rule for the others: the 1,500 slices below the reserved third with the most ATLAS-15k area, starting at a multiple of 500, wherever that is 10 cm² or more. That gives PHerc. 125 (z 8000), 358 (z 3500), 1203 (z 6000), 1218 (z 11000) and 1545 (z 8000), with 10 to 23 cm² each. PHerc. 191, 211, 257 and 268 have less than that. The input is what `sheetvote spiral` writes, nothing done by hand, and beside each the same fit without patches (**A**). Every window is reported, whatever comes out.

Added on 26 December 2026, 17:24 to 17:30 UTC, before any of these fits. Known by then: SOM at z 8000 (71.0 %), CM4 at z 9900 (62.1 %) and everything above. Not known: SOX, SOM and CM4 in the other windows, and what follows here:

- SOM did help on the arc at z 8000 too (47 of 61), and lost the same other one as SOX (0 of 14). It goes on to the other two windows as planned, after the fits named below.
- CM4 is 6.5 points behind SOCRX in the first window. The marks of people say why: of the distances that its rays tell over 4 to 7 windings, one in five is wrong. So we looked for a sign that gives such a place away, and found it on the ray itself: the number says one winding, the distance says two, or the other way round. A repeated number is only one case of that. When the ray also stops where number and distance differ by more than 0.6 windings, 99.6 % of the marked pairs that are still told are right, against 95 % with the rule of SOCRX (z 8000, 13400 and 9900, the last with both counts; seven in ten of the pairs stay). The patches that people checked say the same in another way. Two of them lie equally many windings apart on every ray that crosses both, whatever the count thinks; the share of pairs where it does not agree with itself falls from 0.4 to 0.15 % at z 9900 and from 1.65 to 1.56 % at z 8000.
- **SOCRW**: the patches of SOCRX, told with this rule. How far apart windings lie is measured twice, by the twelve steps around on the same ray and by the 40 closest steps of all rays, and both must say that the number is off: where the sheets have really come apart, all rays see the gap. **CM5**: the command itself with this rule, as it is to be in version 1.5.0, at z 9900.
- This rule cuts often. The rays of SOCRX reach over 70 windings (median, z 8000), those of SOCRW over 9. So there is a milder one beside it, which stops a ray only where a number repeats or where at least one more winding would fit in: **SOCRV** and **CM6**. By the marks it is nearly as good (99.3 % at z 8000, 92 % with the count of the command), by the checked patches it changes little (0.4 and 1.5 %).
- First z 8000 (SOCRW, SOCRV) and z 9900 (CM5, CM6), where the old rule fell short. The rule with the higher mean over these two goes to z 13400 and to PHerc. 800, which have no say in the choice, and then to the other prize scrolls.
- The marks that count windings picked this rule and its 0.6, and they are one of the three kinds of points in the score. So the differences of these arms will also be given without the marks, by arcs and fibres alone.

Added on 26 December 2026, 18:34 UTC, before any of these fits. Known by then: SOX at z 9900 (67.2 %) and z 13400 (80.9 %) and everything above. Not known: the four arms with the new rules, and what follows here:

- The fits of the prize scrolls also read the team's density map, which says how many windings one crosses per voxel. [sheetstack](https://github.com/brilliantnodes/sheetstack) (Brilliant Nodes, published on 26 December) found that this map shows 1.1 to 1.6 windings for each one there is, and gives a formula that puts it right. We held both against our own patches, on half a million steps from one winding to the next in each of two scrolls. PHerc. 1447, z 13000: the map shows 1.22 windings for one, with the formula 1.02. PHerc. 800, z 11000: 1.38, with the formula 1.15. The median gives 1.15 and 0.98, 1.28 and 1.08. So we can confirm it. A fit that believes the map packs the windings too tightly wherever no patch tells it otherwise.
- **PHerc. 800 again with the corrected map**, once with the patches of SOCRX and once without patches (A), everything else as before. If the fit with patches does not get worse, the same goes for PHerc. 1447, z 13000, and the command corrects the map from version 1.5.0 on. Paris 4 is not touched by this: its fits read the winding inference and not this map.

Added on 26 December 2026, 18:46 UTC, before any fit with the corrected map or the new rules for the rays was scored:

- **A second judge for the prize scrolls.** [KOLLEMA](https://github.com/AndreasHad04/kollema) (Andreas Hadjinicolaou, MIT, version 1.2) numbers the sheets in crops of 40 papyri with the winding surface model v3, and publishes pairs of points: two on one sheet, up to some hundred voxels apart, or one on each of two sheets that touch. ATLAS-15k asks whether a patch stays on one winding. These pairs also ask whether the next sheet lies on the next winding. Our patches know nothing of them, nor of that model. The numbers have errors of their own: by ATLAS-30K 0.6 % of the pairs on one sheet lie on two, as their author says, and jumps remain. Our windows hold 9,000 to 39,000 pairs each, those on PHerc. 826 and 1203 none.
- Rule: every point gets its place between the two windings of the fit around it. A pair on one sheet is right if the fit puts both points on the same winding, a pair on touching sheets if it puts them one winding apart, both to within half a winding.
- Known by then, right pairs on one sheet inside a crop, on one sheet over two crops, on touching sheets: PHerc. 1447, z 13000: no patches 66.9, 44.6, 90.9 %, SOCRX 96.1, 94.1, 96.8 %. PHerc. 800: OL with 4,000 patches 84.9, 81.7, 92.8 %, OL with 20,000 patches 86.4, 84.3, 92.6 %, SOCRX 94.3, 93.1, 92.1 %. All windows are to be judged this way too, whatever comes out.

Added on 26 December 2026, 19:19 UTC. Known by then: SOCRW at z 8000 (66.1 %, SOCRX 67.9), CM5 at z 9900 (62.5 %, CM4 62.1), and what the third judge says about the two windows named below. Not known: SOCRV, CM6, any fit with the corrected map, and any other window of a prize scroll:

- **A third judge for the prize scrolls.** [ATLAS-30K](https://huggingface.co/datasets/Qualzz20/ATLAS-30K), the successor of ATLAS-15k, came out on 22 December with twice as many patches. We put its patches on the surfaces that the fitter writes out, with villa's rule (within 0.45 windings and 6 voxels of one winding). The same program on ATLAS-15k gives villa's own number to within 5 points. PHerc. 1447, z 13000: 42 % without patches, 94 % with SOCRX. PHerc. 800: 22 % without patches, 68 % with OneSheet's 20,000, 79 % with SOCRX. Every other window will be judged by all three wherever they have patches or pairs in it.
- If neither of the two new rules for the rays does better than the old one, over the two windows together (65.0 % for SOCRX and CM4), the old one stays.

Added on 26 December 2026, 19:46 UTC:

- **The old rule stays.** Over the two windows together the strict rule (SOCRW, CM5) reaches 64.3 %, the milder one (SOCRV, CM6) 65.0 and the old one (SOCRX, CM4) 65.0. By arcs and fibres alone: 1.8 points less than the old rule in both windows for the strict one, 0.1 more and 0.6 less for the milder one. The marks had promised much more. They judge what is told, and there both new rules are right: at z 9900 with the count of the command, 98.5 and 91.8 % of the marked pairs that are still told are right, against 89.4 %. But the rays reach over 5 and 25 windings instead of 38 (median), and the fit seems to need the far ones.
- So the other windows of the prize scrolls run as version 1.4.0 writes them, with the density map as it is or corrected, whichever the test on PHerc. 800 decides.

Added on 26 December 2026, 21:07 UTC:

- **The density map is put right from now on.** PHerc. 800 without patches, map as published and corrected: 32.0 and 33.5 % of the ATLAS-15k area on one winding (+1.5 points, -2.0 to +4.1), 22 and 26 % of ATLAS-30K, right pairs of KOLLEMA 55, 42, 73 % and 59, 45, 87 %. Sheets that touch lie 1.28 windings apart in the first fit and 1.07 in the second (median). With our patches (SOCRX): 85.4 and 85.4 % (+0.0 points, -0.3 to +0.3), 79 and 80 %, 94, 93, 92 % and 94, 93, 92 %; touching sheets 0.86 and 0.86 windings apart. So the fit with patches does not get worse, and as planned the command corrects the map from version 1.5.0 on, and the other windows of the prize scrolls run with the corrected map. PHerc. 1447, z 13000, is to be run again with it, and so are SOX and OneSheet's 20,000 patches on PHerc. 800, so that every table compares fits with the same map.

Added on 26 December 2026, 21:20 UTC. Known by then: SOM in all three windows (69.4, 80.8 and 71.0 %) and everything above:

- **SOM has the best mean of our inputs, 73.8 %.** Against the checked patches it is +5.5 points (+2.6 to +8.4), by arcs and fibres alone +3.3 (-0.7 to +6.9). Against SOX it is +0.4 (-0.5 to +1.6) and against SOCRX +1.1 (-3.4 to +3.8), which is within chance. So the command stays as it is and goes on writing SOCRX.
- What SOX and SOM have in common is that they trust the count less than SOCRX does: it tells the fit how far apart sheets lie, but it no longer decides everywhere where a patch ends. SOX does not even need the cut, only the rays that come out of it. So SOX on PHerc. 800, planned above, gets a second meaning. If whole patches do better there than cut ones, with the 95 % interval above zero, the command will leave the patches whole from the next version on. If not, it keeps cutting them.

Added on 26 December 2026, 22:15 UTC. Known by then: FS at z 13400 (62.8 %).

- The team's automatic strips stay behind our patches in the second window too, 17 points over both (+13.5 to +21.1). Their fit of the third window comes last in the queue, after those of the prize scrolls.
- Tried for the count: every confirmed patch votes that all its vertices share a winding (third row of the table of the tracks in [SPIRAL.md](SPIRAL.md)). By the fibres the count gets a little better, by the marks worse. No fit was run with it, and the command does without.

Added on 26 December 2026, 23:43 UTC. Known by then: PHerc. 1447 at z 11500 (89.1 %) and z 7000 (82.8 %), and everything above. No fit with another middle line has been run.

- **The middle line lies beside the middle in places.** Every count and fit of a prize scroll so far took the lines that yupengtang published for all 13. In the slices they miss the innermost windings in parts of some scrolls. For seven of the 13 (125, 211, 358, 800, 813, 826, 1203) the team has drawn its own lines (`representations/umbilicus` in the open data), and in all 21 slices looked at (six scrolls), those lie in the core or at its edge. In our windows the two are 1,000 to 1,600 voxels apart in PHerc. 813, up to 1,500 in PHerc. 826 and 100 to 430 in PHerc. 125, 358, 800 and 1203; sheets lie 13 to 20 voxels apart. For the other six there are the lines that [vesuvius-auto-umbilicus](https://github.com/laoniandisko/vesuvius-auto-umbilicus) finds by itself. They lie in the core or at its edge in PHerc. 1447, 1545 and 1218, where the old ones are up to 950 voxels away (PHerc. 1545 at z 8000, PHerc. 1447 at z 8500 to 9300).
- From now on every window is counted and fitted with the team's line, and with the automatic one where the team has none. PHerc. 1447 is counted again from z 8500 to 11500, then in the other windows where the lines differ. Its window at z 8500 is fitted with both lines, to see what the line is worth.
- PHerc. 800 starts over with the team's line: without patches, with OneSheet's 20,000 and with ours, the last two on the same count of the windings, the one that the command makes. The numbers above stay as they are.

Added on 27 December 2026, 00:17 UTC. Known by then: SOX on PHerc. 800 with the corrected map (83.4 %), and everything above. No fit with the new middle lines has a score yet.

- **The command keeps cutting the patches.** On PHerc. 800, with the same map and the same told windings, whole patches (SOX) reach 83.4 % and cut ones (SOCRX) 85.4: 2.0 points less, 95 % interval -3.1 to -1.0. ATLAS-30K 79 and 80 %, KOLLEMA 94, 92, 92 % and 94, 93, 92 %. By the rule of 21:20 the whole ones needed an interval above zero; it lies below.
- **OneSheet's patches and ours together (UL) in the other two windows of Paris 4.** They made the best score of the first one (70.6 %). OneSheet's command grows 13,600 patches in each window, then both sets are cut and linked on the count of the team's tracks, all as in the first window. They count as better than ours alone if UL against SOCRX lies above zero over the three windows, with its whole 95 % interval.
- **OneSheet's 20,000 patches on PHerc. 813 and 826** (arm OL20), next to ours and to a fit without patches. OneSheet's command grows them and its own tool links them, but on our count of the windings and with the team's middle line: left alone, the tool looks for the middle by itself, lands 500 to 900 voxels beside it in PHerc. 813 and cannot tell which way the windings run. In PHerc. 800 both sets are linked on one count for the same reason. Ours is ahead if the interval of SOCRX against OL20 lies above zero; every window is reported.

Added on 27 December 2026, 03:10 UTC. Known by then: the command alone in two windows of Paris 4 (62.1 and 78.3 %), six windows of PHerc. 1447, and how sheetstack's patches do by the ATLAS-15k judge (next lines). None of these fits has a score.

- **sheetstack's input.** [sheetstack](https://github.com/brilliantnodes/sheetstack) 1.1.0, published this night, comes with inputs for the spiral fit of 22 scrolls, and its author has no graphics card to run the fit. Two of them cover windows that are fitted here: PHerc. 800, z 11000 to 12500 (2,936 patches, 7,055 notes that count windings), and Paris 4, z 13400 to 14400 (1,794 patches, 3,519 notes). They get a fit each (arm SS), as published, with everything else as in the other fits of the window: middle line, normals, density map put right, no shell in PHerc. 800. As patches they are better than ours in PHerc. 800: 0.9 % of the pairs of points on different sheets at 565 cm² without repeats, ours 3.0 % at 613 cm² and 1.4 % at 267 cm².
- **sheetstack's patches and ours together** (SU) in the same two windows: both sets cut and linked on the count that the window has already. Better than ours alone if the whole 95 % interval of SU against SOCRX lies above zero, in each window by itself.

Added on 27 December 2026, 03:56 UTC. Known by then: everything above, and two fits without patches in PHerc. 1447 (21.2 % at z 5500; 27.6 % at z 13000 with the density map put right). The fit of this entry has no score.

- **The team's winding model votes in the count** (arm CMV, Paris 4, z 8000 to 9000, the window where our patches fail in one place). So far the count of the windings hears nothing but the traced lines of papyrus: lines that cross, lines that touch, and rays outwards from line to line. The team's [winding model, version 3](https://huggingface.co/scrollprize/winding_surface_model_v3), numbers the sheets inside a cube of 192 voxels by itself. 1,000 cubes at random places, which hold a fifth of the traced points of the window, give 1.55 million votes of the kind "these two pieces of line lie two windings apart"; each weighs 2, a crossing weighs 8. By the marks set by people, which neither side has seen, the count is then right for 95.5 % of the pairs instead of 86.1; fibres 74.7 and 75.2 %, arcs 100 and 100 %. A better count need not make a better fit: the strict rule for told windings did not. So the same patches are cut and linked on this count, and CMV is held against CM4, the command as it is. The votes come into the command if CMV is ahead with its whole 95 % interval; if not, the result is reported and they stay out.
- **PHerc. 1447, z 7000 to 8500.** Here the count drifts away from those of its neighbours by several windings. If there is time, this window gets a count with votes and a second fit, whatever CMV shows, and both fits are reported. ATLAS-15k and ATLAS-30K judge it. KOLLEMA takes its numbers from the same winding model, so with votes it is no longer an independent judge.

Added on 27 December 2026, 05:10 UTC. Known by then: everything above; the command alone (CM4), 73.5 % at z 8000 and so 3.0 points ahead of the checked patches over the three windows (1.2 to 5.0); the fibre strips (FS), 65.5 % there; sheetstack's input (SS), 75.8 % on Paris 4 and 85.2 % on PHerc. 800. No fit with votes of the winding model has a score.

- **The votes of the winding model in the other two windows of Paris 4 too.** 1,100 cubes at random places in z 9900 to 10900 and in z 13400 to 14400, weight 2, the count on our own tracks, all as at z 8000. Both windows are fitted whatever the first one shows. The rule is the one of 03:56, now over all three windows: the votes come into the command if CMV is ahead of CM4 with its whole 95 % interval.

Added on 27 December 2026, 05:34 UTC. Known by then: everything above, and nothing about a fit with votes of the winding model.

- **The team's fibre strips and our patches as one input (CMVF).** CMV already joins our patches and the winding model. The other published input is the fibre traces. The strips of FS, every fourth node of them, are cut on the count of CMV, and pieces and strips are linked and numbered together, as OneSheet's patches and ours are in UL. All three windows of Paris 4 are fitted whatever the first one shows. The strips add something if CMVF is ahead of CMV with its whole 95 % interval over the three windows; every window is reported.

06:09 UTC, before the fit of CMVF starts; what is known: how the cut strips lie, nothing about any fit with votes or with strips and patches together:

- **In CMVF the strips go in as patches only; what the fit is told stays as in CMV.** With pieces and strips numbered together the count seems to contradict itself 17 times on every ray (2.2 times without the strips), and the rays are cut to bits. The reason is where the strips lie. Those that run along the winding are 0.8 voxels (8 µm) further out than our patch of the same number, in the median, and 85 % of them are within 4 voxels of it. Those that run up the scroll are 3.4 voxels (33 µm) further out, one in ten 8.5 or more: they follow the fibres on the back of the sheet. A ray takes two pieces with one number for two sheets when they are more than 8 voxels apart.
- **Upright strips are moved 4 voxels towards the middle of the scroll** (06:23 UTC, still before the fit). villa knows about the two faces: its setting for fibres that run up the scroll (`pcl_vertical_fiber_radial_offset_voxels`, off by default) says 4 voxels, and that number is used here. An upright strip is one with at least 0.8 of its length in z, villa's own rule. After the move 72 % of them lie within 4 voxels of our patch of the same number, before it 50 %. The same in all three windows.

Added on 27 December 2026, 07:15 UTC. Known by then: CMV in one window of Paris 4 (z 8000: 77.6 %, 4.1 points more than CM4, 95 % interval 1.7 to 7.1); PHerc. 800 with the team's middle line and one count for all (ours 85.9 %, sheetstack's input 85.2: +0.7, -1.4 to +2.9, so they are level). Not known: CMV in the other two windows, CMVF, any fit of PHerc. 1447 with votes.

- **PHerc. 1447, z 8500 to 10000, gets a count with votes of the winding model as well**, 1,500 cubes, weight 2, like z 7000 to 8500. Both windows are fitted with and without the votes, and all four fits are reported. Two questions: does more of the area of ATLAS-15k and ATLAS-30K lie on one winding, and do the numbers of the two windows drift apart less where they meet, at z 8500? The second one needs no judge. Without votes the counts there step by six windings between the inner and the outer part.
- PHerc. 1447, z 14500 to 16000, is fitted with the automatic middle line only. Its count with the older line exists and is not fitted.

Added on 27 December 2026, 07:41 UTC. Known by then: everything above, and OneSheet's patches and ours together at z 13400 (UL: 81.3 %, ours alone 81.5). Of the arm of this entry nothing is known:

- **The checked patches with the same help (VL).** Our arms differ from V in two things: the patches, and the windings that the fitter is told. Nobody has given the checked patches the second one, so our lead over them may come from the count alone. An AI model that was asked to read this repository like a judge found that gap. VL has the checked patches, whole, as people left them, and 30,000 rays of windings told through them, by the link step and the rule for rays of `sheetvote spiral`, on the count of CMV, the best count we have. All three windows of Paris 4 are fitted whatever the first one shows. Two questions: does the count help patches that people checked (VL against V)? And do patches that nobody looked at keep up when both get the same help (CMV against VL)? Both differences are reported with their intervals. We expect VL to be ahead of V.

Added on 27 December 2026, 09:25 UTC. Known by then: everything above; the window of PHerc. 1447 at z 8500 with the better middle line (91.1 %, with the older line 88.3); how right the counts below are by the marks of people. Not known: any fit with sheetwalk's numbers, and CMV at z 9900 and 13400.

- **sheetwalk's windings in place of our count (WK).** [sheetwalk](https://github.com/musicowololo-source/sheetwalk) published on 24 and 25 December every winding of 21 whole scrolls as numbered surfaces, all 13 prize scrolls among them. We saw it only today. It counts with rays and minimum cuts, we count with traced lines, so these are two independent ways to the same number. By the marks of people, which neither has seen, in % right at z 9900 / 13400 / 8000: places on one winding, sheetwalk 95 / 99 / 100, our count 99 / 100 / 100; fibres 64 / 78 / 67 and 72 / 76 / 75; marks from sheet to sheet 93 / 99 / 97 and 82 / 100 / 86. Ours follows a sheet better, sheetwalk counts better across the sheets. WK has our patches, cut and numbered by sheetwalk's windings, and 30,000 rays told through them; no count of our own. All three windows of Paris 4 are fitted whatever the first one shows. If the whole 95 % interval of WK minus CM4 lies above -3, the numbers may come from there: then the input for a whole prize scroll costs minutes and no graphics card, and we publish such inputs.
- **Both counts as one (JN).** Our traced lines are counted again, with the votes of the winding model as in CMV and with two million votes of sheetwalk's windings: pairs of points on our lines, at most 120 voxels and five windings apart, weight 2 like the others. Patches, cut, links and rays as in CMV. All three windows again. The joint count is better if the whole interval of JN minus CMV lies above zero.
- Given up for these two: the windows of PHerc. 1447 above z 16,000. sheetwalk covers that scroll from end to end already, and by the same foreign patches its surfaces lie closer to the sheets there than our fits do, with as few wrong numbers. The hours go into the arms above.

Added on 27 December 2026, 09:35 UTC. Known by then: everything above, and CMV at z 9900 (62.8 %, CM4 62.1). OneSheet has meanwhile [published](https://github.com/praysimanjuntak/onesheet/blob/bcd32d2a878bc2111a65d4cd122cd54badf231a7/docs/unwrapping.md#evidence-from-fits) the test that VL is: patches that people checked gain 6.7 points from its count and are then level with its automatic ones. VL stays in the list, with our count, after the arms below. Not known: any fit of WK, JN or WS.

- **The published patches with sheetwalk's numbers (WS).** WK takes every tracing of a window, about 9,000 of them, as `sheetvote spiral` makes them in a quarter of an hour. The release has fewer and larger patches (arm S: 1,780, 2,044 and 1,791 in the three windows of Paris 4), but it has them for the full height of all 13 prize scrolls, and so has sheetwalk its windings. WS joins the two. All three windows. If the whole 95 % interval of WS minus V, the checked patches, lies above -3, we publish such an input for every prize scroll from end to end.
- **PHerc. 800, z 11000 to 12500, with sheetwalk's numbers (WK)**, beside the four inputs that were fitted there. ATLAS-15k, ATLAS-30K and KOLLEMA judge.
- **One window in each of seven more prize scrolls** (PHerc. 125, 358, 813, 826, 1203, 1218, 1545) is counted and ready. The card has time for one fit in each before the submission. They get the numbers that do better on Paris 4: sheetwalk's if WK is ahead of CM4 in the mean of the three windows, our own count if not. Every one of them is reported.

Added on 27 December 2026, 11:13 UTC. Known by then: everything above, and WK at z 9900 (70.6 %; CM4 62.1, the checked patches 57.3). Not known: any other fit of WK, JN or WS.

- **One count through two windows of PHerc. 1447.** Eight windows of this scroll are fitted, each with a count of its own. A patch that crosses the border between two windows should have the same number on both sides, up to one whole number for the whole border. At z 7000 only 39 % of 131 foreign patches do. At z 8500 it depends on the side of the scroll: the two counts differ by two or three on one side and by nine or ten on the other, so no shift can join them. In sheetwalk's windings, which run through the whole height, 96 to 100 % of the same patches keep their number at each of the seven borders. So the windows z 5500 to 7000 and z 7000 to 8500 are fitted once more, with the same patches, now cut and numbered by sheetwalk's windings (WK), and both with the better middle line. Reported whatever comes out: the share of ATLAS-15k's and ATLAS-30K's patches that keep their number across z 7000, and the share of the judge's area on one winding in both windows (with our own counts 90.1 and 82.8 %). It worked if at least 90 % keep their number and neither window loses more than three points.
- **Order on the card:** WS, these two windows, PHerc. 800 and the seven further scrolls come before JN. JN stays in the plan with its rule.

Added on 27 December 2026, 11:48 UTC. Known by then: everything above, WK at z 13400 (80.8 %; CM4 78.3, the checked patches 73.5) and WS at z 9900 (67.9 %). Not known: WK and WS at z 8000, WS at z 13400, any fit with sheetwalk's own patches.

- **sheetwalk's own patches (WW), the control for WK.** If its numbers do so much, are our patches needed at all? sheetwalk publishes patches for the spiral fit too, cut from the sure parts of its windings: about 880, 700 and 850 of them reach into the three windows of Paris 4. WW has these in place of ours, told by the same numbers through 30,000 rays drawn in the same way. Nothing else differs, except that their grid is brought from 36 to 20 voxels, as all other patches here have it. All three windows. Our patches add something if the whole 95 % interval of WK minus WW lies above zero. If it lies below, sheetwalk's input alone is the better one, and we say so. These three fits come before the seven further scrolls.
- **The other six windows of PHerc. 1447 with one count**, after the seven further scrolls and before JN, if the two windows announced at 11:13 pass their test. Every window is reported.

Added on 27 December 2026, 13:37 UTC. Known by then: everything above, WK and WS in all three windows of Paris 4 (76.5 and 75.4 % in the mean, the checked patches 68.3). Not known: any fit with sheetwalk's own patches, and PHerc. 800 with WK, which is being fitted.

- **A whole-scroll file as anybody gets it (WZ).** WS has passed its rule: it is 5.0 to 9.5 points ahead of the checked patches. So every prize scroll now gets such an input from end to end, in the release `spiral-v1`. These files have fewer rays than the inputs that were fitted, 10,000 for 1,500 slices in place of 30,000 for a window. Therefore one window is fitted from such a file: `PHerc0800_spiral.zip`, downloaded from the release, slices 11,000 to 12,500, with the settings and the judges of the other fits there. If it comes out more than 3 points below the same window with WK, all files are made again with three times as many rays. It is reported whatever comes out. It runs right after the control (WW).

Added on 27 December 2026, 14:22 UTC. Known by then: everything above, and PHerc. 800 with WK (87.8 %). Not known: any score of WW or of what follows.

**VW: the checked patches with sheetwalk's numbers, the second control of WK.** WK is 8.2 points ahead of the checked patches, but V is told no windings, so two things are in that difference: the patches and the numbers. VW gives the checked patches what WK gives ours. They are masked and lose one vertex at every edge, as the fitter does by itself, then they are cut where sheetwalk's windings change, linked, and told through 30,000 rays. Only the patches differ from WK. All three windows, after the seven further scrolls and before JN. Ours are the better patches for the fit if the whole 95 % interval of WK minus VW lies above zero. They are as good as checked ones if its lower end lies above -3 points. If the whole interval lies below zero, the checked ones are better, and we say so.

Added on 27 December 2026, 21:26 UTC. Known by then: everything above, all scores of WK, WS, WW and VW, and the seven further scrolls. Not known: any fit that has fibre strips and winding numbers together.

- **WKF: the team's automatic fibre strips added to WK.** On the hidden fibres the strips alone (FS) are ahead of everything we fitted (48, 57 and 58 %, WK 41, 51 and 49); on the hidden arcs and winding marks they are far behind. Here the two are put together. The strips of the window are cut where sheetwalk's windings change, and those that run up the scroll are moved 4 voxels inwards, the number in villa's own setting for such fibres. The largest of them join the patches of WK until they make up half of the fitter's draws. The told windings stay those of WK. All three windows of Paris 4, one fit each, after the windows of PHerc. 1447. Better than WK only if the whole 95 % interval of WKF minus WK lies above zero. It is reported whatever comes out, and it takes the place of CMVF.

Added on 27 December 2026, 21:45 UTC. Known by then: everything above. Not known: any score of WKF.

- **WK and the checked patches (V) a second time.** The lead of 8.2 points rests on one seed in each window; only V at z 9900 has two. WK is fitted once more with seed 2 in all three windows, V at z 13400 and 8000. From then on the tables hold the means of both seeds and the lead is computed from these means, also if it comes out smaller. These five fits come after WKF.

Added on 28 December 2026, 00:01 UTC. Known by then: everything above, and WK in the seven further scrolls and in six windows of PHerc. 1447. Not known: any score of WKF, and any fit with other rays than the team's.

- **Better rays for the fit: WR, and what two programs agree on: WJ.** In every fit above the fitter also reads the rays of the team's winding inference: 256,000 pairs of windings a step, against about 2,000 told pairs of ours. By [sheetwalk's test](https://github.com/musicowololo-source/sheetwalk) on rows that people counted, 86.7 % of such pairs are right, so the fit is told a good many wrong ones; for its own count it is 93.5 %, and it publishes that count in the same file format. **WR** is WK with sheetwalk's rays in the place of the team's, and nothing else changed. **WJ** asks a third program. [vesuvius-wraps](https://github.com/axquiles/vesuvius-wraps) 1.1.0 has numbered the three windows from the same surface prediction without knowing sheetwalk's numbers. By its own test on Paris 4 the two say the same for 92.9 % of the pairs, and then 97.9 % are right. In WJ our patches are cut where either count changes, sheetwalk's rays are split where the two part, and only the rest is told to the fit, through the rays and through the 30,000 told ones. All three windows, one fit each, after WKF and before JN. Better than WK only if the whole 95 % interval of the difference lies above zero. Reported whatever comes out.
- **What was looked at before.** At z 9900 we asked three counts at the hidden marks. On the arcs the number is right at 95 % of the points with sheetwalk, 84 % with vesuvius-wraps, 94 % with its joined count of both; on the winding marks at 93, 90 and 85 %. The joined count was not better than sheetwalk's, so WJ takes what they agree on. Nothing else was chosen by these marks. sheetwalk's weights were chosen on slices 8,448 to 11,520 of this scroll, and vesuvius-wraps looked at 8,192 to 9,216 while it was made.

Added on 28 December 2026, 02:15 UTC. Known by then: everything above, and WKF in all three windows (71.2, 83.9 and 78.4 %, 1.4 points ahead of WK, 0.3 to 2.5). Not known: any score of WR and WJ, and any fit with the patches named here and sheetwalk's numbers.

- **Everything together: WKA.** WKF, and beside it the 13,874, 13,957 and 13,931 patches that OneSheet's program grew and checked in each window. They are cut where sheetwalk's windings change, like ours, and the told windings are drawn anew over our pieces and theirs. The strips are those of WKF. All three windows, one fit each, after WR and WJ and before JN. Better than WKF only if the whole 95 % interval of WKA minus WKF lies above zero. Reported whatever comes out.

<!-- ledger -->
## What became of each

State of 28 December 2026, 08:41 UTC. Three numbers are the shares of hidden points on the right winding in the windows of Paris 4 at z 9900 / 13400 / 8000, in %; a dash means that this window was not fitted. In the prize scrolls it is the share of the ATLAS-15k area on one winding. "Not fitted" says that there was no score by then. No score was left out. On 27 December at 16:03 UTC the memory of the machine was full and three fits stopped; they went on from their last checkpoints: WW at z 8000 from step 24,000 of 30,000, WK of PHerc. 826 and 813 from steps 9,000 and 8,000.

| named | what | what became of it |
|---|---|---|
| 26 Dec 00:28 | S, V, SL | **S** 53.4 / 72.4 / 67.8, **V** 56.6 / 73.5 / 74.6, **SL** 58.4 / – / –. SOL took the place of SL |
|  | seeds 2 and 3 | a second seed for S and V at z 9900 (the cells hold the mean), no third one. Everything else has one seed in a window |
| 01:30 | SO, SOL | **SO** 59.4 / 70.5 / 72.7, **SOL** 63.7 / 75.6 / 69.1 |
| 02:41 | SK, SOK | **SK** 62.7 / – / –, **SOK** 67.2 / – / –. SOCRK did better at z 9900 and went on |
|  | PHerc. 800 | no patches 32.0 %, OneSheet's 4,000 68.4 %, OneSheet's 20,000 74.8 %, SOCRK 85.2 %, ours 85.4 %. Not fitted: the team's tracks alone, OneSheet's patches without counted windings |
| 03:56 | F, VSO | **F** 28.3 / – / –, **VSO** not fitted. F is no better than no patches at all (30.9 at z 9900), so it stopped there |
| 04:44 to 06:30 | SOCL, SOCR, SOCRK | **SOCL** 68.1 / 81.3 / –, **SOCR** 67.6 / – / –, **SOCRK** 68.9 / 81.0 / 66.4. SOCRK, the best of them at z 9900, went on to the other window and to PHerc. 800 |
| 05:24, 06:30 | PHerc. 1447, z 5500 and 13000 | with SOCRX, which had taken the place of SOCL and SOCR: 90.1 % and 88.5 %, no patches 21.2 % and 25.3 %. The known text was read at z 13000 and 11500 ([here](SPIRAL.md#can-one-read-on-it)) |
| 08:43 | CMD | not fitted. CM4 is the same with the next version of the command |
|  | GL, GCL | not fitted, though the input lay ready. So it stays open whether our cut helps OneSheet's patches too |
|  | UL | **UL** 70.6 / 81.3 / – |
| 09:54, 27 Dec 00:17 | PHerc. 813 and 826 | PHerc. 813: no patches not fitted, OneSheet's 20,000 not fitted, ours not fitted, ours, numbered by sheetwalk 56.2 %; PHerc. 826: no patches not fitted, OneSheet's 20,000 not fitted, ours not fitted, ours, numbered by sheetwalk 62.3 % |
| 11:13 | SOCRX | **SOCRX** 68.6 / 81.5 / 67.9 |
| 11:57 | FS | **FS** 53.3 / 62.8 / 65.5 |
| 12:18 | PHerc. 1447, z 2500 to 16000 | 8 of nine windows, missing: z 14500 ([all of them](SPIRAL.md#prize-scrolls)). Not fitted for z 14500: the hours went into WK, WS and JN |
| 13:15 | SOM, SOX | **SOM** 69.4 / 80.8 / 71.0, **SOX** 67.2 / 80.9 / 71.8. SOX on PHerc. 800: 83.4 %, SOM not |
| 13:55 | CM4 | **CM4** 62.1 / 78.3 / 73.5 |
| 15:10, 27 Dec 09:35 | one window on five more prize scrolls | PHerc. 125: ours not fitted, ours, numbered by sheetwalk 63.9 %; PHerc. 358: ours not fitted, ours, numbered by sheetwalk 78.7 %; PHerc. 1203: ours not fitted, ours, numbered by sheetwalk 76.6 %; PHerc. 1218: ours not fitted, ours, numbered by sheetwalk 66.3 %; PHerc. 1545: ours not fitted, ours, numbered by sheetwalk 74.3 %. No fits without patches there |
| 17:24 | SOCRW, SOCRV, CM5, CM6 | **SOCRW** – / – / 66.1, **SOCRV** – / – / 68.1, **CM5** 62.5 / – / –, **CM6** 61.9 / – / –. Together no better than the old rule, so they went no further |
| 18:34, 21:07 | the density map put right | PHerc. 800: no patches 33.5 %, ours, whole 83.4 %, ours 85.4 %. PHerc. 1447, z 13000: no patches 27.6 %, ours not fitted |
| 22:15 | whole patches vote in the count | the count did not get better, so no fit |
| 23:43 | better middle lines | PHerc. 1447, z 8500: with the old line 88.3 %, with the new one 91.1 %. PHerc. 800 with the team's line: no patches 34.7 %, OneSheet's 20,000 75.9 %, ours 85.9 % |
| 27 Dec 03:10 | SS, SU | **SS** – / 75.8 / –, **SU** not fitted. On PHerc. 800: SS 85.2 %, SU not fitted |
| 03:56, 05:10 | CMV | **CMV** 62.8 / 80.1 / 77.6. Ahead of CM4 with its whole interval over the three windows, so the votes came into the command, as `--model-votes` |
| 03:56, 07:15 | PHerc. 1447 with votes in the count | z 7000: with not fitted, without not fitted; z 8500: with not fitted, without 91.1 %. The counts with votes for these two and for z 10000 were stopped at 09:27: the hours went into WK, WS and JN |
| 05:34 | CMVF | **CMVF** not fitted |
| 07:41 | VL | **VL** not fitted. OneSheet has [published](https://github.com/praysimanjuntak/onesheet/blob/0147132f66068e2928b7fad8dbc8d1a2735affbb/docs/unwrapping.md#evidence-from-fits) the same test with its own count: 66.7 / 77.6 / 79.9 |
| 09:25 | WK, JN | **WK** 70.6 / 80.8 / 78.0, **JN** not fitted. JN was put off on 28 December at 04:04: the graphics card went to other work |
| 09:35 | WS | **WS** 67.9 / 79.4 / 78.9. Ahead of V with its whole interval (5.0 to 9.5), so such inputs for whole prize scrolls are [published](DATASET.md#whole-scrolls-ready-for-the-spiral-fit) |
| 09:35 | PHerc. 800 with the numbers of sheetwalk | ours 85.9 %, ours, numbered by sheetwalk 87.8 % |
| 09:25 | PHerc. 1447 above z 16,000 | given up, see there |
| 11:13 | one count through two windows of PHerc. 1447 | z 5500: 90.3 %, z 7000: 85.4 % (with counts of their own 90.1 % and 82.8 %). Across the border 125 of 131 patches that no fit has read keep their number (95 %), with counts of their own 49 (37 %; the announcement says 39, which takes the best shift for each of the two sets by itself). The rule is met, so the other six windows follow |
| 11:48 | WW | **WW** 62.1 / 78.0 / 76.5. WK is ahead of it by 4.3 points, the whole interval (2.8 to 6.0) above zero, so our patches add something. By arcs and fibres alone WW is level with the checked patches (0.1 behind, 2.8 behind to 2.7 ahead) |
| 11:48 | PHerc. 1447, the other six windows with one count | z 4000: 93.1 %; z 8500: 90.2 %; z 10000: 93.5 %; z 11500: 91.4 %; z 13000: 88.0 %. z 2500, where ATLAS-15k has no patch: 95.7 % by ATLAS-30K (own count 94.7 %) |
| 13:37 | WZ: PHerc. 800 from the published file | 85.8 %, the input for the window alone (WK) 87.8 %. 2.0 points behind (1.2 to 3.0), less than the 3 of the rule, so the files stay as they are |
| 14:22 | VW | **VW** 66.0 / 79.1 / 80.2. WK is ahead by 1.3 points, 0.5 behind to 3.2 ahead: by the rule our patches are as good as the checked ones. In the last window the checked ones are ahead (by 2.2, 0.0 to 4.2). At 18:02 UTC, before any score of it, it was put ahead of the scrolls and windows that had not begun |
| 21:26 | WKF | **WKF** 71.2 / 83.9 / 78.4. Ahead of WK by 1.4 points, the whole interval (0.3 to 2.5) above zero, so by the rule it is better. The gain is on the fibres: by arcs and winding marks alone the two are level (WKF 0.5 behind, 2.1 behind to 1.2 ahead) |
| 21:45 | WK and V with a second seed | not fitted: on 28 December at 04:04 the graphics card went to other work |
| 28 Dec 00:01 | WR, WJ | **WR** 70.5 / 81.9 / 78.2, **WJ** 62.8 / – / –. WR is level with WK: 0.4 points ahead, 0.3 behind to 1.2 ahead, so by the rule it is not better. But it needs nothing from the team's winding inference, whose rays were placed with the help of a fit that had checked patches. WJ was 7.8 points behind WK in its first window, so I stopped the other two |
| 02:15 | WKA | **WKA** 73.0 / 84.0 / 80.0. The highest mean so far. Ahead of WKF by 1.1 points, but the interval begins at zero (0.0 behind to 2.2 ahead), so by the rule it is not better. Against WK it is 2.5 points (1.4 to 3.6) |
<!-- /ledger -->

## All differences

<!-- differences -->
| | points | 95 % interval | windows |
|---|---|---|---|
| F against A | -2.6 | -6.9 to +1.7 | 1 |
| FS against A | +27.6 | +21.5 to +32.2 | 3 |
| V against A | +35.3 | +29.6 to +39.8 | 3 |
| V against FS | +7.7 | +4.2 to +11.3 | 3 |
| S against A | +31.6 | +26.7 to +35.3 | 3 |
| S against FS | +4.0 | +0.0 to +7.9 | 3 |
| S against V | -3.7 | -6.3 to -1.2 | 3 |
| SO against A | +34.6 | +30.1 to +38.3 | 3 |
| SO against FS | +7.0 | +3.5 to +10.9 | 3 |
| SO against V | -0.7 | -3.5 to +2.4 | 3 |
| SO against S | +3.0 | +0.6 to +6.0 | 3 |
| SOL against V | +1.2 | -2.9 to +4.4 | 3 |
| SOL against SO | +2.0 | -2.9 to +5.3 | 3 |
| SOCL against V | +9.6 | +6.4 to +12.9 | 2 |
| SOCL against S | +11.8 | +8.8 to +14.8 | 2 |
| SOCL against SO | +9.7 | +6.2 to +13.0 | 2 |
| SOCL against SOL | +5.0 | +3.0 to +7.4 | 2 |
| SOCR against V | +11.0 | +6.5 to +15.7 | 1 |
| SOCR against SOCL | -0.5 | -2.2 to +1.1 | 1 |
| SOCRK against A | +39.1 | +35.1 to +43.4 | 3 |
| SOCRK against F | +40.5 | +35.5 to +45.1 | 1 |
| SOCRK against V | +3.9 | +0.1 to +8.4 | 3 |
| SOCRK against SO | +4.6 | +1.3 to +8.6 | 3 |
| SOCRK against SOCL | +0.3 | -0.8 to +1.3 | 2 |
| SOCRK against SOCR | +1.3 | -0.1 to +2.6 | 1 |
| SOCRK against SOK | +1.7 | +0.2 to +3.3 | 1 |
| SOCRX against A | +39.7 | +35.7 to +44.1 | 3 |
| SOCRX against F | +40.3 | +35.3 to +44.9 | 1 |
| SOCRX against FS | +12.1 | +8.3 to +16.9 | 3 |
| SOCRX against V | +4.4 | +0.7 to +8.8 | 3 |
| SOCRX against S | +8.1 | +4.7 to +12.6 | 3 |
| SOCRX against SO | +5.1 | +1.9 to +8.9 | 3 |
| SOCRX against SOCRK | +0.6 | -0.3 to +1.6 | 3 |
| SOCRX against SS | +5.8 | +1.6 to +12.8 | 1 |
| SOM against A | +40.8 | +36.2 to +44.3 | 3 |
| SOM against FS | +13.2 | +9.3 to +16.9 | 3 |
| SOM against V | +5.5 | +2.6 to +8.4 | 3 |
| SOM against SOCRK | +1.6 | -3.0 to +4.5 | 3 |
| SOM against SOCRX | +1.1 | -3.4 to +3.8 | 3 |
| SOM against SOX | +0.4 | -0.5 to +1.6 | 3 |
| SOM against SS | +5.0 | +1.4 to +11.3 | 1 |
| SOX against A | +40.3 | +35.3 to +44.1 | 3 |
| SOX against FS | +12.8 | +8.7 to +16.4 | 3 |
| SOX against V | +5.1 | +1.9 to +7.8 | 3 |
| SOX against SO | +5.8 | +2.0 to +8.4 | 3 |
| SOX against SOCRX | +0.6 | -4.3 to +3.8 | 3 |
| SOX against SS | +5.1 | +1.0 to +12.1 | 1 |
| SK against SL | +4.2 | +1.1 to +7.5 | 1 |
| SOK against SOL | +3.5 | +1.4 to +5.7 | 1 |
| SOCRW against A | +26.6 | +18.7 to +37.9 | 1 |
| SOCRW against V | -8.5 | -18.1 to +1.8 | 1 |
| SOCRW against SOCRX | -1.7 | -3.2 to -0.4 | 1 |
| SOCRV against V | -6.5 | -13.4 to +2.0 | 1 |
| SOCRV against SOCRX | +0.3 | -10.7 to +5.5 | 1 |
| SOCRV against SOCRW | +2.0 | -8.8 to +7.5 | 1 |
| CM4 against A | +38.3 | +32.9 to +42.6 | 3 |
| CM4 against FS | +10.7 | +7.0 to +14.6 | 3 |
| CM4 against V | +3.0 | +1.2 to +5.0 | 3 |
| CM4 against S | +6.7 | +4.1 to +9.4 | 3 |
| CM4 against SOCRX | -1.4 | -5.2 to +1.7 | 3 |
| CM4 against SOM | -2.5 | -4.9 to +0.3 | 3 |
| CM4 against SOX | -2.0 | -4.4 to +1.1 | 3 |
| CM4 against SS | +2.5 | -3.7 to +10.7 | 1 |
| CM5 against V | +5.9 | +1.5 to +10.8 | 1 |
| CM5 against SOCRX | -6.1 | -9.9 to -2.5 | 1 |
| CM5 against CM4 | +0.4 | -2.3 to +3.7 | 1 |
| CM6 against V | +5.3 | +1.1 to +9.4 | 1 |
| CM6 against CM4 | -0.2 | -1.7 to +1.4 | 1 |
| CM6 against CM5 | -0.6 | -3.4 to +1.9 | 1 |
| UL against V | +10.9 | +7.6 to +14.2 | 2 |
| UL against SOCL | +1.3 | -0.2 to +2.8 | 2 |
| UL against SOCRK | +1.0 | -0.3 to +2.3 | 2 |
| UL against SOCRX | +0.9 | -0.4 to +2.1 | 2 |
| SS against A | +47.4 | +35.5 to +55.8 | 1 |
| SS against FS | +13.0 | +8.1 to +18.4 | 1 |
| SS against V | +2.3 | -4.6 to +7.6 | 1 |
| CMV against A | +40.6 | +35.5 to +44.5 | 3 |
| CMV against FS | +13.0 | +9.8 to +16.2 | 3 |
| CMV against V | +5.3 | +3.2 to +7.4 | 3 |
| CMV against SOCRX | +0.8 | -2.8 to +3.9 | 3 |
| CMV against SOM | -0.2 | -2.6 to +2.5 | 3 |
| CMV against SOX | +0.2 | -1.9 to +3.1 | 3 |
| CMV against CM4 | +2.2 | +0.6 to +4.0 | 3 |
| CMV against SS | +4.3 | +0.4 to +10.7 | 1 |
| WK against A | +43.5 | +38.5 to +47.3 | 3 |
| WK against FS | +15.9 | +13.2 to +18.9 | 3 |
| WK against V | +8.2 | +6.1 to +10.5 | 3 |
| WK against S | +11.9 | +9.6 to +14.4 | 3 |
| WK against SOCRX | +3.8 | +0.3 to +6.8 | 3 |
| WK against SOM | +2.7 | +0.5 to +5.4 | 3 |
| WK against CM4 | +5.2 | +2.9 to +7.5 | 3 |
| WK against SS | +5.0 | +1.3 to +10.9 | 1 |
| WK against CMV | +2.9 | +1.2 to +4.7 | 3 |
| WK against WW | +4.3 | +2.8 to +6.0 | 3 |
| WK against VW | +1.3 | -0.5 to +3.2 | 3 |
| WS against A | +42.4 | +37.4 to +46.2 | 3 |
| WS against FS | +14.8 | +12.1 to +17.8 | 3 |
| WS against V | +7.1 | +5.0 to +9.5 | 3 |
| WS against S | +10.8 | +8.7 to +13.2 | 3 |
| WS against CM4 | +4.1 | +1.8 to +6.5 | 3 |
| WS against SS | +3.6 | -0.0 to +9.3 | 1 |
| WS against CMV | +1.9 | +0.1 to +3.7 | 3 |
| WS against WK | -1.1 | -2.2 to -0.0 | 3 |
| WS against WW | +3.2 | +1.6 to +5.0 | 3 |
| WS against VW | +0.3 | -1.6 to +2.2 | 3 |
| WW against A | +39.2 | +33.8 to +43.2 | 3 |
| WW against FS | +11.6 | +8.6 to +14.6 | 3 |
| WW against V | +3.9 | +1.4 to +6.5 | 3 |
| WW against SOM | -1.6 | -4.0 to +0.8 | 3 |
| WW against CM4 | +0.9 | -2.0 to +3.6 | 3 |
| WW against CMV | -1.4 | -3.8 to +1.0 | 3 |
| VW against A | +42.2 | +37.1 to +45.9 | 3 |
| VW against FS | +14.6 | +11.1 to +18.4 | 3 |
| VW against V | +6.9 | +4.8 to +9.0 | 3 |
| VW against SOM | +1.4 | -1.3 to +4.3 | 3 |
| VW against CM4 | +3.8 | +1.2 to +6.5 | 3 |
| VW against CMV | +1.6 | -0.6 to +3.8 | 3 |
| VW against WW | +2.9 | +0.7 to +5.2 | 3 |
| WKF against A | +44.9 | +40.3 to +48.4 | 3 |
| WKF against FS | +17.3 | +14.4 to +20.5 | 3 |
| WKF against V | +9.6 | +7.5 to +11.9 | 3 |
| WKF against CMV | +4.3 | +2.6 to +6.3 | 3 |
| WKF against WK | +1.4 | +0.3 to +2.5 | 3 |
| WKF against WW | +5.7 | +4.1 to +7.4 | 3 |
| WKF against VW | +2.7 | +1.0 to +4.5 | 3 |
| WKA against A | +46.0 | +41.2 to +49.7 | 3 |
| WKA against FS | +18.4 | +15.6 to +21.7 | 3 |
| WKA against V | +10.7 | +8.6 to +13.1 | 3 |
| WKA against WK | +2.5 | +1.4 to +3.6 | 3 |
| WKA against WW | +6.8 | +5.1 to +8.6 | 3 |
| WKA against VW | +3.9 | +2.3 to +5.5 | 3 |
| WKA against WKF | +1.1 | -0.0 to +2.2 | 3 |
| WR against A | +43.9 | +39.0 to +47.7 | 3 |
| WR against FS | +16.3 | +13.6 to +19.5 | 3 |
| WR against V | +8.6 | +6.4 to +11.0 | 3 |
| WR against CMV | +3.3 | +1.6 to +5.2 | 3 |
| WR against WK | +0.4 | -0.3 to +1.2 | 3 |
| WR against WW | +4.7 | +3.2 to +6.5 | 3 |
| WR against VW | +1.8 | +0.0 to +3.5 | 3 |
| WJ against A | +31.9 | +26.8 to +36.7 | 1 |
| WJ against FS | +9.4 | +4.5 to +14.5 | 1 |
| WJ against V | +6.2 | +2.3 to +10.1 | 1 |
| WJ against CMV | -0.1 | -4.0 to +4.1 | 1 |
| WJ against WK | -7.8 | -10.5 to -4.9 | 1 |
| WJ against WW | +0.7 | -3.1 to +4.4 | 1 |
| WJ against VW | -3.3 | -7.4 to +0.8 | 1 |
| WJ against WR | -7.7 | -10.9 to -4.8 | 1 |
<!-- /differences -->
