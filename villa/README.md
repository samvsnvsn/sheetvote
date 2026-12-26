# Two fixes for villa

Two faults in the team's tools that got in the way while this data was made. Both patches start from [villa](https://github.com/ScrollPrize/villa) `main` at 54e1f07 and carry a test that fails without them. Both are pull requests in villa now: [#3157](https://github.com/ScrollPrize/villa/pull/3157) and [#3158](https://github.com/ScrollPrize/villa/pull/3158). To have them before they are merged:

```bash
git clone https://github.com/ScrollPrize/villa && cd villa
git am path/to/sheetvote/villa/*.patch
```

## 1. vc_tomography: bands across the slice where two half-scans meet

[`vc_tomography-seam.patch`](vc_tomography-seam.patch)

The beam is not equally bright in the two half-scans (HA + TA) of a scroll. `luminosity_repartition` measured the step at the seam and *added* it to the rays. But a weaker beam makes every ray weaker by the same *factor*. In air the two are nearly the same. Behind the holder and the papyrus only 1 or 2 % of the light arrives; adding the step there gives zero or less, the logarithm explodes, and the filter draws it as a band through the whole slice. With the patch the step is a factor.

![Five slices of PHerc. 1545, made with main and with this change](seam_heights.jpg)

*PHerc. 1545, public raw projections `20250720045926`, the recipe of the volumes of 23 December. Same command, same calibration, only the program differs.*

![The same slice close up, before and after](seam_13503.jpg)

- Share of the voxels that change by more than 5 grey levels: 0 % at slice 3520 (no dense rays at the seam), 18 % at 6000, 18 % at 8500, 12 % at 11,000, 20 % at 13,500, 21 % at 16,000.
- PHerc. 826, slices 10,000 to 10,007, where nothing dense lies at the seam: both programs give the same picture, no voxel differs by more than 4 grey levels.
- The whole vc_tomography suite, CPU and CUDA: 798 passed, 41 skipped.

Three of the 13 scrolls of the 2027 ink detection prize have no new volume yet: 800, 826 and 1545. All three have public HA + TA projections.

## 2. vc_object_store: hours of waiting when patches are added to a spiral dataset

[`vc_object_store-one-object.patch`](vc_object_store-one-object.patch)

When new patches are linked, the store asks for the regions of each one. That question named the object but walked through the regions of all objects first. With the patch it starts from the object.

On the public [PHerc. 332 spiral dataset](https://dl.ash2txt.org/datasets/spiral_datasets/PHerc0332/20251211183505/) (4.7 million stored regions):

| | main | with the patch |
|---|---|---|
| the regions of one new patch, asked three times | 16.7 s, 15.0 s, 16.8 s | 0.41 ms, 0.19 ms, 0.12 ms, the same rows |
| finding the partners of 1,485 new patches | not finished after 2 h 02 min | 4 min 55 s |

All 66 store tests that can run on our machine pass (one needs ssh).

The patches are under the licence of villa (MIT). They were written with AI assistance (Claude).
