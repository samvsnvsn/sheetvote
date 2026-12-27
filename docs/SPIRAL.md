# Does a spiral fit get better?

The team unrolls whole scrolls with a spiral fit. Its main input are surface patches, and the [tutorial](https://scrollprize.org/tutorial_spiral) asks for patches that people have checked. Only PHerc. Paris 4 has a large set of those. So the question is: can patches that nobody has checked take their place?

## The test

[OneSheet](https://github.com/praysimanjuntak/onesheet/blob/main/docs/unwrapping.md#evidence-from-fits) published a good test for this, and we use it unchanged, so the numbers can be put side by side:

- PHerc. Paris 4, three windows of 1,000 slices: z 9900 to 10900, 13400 to 14400, 8000 to 9000.
- villa's fitter at commit `5a4388f`, 30,000 steps. Every fit gets the umbilicus, the outer shell, the sheet normals and the winding inference. No surface tracks, no fibres, no points set by people.
- The score is taken on marks that people made and no fit has seen: arcs drawn along a sheet within a slice, fibres that run up the scroll, and marks that count windings. A point is right if it lies within 0.45 windings and 6 voxels of where the fit puts it. The main number is the mean of the three kinds.

## Results so far

**New with version 1.9.0, 27 December 2026, 13:11 UTC. The same fitter reaches 76.5 % over the three windows of Paris 4 when our patches are cut and numbered by the finished windings that [sheetwalk](https://github.com/musicowololo-source/sheetwalk) has published (WK), and 75.4 % when the patches are the published ones too (WS).** That second input is made from public files, in 7 minutes and without a graphics card: `sheetvote spiral SCROLL --z LOW HIGH --patches --windings`. The patches that people checked reach 68.3 %. So it is 8.2 points more (95 % interval 6.1 to 10.5) and 7.1 more (5.0 to 9.5), and in each of the three windows the whole interval lies above zero. The highest mean of this test that was published before, as far as we know, is OneSheet's 74.7 %, checked patches with its count of the windings.

- The numbers of the windings are sheetwalk's work, the patches are ours. The control is running: sheetwalk's own patches with its own numbers (WW). If that is as good, we will say so here.
- By the arcs and fibres alone, without the marks that count windings, it is 6.1 points more (3.7 to 8.5) and 4.4 more (2.0 to 6.9). There z 8000 is level or a little behind: -1.6 (-3.6 to +0.9) and -1.7 (-3.6 to +0.6).
- sheetwalk's weights were chosen on slices 8,448 to 11,520 of this scroll, which takes in the window at z 9900 and half of the one at z 8000. At z 13400 nobody chose anything: +7.3 (3.5 to 11.5) and +5.9 (2.2 to 9.7).

The tables below hold these fits already. The text below was written at 08:33 UTC, before them.

**On the two prize scrolls fitted so far our patches put most of the hidden ATLAS-15k area on one winding: 86 % in PHerc. 800, 83 to 93 % in six windows of PHerc. 1447 (89 % over all six). Without patches it is 35 % in PHerc. 800 and 21 and 25 % in the two windows of PHerc. 1447 where we tried that. On PHerc. 800 OneSheet's patches reach 75 % and sheetstack's input 85 %, level with ours.** For its number OneSheet v0.20 grew 20,000 patches in the 1,500 slices, and its count of the windings kept 17,166 of them. With 4,000 grown it is 68 %. By two more judges, KOLLEMA's numbered sheets and ATLAS-30K, ours is ahead of both, except on sheets that touch, where OneSheet's is level (tables below).

**Over the three windows of Paris 4 our patches make a better fit than the patches that people checked: by 5.1 points as they are (SOX, 95 % interval +1.9 to +7.8), by 4.4 cut where the count of the windings changes (SOCRX, +0.7 to +8.8), and by 5.5 when the cuts that neighbouring sheets share are taken back (SOM, +2.6 to +8.4).** Of the hidden points lie on the right winding:

| | z 9900 | z 13400 | z 8000 | mean |
|---|---|---|---|---|
| with our patches, whole (SOX) | 67 % | 81 % | 72 % | 73.3 % |
| with our patches, cut (SOCRX) | 69 % | **82 %** | 68 % | 72.7 % |
| with our patches, cut and mended (SOM) | **69 %** | 81 % | 71 % | **73.8 %** |
| what our command makes alone, without the team's tracks (CM4) | 62 % | 78 % | 74 % | 71.3 % |
| with checked patches (V) | 57 % | 74 % | **75 %** | 68.3 % |
| without patches (A) | 31 % | 28 % | 40 % | 33.0 % |

What stands behind the mean:

- **Two clear steps forward, one back.** The step back comes from one place. Few arcs were drawn at z 8000, seven with 169 points. With SOCRX 106 of 108 points on six of them are right, on the seventh only 18 of 61. There the count of the windings is wrong by one: two sheets that lie 90 voxels apart carry the same number. Checked patches carry no numbers. With whole patches (SOX) and with mended ones (SOM) most of that arc comes right (53 and 47 of 61), and another one with 14 points goes wrong.
- By everything else ours are ahead in that window too: 83 against 75 % of the marks that count windings, 87 against 83 % of the area of the checked patches that were held back, and the finished surfaces slip less often (3.8 against 5.3 %, second judge below).
- The window at z 9900 picked how the patches are cut and kept (SOCRK), the one at z 8000 showed where that fails and so led to SOCRX, SOX and SOM. The window at z 13400 had no say in any of them. There the differences are +8.0 points (+4.0 to +12.4), +7.4 (+3.4 to +11.9) and +7.3 (+3.8 to +11.3).
- The marks that count windings also helped us to find the rule for what is told. By the arcs and the fibres alone the lead is smaller and not certain: +3.1 points for SOX (-1.1 to +6.4), +1.3 for SOCRX (-3.8 to +7.3), +3.3 for SOM (-0.7 to +6.9).
- OneSheet's own best input reaches 74.5 over the three windows, ours 73.8: ahead in the first two, behind in the third.

**Next to the team's fibres and winding model.** The prize page asks for this comparison. The winding inference is in every fit of this scroll; alone (A) it reaches 33 % over the three windows, with our patches it is 73 to 74. The 136 fibres that people followed by hand add nothing to it (F, 28 % in the first window, 31 without them). The strips that the team's networks laid along fibres by themselves, 35,498 to 40,541 in a window, bring it to 53, 63 and 65 %, 60.5 on average (FS). With our patches it is 12 to 13 points more: +12.1 for SOCRX (95 % interval 8.3 to 16.9), +13.2 for SOM (9.3 to 16.9). By the arcs and fibres alone, without the marks, that lead is not certain: +2.6 (-2.3 to +9.4) and +4.6 (-0.6 to +9.6). The patches that people checked are 7.7 points ahead of the strips (4.2 to 11.3). On the hidden fibres alone the strips are ahead of everything: 48, 57 and 58 %, with our patches 39, 50 and 48.

**The command alone.** In SOX, SOCRX and SOM the windings are counted on the team's surface tracks, which exist for some scrolls only. `sheetvote spiral` draws its own tracks. What it writes from the surface prediction alone (CM4) reaches 62, 78 and 74 % in the three windows, 71.3 on average. **That is 3.0 points more than with the patches that people checked, and of all these leads the one with the narrowest interval (95 %: +1.2 to +5.0)**: ahead in the first two windows (+5.5 and +4.7), level in the third (-1.1, -3.5 to +1.5). By the arcs and fibres alone, without the marks, it is 1.8 more (-0.3 to +4.0). It is 10.7 more than with the strips of the team's networks (7.0 to 14.6). Against SOCRX it is 1.4 less (-5.2 to +1.7): 6.5 and 3.3 less in the first two windows, 5.6 more in the third, because the count on our own tracks does not make the mistake there: 54 of the 61 points on that arc are right. We tried two other rules for what is told, a strict one and a milder one. By the marks of people they tell far fewer wrong distances, and the fits are no better for it: +0.4 and -0.2 points in this window (CM5, CM6), -1.7 and +0.3 at z 8000 (SOCRW, SOCRV). The rays get shorter, and it seems that a fit needs the long ones more than it minds a few errors. So the rule stays as it is. OneSheet's patches and ours together (UL) reach 70.6 % in the first window, 2.0 points more than ours alone, which is within chance.

**Next to sheetstack.** [sheetstack](https://github.com/brilliantnodes/sheetstack) 1.1 by Brilliant Nodes (27 December 2026) unrolls whole scrolls without a fit, and publishes inputs for the spiral fit of 22 scrolls as well. Two of them cover windows that are fitted here, so we gave them to the same fitter, with the settings of all other fits (SS).

| | sheetstack's input | ours (SOCRX) | difference |
|---|---|---|---|
| Paris 4, z 13400: hidden points on the right winding | 75.8 % | **81.5 %** | +5.8 (+1.6 to +12.8) |
| PHerc. 800, z 11000: ATLAS-15k on one winding | 85.2 % | 85.9 % | +0.7 (-1.4 to +2.9) |
| ... ATLAS-30K on one winding | 68 % | **80 %** | |
| ... KOLLEMA, right pairs: near / far / sheets that touch | 90 / 89 / 86 % | **94 / 93 / 92 %** | |

On Paris 4 what our command makes alone is 2.5 points ahead of it (-3.7 to +10.7), and it is level with the patches that people checked (+2.3, -4.6 to +7.6). Its patches are fewer than ours and more exact ([table](BENCHMARK.md#patches-for-prize-scrolls-next-to-onesheet-and-sheetstack)). And its own finished pages of PHerc. 800, made without any fit, are as good in this window as our fit: 89 % of the area of ATLAS-15k and 78 % of ATLAS-30K lie on one turn, against 88 and 80 %, all measured on the written surfaces. Counting only what it calls certain it is 74 and 57 %.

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
- Where at least two neighbouring sheets are cut at the same place, the count has slipped and not the patches, so these pieces are put together again (SOM): 69, 81 and 71 %, the best mean of our inputs. The lead over the other two is within chance (+0.4 points over SOX, -0.5 to +1.6; +1.1 over SOCRX, -3.4 to +3.8).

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
| **VW**: V, cut and told by the same windings in the same way as WK | 9,321 / 14,926 / 12,513 | 66.0<br><sub>71 / 40 / 87</sub> | not run | not run |  |
| *published by OneSheet: no patches* | | 28.5 | 29.2 | 41.7 | 33.1 |
| *published by OneSheet: patches checked by people* | | 55.5<br><sub>73 / 29 / 64</sub> | 73.9<br><sub>88 / 44 / 89</sub> | 74.8<br><sub>99 / 49 / 76</sub> | 68.1 |
| *published by OneSheet: ... with counted windings* | | 66.7<br><sub>76 / 40 / 84</sub> | 77.6<br><sub>87 / 54 / 92</sub> | 79.9<br><sub>100 / 48 / 92</sub> | 74.7 |
| *published by OneSheet: OneSheet's grown patches* | | 56.8<br><sub>72 / 25 / 74</sub> | 70.5<br><sub>94 / 44 / 73</sub> | 70.2<br><sub>96 / 41 / 73</sub> | 65.8 |
| *published by OneSheet: ... checked and with counted windings* | | 65.7<br><sub>81 / 36 / 80</sub> | 79.7<br><sub>93 / 53 / 93</sub> | 78.0<br><sub>99 / 47 / 88</sub> | 74.5 |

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
| WK against VW | +4.5 | +0.1 to +9.1 | 1 |
| VW against V | +9.4 | +5.5 to +13.7 | 1 |
| VW against WW | +4.0 | -1.6 to +9.3 | 1 |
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
| *published by OneSheet: patches checked by people* | 12.9 % / 78 % / 12.4 | 2.2 % / 96 % / 9.3 | 5.5 % / 76 % / 9.8 |
| *published by OneSheet: ... with counted windings* | 7.1 % / 83 % / 10.5 | 0.7 % / 100 % / 8.9 | 2.5 % / 96 % / 8.8 |
| *published by OneSheet: OneSheet's grown patches, checked and with counted windings* | 7.9 % / 84 % / 10.8 | 0.0 % / 100 % / 9.1 | 2.9 % / 95 % / 8.8 |
| *published by the sheetwalk authors: the finished windings of [sheetwalk](https://github.com/musicowololo-source/sheetwalk) 1.1.0, no fit* | 5.7 % / 87 % / 10.9 | 4.9 % / 97 % / 9.1 | 2.5 % / 97 % / 9.5 |
| *published by Andreas Hadjinicolaou: [VOLUTA](https://github.com/AndreasHad04/voluta-paris4), the whole scroll, no fit* | 7.4 % / 84 % / 9.4 | 0.8 % / 98 % / 7.1 | 0.8 % / 98 % / 8.7 |

VOLUTA leaves more of the papyrus out: 16, 20, 5 % of the points on hidden fibres lie on none of its windings (z 9900, 13400, 8000), against 5, 6, 5 % with SOCRX.

### Prize scrolls

Windows of 1,500 slices. Share of the area of the ATLAS-15k patches, which no fit has read, that lies on one winding of the fit, by villa's own measure: within 0.45 windings and 6 voxels (52 to 56 µm) of it. villa takes one vertex off every edge of a patch before it scores it; a scrap that is gone after that is not judged (20 of 856 in PHerc. 800).

| window | judged on | no patches (A) | OneSheet's patches (OL) | sheetstack's input (SS) | **ours (SOCRX)** | **ours, numbered by sheetwalk (WK)** | our patches |
|---|---|---|---|---|---|---|---|
| PHerc. 1447, z 4000 to 5500 | 198 patches, 20 cm² |  |  |  | **92.8 %** |  | 12,997 |
| PHerc. 1447, z 5500 to 7000 | 357 patches, 39 cm² | 21.2 % |  |  | **90.1 %** | **90.3 %** | 11,888 |
| PHerc. 1447, z 7000 to 8500 | 181 patches, 17 cm² |  |  |  | **82.8 %** | **85.4 %** | 12,864 |
| PHerc. 1447, z 8500 to 10000 | 197 patches, 17 cm² |  |  |  | **91.1 %** |  | 12,868 |
| PHerc. 1447, z 10000 to 11500 | 173 patches, 14 cm² |  |  |  | **93.1 %** |  | 7,413 |
| PHerc. 1447, z 11500 to 13000 | 161 patches, 13 cm² |  |  |  | **89.1 %** |  | 10,486 |
| PHerc. 1447, z 13000 to 14500 | 154 patches, 12 cm² | 25.3 % |  |  | **88.5 %** |  | 8,186 |
| PHerc. 800, z 11000 to 12500 | 836 patches, 79 cm² | 34.7 % | 75.9 % | 85.2 % | **85.9 %** | **87.8 %** | 18,066 |
| PHerc. 813, z 6000 to 7500 | 136 patches, 16 cm² |  |  |  |  | **56.2 %** | 5,061 |
| PHerc. 826, z 6000 to 7500 | 92 patches, 11 cm² |  |  |  |  | **62.3 %** | 9,708 |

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
| PHerc. 1447, z 4000 |  |  |  | **98 / 97 / 98** |  |  |  |  | **97** |  |
| PHerc. 1447, z 5500 |  |  |  | **98 / 96 / 96** | 97 / 96 / 98 |  |  |  | **95** | 96 |
| PHerc. 1447, z 7000 |  |  |  | **97 / 96 / 92** | 95 / 95 / 97 |  |  |  | **88** | 90 |
| PHerc. 1447, z 8500 |  |  |  | **96 / 95 / 96** |  |  |  |  | **91** |  |
| PHerc. 1447, z 10000 |  |  |  | **96 / 95 / 96** |  |  |  |  | **93** |  |
| PHerc. 1447, z 11500 |  |  |  | **98 / 98 / 97** |  |  |  |  | **96** |  |
| PHerc. 1447, z 13000 | 67 / 45 / 91 |  |  | **96 / 94 / 97** |  | 42 |  |  | **94** |  |
| PHerc. 800, z 11000 | 65 / 53 / 84 | 87 / 85 / 94 | 90 / 89 / 86 | **94 / 93 / 92** | 92 / 90 / 96 | 27 | 70 | 68 | **80** | 81 |
| PHerc. 813, z 6000 |  |  |  |  | 92 / 90 / 91 |  |  |  |  | 76 |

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

Up to version 1.5.0 the command took the middle lines that [yupengtang](https://github.com/yupengtang/vesuvius-3d-ink) published for all 13 prize scrolls. In places they lie beside the middle. Now it takes the line that the team drew by hand (PHerc. 800), or the one that [vesuvius-auto-umbilicus](https://github.com/laoniandisko/vesuvius-auto-umbilicus) found (PHerc. 1447). Windows fitted with both, everything else the same:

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

Notes:

- OneSheet was the first to show that patches nobody has checked can beat checked ones: by 6.4 points over the three windows (4.2 to 8.6), with patches grown from the team's surface tracks and the same count of the windings. New here are patches that need nothing but the surface prediction, and the cut.
- In the three windows of Paris 4 the windings are counted on the team's surface tracks, except in CM4 and what is built on it (CM5, CM6, CMV, CMVF, VL). `sheetvote spiral` counts on tracks of its own; CM4 is what it makes there, and so are the inputs of the prize scrolls. By the marks of people that count is as good near a place (table at the end of this page) and somewhat worse over a distance: of the pairs that the fit of z 9900 is told, 97, 89, 76, 79 and 100 % are right when the two sheets are 1, 2 to 3, 4 to 7, 8 to 15 and more windings apart, against 97, 92, 90, 93 and 100 % with the team's tracks. That costs 6.5 points in the first window and 3.3 in the second; in the third our own tracks bring 5.6 (CM4 in the table).
- The numbers in italics are OneSheet's own, from its documentation. Our run of the checked patches and of the fit without patches comes out within 2.4 points of them.
- A different seed moves the main score of a window by about one point.
- PHerc. 332 is no such success. The team already has a good fit there, made from tens of thousands of small patches. With our 2,941 added, 55.4 % of the hidden fibre points lie within a quarter winding, without them 55.2 %.

## Repeat the tests

- **Paris 4.** [PHercParis4_windows.zip](https://github.com/samvsnvsn/sheetvote/releases/download/spiral-v1/PHercParis4_windows.zip) (232 MB) holds the inputs WK and WS of all three windows exactly as they were fitted, with the settings of each fit. The rest of the test is [OneSheet's](https://github.com/praysimanjuntak/windcon/tree/f8f20418da602dd1c4a83c181fef6c6ebc5c5018/experiments/spiral_fit): it fetches the team's part of the input, hides the marks of people and scores a fit by them. Four fits side by side take about 1.6 hours on one RTX 4090.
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
6. The team's sheet normals for the window and their density map. That map says how many windings one crosses on the way outwards, and it shows 1.1 to 1.6 for each one there is; it is put right with the formula that [sheetstack](https://github.com/brilliantnodes/sheetstack) found ([what this changes](#the-density-map-as-it-is-and-put-right)). Then settings that suit the window (without the outer shell and the winding inference, which the test on Paris 4 has), and the middle line: the one that the team drew by hand and publishes with the scans (PHerc. 125, 211, 358, 800, 813, 826 and 1203 of the 13 prize scrolls), else the one that [vesuvius-auto-umbilicus](https://github.com/laoniandisko/vesuvius-auto-umbilicus) found by itself (your own with `--middle`). Up to version 1.5.0 the command took the lines that [yupengtang](https://github.com/yupengtang/vesuvius-3d-ink) published for all 13. In places they lie beside the middle of the scroll ([how far](SPIRAL_PLAN.md)).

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

The winding numbers hold between neighbours, not from the middle of the scroll outwards. We held those of our cut patches on Paris 4 (z 9900 to 10900) against what people drew there: 99 % of the points on their arcs along a sheet and 93 % of their marks that count windings lie on a patch with the right number, as far as they lie on one at all (79 and 74 %). But two counts of the same slices of PHerc. 800, one on the team's tracks and one on ours, drift apart by up to seven windings from one side of the scroll to the other.
