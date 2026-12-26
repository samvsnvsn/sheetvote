# Does a spiral fit get better?

The team unrolls whole scrolls with a spiral fit. Its main input are surface patches, and the [tutorial](https://scrollprize.org/tutorial_spiral) asks for patches that people have checked. Only PHerc. Paris 4 has a large set of those. So the question is: can patches that nobody has looked at take their place?

## The test

[OneSheet](https://github.com/praysimanjuntak/onesheet/blob/main/docs/unwrapping.md#evidence-from-fits) published a good test for this, and we use it unchanged, so the numbers can be put side by side:

- PHerc. Paris 4, three windows of 1,000 slices: z 9900 to 10900, 13400 to 14400, 8000 to 9000.
- villa's fitter at commit `5a4388f`, 30,000 steps. Every fit gets the umbilicus, the outer shell, the sheet normals and the winding inference. No surface tracks, no fibres, no points set by people.
- The score is taken on marks that people made and no fit has seen: arcs drawn along a sheet within a slice, fibres that run up the scroll, and marks that count windings. A point is right if it lies within 0.45 windings and 6 voxels of where the fit puts it. The main number is the mean of the three kinds.

## Results so far

Written on 26 December 2026, 17:30 UTC. The fits go on, and the tables grow with them.

**On the two prize scrolls fitted so far our patches put 85 % (PHerc. 800) and 88 % (PHerc. 1447) of the hidden ATLAS-15k area on one winding. Without patches it is 32 and 25 %. OneSheet's patches, tried on PHerc. 800, reach 68 %.** The last number comes from 4,000 grown patches for 1,500 slices; OneSheet's own tests used at least 13,600 for 1,000 slices, so more of them may do better. That fit is on its way.

**Over the three windows of Paris 4 our patches make a better fit than the patches that people checked, by 4.4 points (95 % interval +0.7 to +8.8).** Of the hidden points lie on the right winding:

| | z 9900 | z 13400 | z 8000 |
|---|---|---|---|
| with our patches (SOCRX) | **69 %** | **82 %** | 68 % |
| with checked patches (V) | 57 % | 74 % | **75 %** |
| without patches (A) | 31 % | 28 % | 40 % |

What stands behind the mean:

- **Two clear steps forward, one back.** The step back comes from one place. Few arcs were drawn at z 8000, seven with 169 points. On six of them 106 of 108 points are right, on the seventh only 18 of 61. There the count of the windings is wrong by one: two sheets that lie 90 voxels apart carry the same number. Checked patches carry no numbers.
- By everything else ours are ahead in that window too: 83 against 75 % of the marks that count windings, 87 against 83 % of the area of the checked patches that were held back, and the finished surfaces slip less often (3.8 against 5.3 %, second judge below).
- The window at z 9900 picked how the patches are cut and kept (SOCRK), the one at z 8000 showed where that fails and so led to SOCRX. The window at z 13400 had no say in either. There the difference is +8.0 points (+4.0 to +12.4).
- OneSheet's own best input reaches 74.7 over the three windows, ours 72.7: ahead in the first two, behind in the third.

**Next to the team's fibres and winding model.** The prize page asks for this comparison. The winding inference is in every fit of this scroll; alone (A) it reaches 33 % over the three windows, with our patches it is 73. The 136 fibres that people followed by hand add nothing to it (F, 28 % in the first window, 31 without them). The strips that the team's networks laid along fibres by themselves, 40,541 in the first window, bring it to 53 % (FS). That is 15 points less than with our patches (95 % interval 10.9 to 19.5). On the hidden fibres alone the strips are ahead, 48 against 39 %.

From version 1.4.0 on `sheetvote spiral` tells the windings in this way too, but it counts them on tracks of its own. In the first window what the command writes (CM4) reaches 62 %: 5.5 points more than the checked patches (95 % interval 1.3 to 9.4), and 6.5 less than SOCRX, which counts on the team's tracks (2.6 to 10.8). A better rule for what is told is on trial (SOCRW and CM5 in the plan). OneSheet's patches and ours together (UL) reach 70.6 % in the first window, 2.0 points more than ours alone, which is within chance.

![The fit without patches, with checked patches and with ours, in one slice](spiral_fit.png)

*Slice 10343. Blue: the windings of the fit. Dots: points on arcs that people drew along the sheets and no fit has seen, green on the right winding, orange on a wrong one. OneSheet's program picks the place by rule: where these arcs lie densest in the slice.*

![The same winding laid flat in the three fits](spiral_surface.jpg)

*The surface itself at that place: the winding through the middle of the longest of these arcs, laid flat, 29 x 9 mm of plain CT (also by the rule of OneSheet's program). Black are the gaps between the sheets; where many thin lines run side by side the surface cuts through a stack of sheets. 59, 56 and 66 % of the three pieces lie on papyrus. That is a hard place. Over the whole window the surfaces of V and SOCL lie on papyrus equally often (65.0 and 65.5 %); there the difference is that ours is smoother (2.8 against 3.8 voxels away from a smoothed copy of itself, both numbers by OneSheet's `surface_quality.py`).*

What it took, step by step:

- Our patches as they are published, every place once (S): 53 %.
- All confirmed pieces, several deep (SO): 59 %.
- The windings counted, patches that do not agree with the count left out (SOL): 64 %. In the window at z 8000 this costs more than it brings, because it leaves holes.
- The patches cut where the count changes instead of left out (SOCL): 68 %. `sheetvote spiral` does this too, and it lets the pieces keep their rims (SOCR), which changes nothing measurable here.
- All cut pieces stay in the fit, and only those that agree with the count are told their winding (SOCRK): 69 %. That was the best of the four variants with counted windings, so by the plan it went on to the other windows and scrolls.
- Nothing is told across a place where the count contradicts itself (SOCRX): 69 % again, half a point more at z 13400, and 1.4 points more at z 8000, the window it was made for. By the plan it had to hold in the first two windows, and it does.

<!-- results -->
### PHerc. Paris 4

Share of the hidden points that lie on the right winding, in %: the mean of the three kinds, below it arcs / fibres / marks. Where a fit was run with more than one seed the cell holds the mean and says how many.

| input | patches in the three windows | z 9900 | z 13400 | z 8000 | mean |
|---|---|---|---|---|---|
| **A**: no patches | none | 30.9<br><sub>33 / 16 / 44</sub> | 28.4<br><sub>29 / 26 / 31</sub> | 39.6<br><sub>53 / 29 / 36</sub> | 33.0 |
| **F**: 136 fibres traced by hand | 52, 66, 33 fibres | 28.3<br><sub>29 / 14 / 42</sub> | not run | not run |  |
| **FS**: the team's automatic fibre strips | 40,541 / 36,735 / 35,498 | 53.3<br><sub>54 / 48 / 58</sub> | not run | not run |  |
| **V**: patches checked by people | 9,424 / 14,775 / 12,246 | 56.6<br><sub>74 / 29 / 66</sub> (2 seeds) | 73.5<br><sub>88 / 44 / 88</sub> | 74.6<br><sub>99 / 49 / 75</sub> | 68.3 |
| **S**: ours without repeats | 1,780 / 2,044 / 1,791 | 53.4<br><sub>72 / 29 / 59</sub> (2 seeds) | 72.4<br><sub>93 / 43 / 82</sub> | 67.8<br><sub>93 / 43 / 68</sub> | 64.6 |
| **SL**: ... with counted windings | 702 / 1,013 / 767 | 58.4<br><sub>67 / 33 / 75</sub> | not run | not run |  |
| **SO**: ours, several deep | 8,494 / 9,674 / 8,816 | 59.4<br><sub>76 / 37 / 66</sub> | 70.5<br><sub>89 / 45 / 78</sub> | 72.7<br><sub>94 / 50 / 74</sub> | 67.5 |
| **SOL**: ... with counted windings | 3,221 / 4,370 / 3,503 | 63.7<br><sub>75 / 37 / 80</sub> | 75.6<br><sub>93 / 49 / 85</sub> | 69.1<br><sub>79 / 46 / 82</sub> | 69.5 |
| **SOCL**: ... cut where the count changes | 6,236 / 7,504 / 6,065 | 68.1<br><sub>84 / 40 / 81</sub> | 81.3<br><sub>98 / 50 / 95</sub> | not run |  |
| **SOCR**: ... and with their rims | 6,236 / 7,504 / 6,065 | 67.6<br><sub>84 / 39 / 80</sub> | not run | not run |  |
| **SOCRK**: SOCR, but all pieces stay, windings told where the count agrees | 11,037 / 11,863 / 11,257 | 68.9<br><sub>84 / 39 / 83</sub> | 81.0<br><sub>99 / 51 / 94</sub> | 66.4<br><sub>69 / 48 / 82</sub> | 72.1 |
| **SOCRX**: SOCRK, but nothing is told across a place where the count contradicts itself | 11,037 / 11,863 / 11,257 | 68.6<br><sub>83 / 39 / 83</sub> | 81.5<br><sub>99 / 50 / 96</sub> | 67.9<br><sub>73 / 48 / 83</sub> | 72.7 |
| **SOM**: SOCRX, but put together again where neighbouring sheets are cut at the same place | 10,133 / 11,524 / 10,606 | not run | not run | 71.0<br><sub>83 / 48 / 82</sub> |  |
| **SOX**: SO, windings told as in SOCRX | 8,494 / 9,674 / 8,816 | not run | not run | 71.8<br><sub>85 / 48 / 82</sub> |  |
| **SK**: S, windings told where the count agrees | 1,780 / 2,044 / 1,791 | 62.7<br><sub>75 / 36 / 78</sub> | not run | not run |  |
| **SOK**: SO, windings told where the count agrees | 8,494 / 9,674 / 8,816 | 67.2<br><sub>82 / 39 / 80</sub> | not run | not run |  |
| **CM4**: what `sheetvote spiral` writes, version 1.4.0 | 9,249 / – / – | 62.1<br><sub>76 / 37 / 72</sub> | not run | not run |  |
| **UL**: OneSheet's and ours together, all cut and linked | 19,929 / – / – | 70.6<br><sub>88 / 40 / 84</sub> | not run | not run |  |
| *published by OneSheet: no patches* | | 28.5 | 29.2 | 41.7 | 33.1 |
| *published by OneSheet: patches checked by people* | | 55.5<br><sub>73 / 29 / 64</sub> | 73.8<br><sub>89 / 44 / 88</sub> | 74.8<br><sub>99 / 49 / 76</sub> | 68.0 |
| *published by OneSheet: OneSheet's grown patches* | | 56.8<br><sub>72 / 25 / 74</sub> | 70.5<br><sub>94 / 44 / 73</sub> | 70.2<br><sub>96 / 41 / 73</sub> | 65.8 |
| *published by OneSheet: ... checked and with counted windings* | | 65.6<br><sub>81 / 36 / 80</sub> | 80.4<br><sub>94 / 53 / 94</sub> | 78.0<br><sub>99 / 47 / 88</sub> | 74.7 |

Differences over the windows that both have, with the 95 % interval when whole marks are drawn again (computed with OneSheet's own `fit_pooled.py`):

| | points | 95 % interval | windows |
|---|---|---|---|
| CM4 against V | +5.5 | +1.3 to +9.4 | 1 |
| SOCRX against V | +4.4 | +0.7 to +8.8 | 3 |
| SOCRK against V | +3.9 | +0.1 to +8.4 | 3 |
| SOCRX against SOCRK | +0.6 | -0.3 to +1.6 | 3 |
| SOCL against V | +9.6 | +6.4 to +12.9 | 2 |
| SOCR against V | +11.0 | +6.5 to +15.7 | 1 |
| SOL against V | +1.2 | -2.9 to +4.4 | 3 |
| SO against V | -0.7 | -3.5 to +2.4 | 3 |
| V against A | +35.3 | +29.6 to +39.8 | 3 |
| S against A | +31.6 | +26.7 to +35.3 | 3 |
| F against A | -2.6 | -6.9 to +1.7 | 1 |
| FS against A | +22.4 | +15.5 to +29.2 | 1 |
| S against FS | +0.1 | -5.9 to +6.3 | 1 |
| SO against FS | +6.1 | +0.5 to +11.9 | 1 |
| SOCRX against FS | +15.3 | +10.9 to +19.5 | 1 |
| V against FS | +3.3 | -2.5 to +9.2 | 1 |
| SO against S | +3.0 | +0.6 to +6.0 | 3 |
| SOL against SO | +2.0 | -2.9 to +5.3 | 3 |
| SOCL against SOL | +5.0 | +3.0 to +7.4 | 2 |
| SOCR against SOCL | -0.5 | -2.2 to +1.1 | 1 |
| SOCRK against SOCR | +1.3 | -0.1 to +2.6 | 1 |
| SOCRK against SOCL | +0.3 | -0.8 to +1.3 | 2 |
| UL against SOCL | +2.5 | +0.0 to +5.3 | 1 |
| SOCRK against F | +40.5 | +35.5 to +45.1 | 1 |
| SK against SL | +4.2 | +1.1 to +7.5 | 1 |
| SOK against SOL | +3.5 | +1.4 to +5.7 | 1 |
| S against V | -3.7 | -6.3 to -1.2 | 3 |
| A against V | -35.3 | -39.7 to -29.5 | 3 |
| SOCRK against SOK | +1.7 | +0.2 to +3.3 | 1 |
| SOCL against SO | +9.7 | +6.2 to +13.0 | 2 |
| SOCL against S | +11.8 | +8.8 to +14.8 | 2 |
| SOCRK against SO | +4.6 | +1.3 to +8.6 | 3 |
| SOCRK against A | +39.1 | +35.1 to +43.4 | 3 |
| SO against A | +34.6 | +30.1 to +38.3 | 3 |
| UL against SOCRK | +1.8 | -0.5 to +4.2 | 1 |
| UL against V | +14.0 | +9.0 to +19.4 | 1 |
| SOCRX against A | +39.7 | +35.7 to +44.1 | 3 |
| SOCRX against F | +40.3 | +35.3 to +44.9 | 1 |
| SOCRX against SO | +5.1 | +1.9 to +8.9 | 3 |
| SOCRX against S | +8.1 | +4.7 to +12.6 | 3 |
| UL against SOCRX | +2.0 | -0.1 to +4.2 | 1 |
| SOX against SOCRX | +3.9 | -10.9 to +13.2 | 1 |
| SOX against V | -2.9 | -10.2 to +1.6 | 1 |
| SOX against SO | -0.9 | -10.3 to +3.3 | 1 |
| SOM against SOCRX | +3.2 | -10.7 to +10.9 | 1 |
| SOM against V | -3.6 | -10.5 to +2.3 | 1 |
| CM4 against SOCRX | -6.5 | -10.8 to -2.6 | 1 |
| CM4 against A | +31.2 | +25.1 to +36.8 | 1 |
| CM4 against S | +8.6 | +4.1 to +13.1 | 1 |
| CM4 against FS | +8.7 | +2.1 to +14.9 | 1 |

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
| **SOX**: SO, windings told as in SOCRX |  |  | 4.2 % / 87 % / 8.6 |
| **SOK**: SO, windings told where the count agrees | 5.6 % / 83 % / 10.7 |  |  |
| **UL**: OneSheet's and ours together, all cut and linked | 4.1 % / 89 % / 10.8 |  |  |
| *published by OneSheet: patches checked by people* | 12.9 % / 78 % / 12.4 | 2.2 % / 96 % / 9.3 | 5.5 % / 76 % / 9.8 |
| *published by OneSheet: OneSheet's grown patches, checked and with counted windings* | 8.2 % / 84 % / 10.9 | 0.0 % / 100 % / 9.2 | 2.9 % / 95 % / 8.8 |

### Prize scrolls

Windows of 1,500 slices. Share of the area of the ATLAS-15k patches, which no fit has read, that lies on one winding of the fit, by villa's own measure: within 0.45 windings and 6 voxels (52 to 56 µm) of it.

| window | judged on | no patches (A) | OneSheet's patches (OL) | **ours (SOCRX)** | our patches |
|---|---|---|---|---|---|
| PHerc. 1447, z 13000 to 14500 | 154 patches, 12 cm² | 25.3 % |  | **88.2 %** (SOCR) | 7,337 |
| PHerc. 800, z 11000 to 12500 | 836 patches, 79 cm² | 32.0 % | 68.4 % | **85.4 %** | 19,137 |

Other inputs in these windows:

| window | input | patches | on one winding |
|---|---|---|---|
| PHerc. 800, z 11000 | **SOCRK**: ours, all cut pieces kept, windings told where the count agrees | 19,137 | 85.2 % |
<!-- /results -->

### The patches themselves, by 645 fibres

A papyrus fibre never changes its sheet, and the team followed [645 of them](https://dl.ash2txt.org/datasets/spiral_datasets/PHercParis4/eval_fibers/) by hand through this scroll. Where two places of a patch lie on one fibre they must lie on one sheet of the patch too; if they do not, the patch has changed its sheet in between ([how it is counted](BENCHMARK.md)). All three windows together, with the 95 % interval when the patches are drawn again:

| patches | area | wrong pairs, 2 to 4 mm apart | 4 to 8 mm | 8 to 15 mm |
|---|---|---|---|---|
| checked by people (V) | 9,350 cm² | 1.8 % (1.5 to 2.0) | 3.1 % (2.4 to 3.8) | 5.8 % (2.9 to 10.0) |
| ours, several deep (SO) | 7,660 cm² | 1.7 % (1.5 to 1.9) | 2.7 % (2.2 to 3.3) | 6.0 % (3.6 to 8.7) |
| ours, cut where the count changes (SOCRK) | 7,392 cm² | 1.5 % (1.2 to 1.7) | 2.1 % (1.7 to 2.6) | 3.5 % (1.9 to 5.2) |

So patches that nobody has looked at change the sheet no more often than patches that people have checked.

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

Notes:

- OneSheet was the first to show that patches nobody has checked can beat checked ones: by 6.7 points over the three windows (4.4 to 8.9), with patches grown from the team's surface tracks and the same count of the windings. New here are patches that need nothing but the surface prediction, and the cut.
- In the three windows of Paris 4 the windings are counted on the team's surface tracks. `sheetvote spiral` counts on tracks of its own. By the marks of people that count is as good near a place (table at the end of this page) and somewhat worse over a distance: of the pairs that the fit of z 9900 is told, 97, 89, 76, 79 and 100 % are right when the two sheets are 1, 2 to 3, 4 to 7, 8 to 15 and more windings apart, against 97, 92, 90, 93 and 100 % with the team's tracks. That costs 6.5 points in the first window (CM4 in the table).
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
5. **The links** ([links.py](../sheetvote/links.py)): `link_windings.py` once more, on the pieces, finds those that agree with the count. Then 30,000 rays go outwards from the middle line, and the fitter is told how many windings lie between the pieces that a ray meets, but not across a place where the count contradicts itself, which is where the next sheet outwards carries the same number again. The pieces that do not agree with the count stay in the fit without a winding.
6. The team's sheet normals for the window, the middle line that [yupengtang](https://github.com/yupengtang/vesuvius-3d-ink) published for the 13 prize scrolls (your own with `--middle`), and settings that suit the window.

It needs [uv](https://docs.astral.sh/uv), a scroll with a masked scan and sheet normals in the same voxels, and memory for the count: 8 GB for 400 slices of PHerc. 358, 25 to 30 GB for 1,500 of PHerc. 1447. If it stops half way, start the same command again: it goes on from what is there. A window of 400 slices of PHerc. 358 took 16 minutes on 12 cores, 1,500 slices of PHerc. 1447 took 77, of which 50 are the count. The files of the [data set](DATASET.md) go into a fit without any of this, since every patch is a tifxyz folder: unzip them into `verified_patches/`.

The winding numbers hold between neighbours, not from the middle of the scroll outwards. We held those of our cut patches on Paris 4 (z 9900 to 10900) against what people drew there: 99 % of the points on their arcs along a sheet and 93 % of their marks that count windings lie on a patch with the right number, as far as they lie on one at all (79 and 74 %). But two counts of the same slices of PHerc. 800, one on the team's tracks and one on ours, drift apart by up to seven windings from one side of the scroll to the other.
