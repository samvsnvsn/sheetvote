# Does a spiral fit get better?

The team unrolls whole scrolls with a spiral fit. Its main input are surface patches, and the [tutorial](https://scrollprize.org/tutorial_spiral) asks for patches that people have checked. Only PHerc. Paris 4 has a large set of those. So the question is: can patches that nobody has looked at take their place?

## The test

[OneSheet](https://github.com/praysimanjuntak/onesheet/blob/main/docs/unwrapping.md#evidence-from-fits) published a good test for this, and we use it unchanged, so the numbers can be put side by side:

- PHerc. Paris 4, three windows of 1,000 slices: z 9900 to 10900, 13400 to 14400, 8000 to 9000.
- villa's fitter at commit `5a4388f`, 30,000 steps. Every fit gets the umbilicus, the outer shell, the sheet normals and the winding inference. No surface tracks, no fibres, no points set by people.
- The score is taken on marks that people made and no fit has seen: arcs drawn along a sheet within a slice, fibres that run up the scroll, and marks that count windings. A point is right if it lies within 0.45 windings and 6 voxels of where the fit puts it. The main number is the mean of the three kinds.

## The plan

Written on 26 December 2026, 00:28 UTC, before any fit with our patches.

- **S**: the patches of `sheetvote atlas PHercParis4` with its default settings, all of them.
- **SL**: the same patches with counted windings. OneSheet's `link_windings.py` holds every patch against [lattice-unroll](https://github.com/mrwatts88/lattice-unroll)'s count of the windings, leaves out those that do not agree with it, and tells the fitter how many windings lie between the others. Used with its defaults.
- **V**: the patches that people checked, run here again as a control. It should come out near the published 55.5, 73.8 and 74.8 %.
- Seed 1 in all three windows first, seeds 2 and 3 as far as the time allows.
- "Better than checked patches" is claimed only if the 95 % interval of the difference (all windows, whole marks drawn again) lies above zero; "as good as" only if its lower end is above -3 points. Everything is reported, whatever comes out.

Added on 26 December 2026, 01:30 UTC, still before the first score of a fit with our patches:

- **SO** and **SOL**: like S and SL, but with every confirmed piece of every tracing instead of a set without repeats, so the patches lie several deep. OneSheet found that small patches which lie on one another hold each other in a fit. Our data set has no such overlaps, because it was made for reading.
