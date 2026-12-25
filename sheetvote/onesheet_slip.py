"""The two jump detectors of OneSheet (kit v0.19.0, file slip.py), functions unchanged; the parts not used here are left out.

https://github.com/praysimanjuntak/onesheet

MIT License, Copyright (c) 2026 Pray Apostel

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated
documentation files (the "Software"), to deal in the Software without restriction, including without limitation the
rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the
Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
"""

import numpy as np
from scipy.ndimage import uniform_filter


def along_rows(points, normals):
    """Per-edge confidence in voxels of coherent travel across the sheet normal."""
    step = np.diff(points, axis=1)
    a, b = normals[:, :-1], normals[:, 1:]
    sign = np.where(np.einsum("ijk,ijk->ij", a, b) < 0, -1, 1)
    signed = np.einsum("ijk,ijk->ij", step, a + sign[..., None] * b) / 2
    best = np.zeros(signed.shape, dtype="f4")
    for span in (1, 2, 4, 6):
        if span > signed.shape[1]:
            continue
        width = signed.shape[1] + 1 - span
        travel = signed[:, :width].copy()
        flip = np.ones_like(travel)
        for k in range(1, span):
            flip *= sign[:, k - 1 : k - 1 + width]
            travel += flip * signed[:, k : k + width]
        # A second, spatially distinct traverse must see the jump in the same direction.
        witness = np.zeros_like(travel)
        for shift in (1, 2):
            alignment = np.einsum("ijk,ijk->ij", a[:-shift, :width], a[shift:, :width])
            agree = alignment * travel[:-shift] * travel[shift:] > 0
            for source, target in (
                (slice(shift, None), slice(None, -shift)),
                (slice(None, -shift), slice(shift, None)),
            ):
                np.maximum(
                    witness[target],
                    np.where(agree, abs(travel[source]), 0),
                    out=witness[target],
                )
        score = np.fmin(np.nan_to_num(abs(travel), nan=0), witness / 0.7)
        # Cut the largest single traverse, not innocent edges either side of a slip.
        i, j = np.nonzero(score > 0)
        largest = np.argmax(
            np.stack([abs(signed[i, j + k]) for k in range(span)]), axis=0
        )
        np.maximum.at(best, (i, j + largest), score[i, j])
    return best


def confidence(points, normals):
    """Horizontal (H,W-1) and vertical (H-1,W) edge maps, never crossing holes."""
    if points.shape != normals.shape or points.ndim != 3 or points.shape[-1] != 3:
        raise ValueError("need matching H x W x 3 point and normal grids")

    def tiled(p, n):
        result = np.empty((len(p), p.shape[1] - 1), "f4")
        for start in range(0, len(p), 128):
            lo, hi = max(start - 2, 0), min(start + 130, len(p))
            result[start : start + 128] = along_rows(p[lo:hi], n[lo:hi])[
                start - lo : start - lo + 128
            ]
        return result

    return tiled(points, normals), tiled(
        points.swapaxes(0, 1), normals.swapaxes(0, 1)
    ).T


def facing(points):
    """The mesh's own normal at every vertex, not normalised."""
    return np.cross(np.gradient(points, axis=0), np.gradient(points, axis=1))


def outward(points, normals):
    """Turn each normal to the side its own mesh faces, so travel keeps one sign."""
    sign = np.sign(np.einsum("ijk,ijk->ij", facing(points), normals))
    return normals * np.where(sign == 0, 1, sign)[..., None]


def trusted(points, normals):
    """Vertices where the supplied normals can be believed.

    A sheet switch bends the mesh for a few vertices. Where over a quarter of the 15 x 15
    vertices around one lean more than 14 degrees from the mesh, the normals are wrong, and
    a steady lean adds up like a jump.
    """
    own = facing(points)
    length = np.linalg.norm(own, axis=2)
    cosine = abs(np.einsum("ijk,ijk->ij", own, normals)) / np.where(length, length, 1)
    known = np.isfinite(cosine)
    lean, near = (
        uniform_filter(m.astype("f4"), 15, mode="constant")
        for m in (known & (cosine < 0.97), known)
    )
    return known & (lean <= 0.25 * near)


def stays(travel):
    """Mean height of the three vertices after each edge minus the three before it.

    `travel` is the height gained along every edge of a row; NaN marks a hole, and
    the result is NaN wherever the six vertices touch one.
    """
    hole = ~np.isfinite(travel)
    start = ((0, 0), (1, 0))
    height = np.pad(np.where(hole, 0, travel).cumsum(1), start)
    holes = np.pad(hole.cumsum(1), start)
    total = np.pad(height.cumsum(1), start)
    result = np.full(travel.shape, np.nan)
    j = np.arange(2, height.shape[1] - 3)
    step = (total[:, j + 4] - 2 * total[:, j + 1] + total[:, j - 2]) / 3
    result[:, j] = np.where(holes[:, j + 3] == holes[:, j - 2], step, np.nan)
    return result


def climb(points, normals):
    """Height gained across the sheet along every edge of a row."""
    return np.einsum(
        "ijk,ijk->ij", np.diff(points, axis=1), (normals[:, :-1] + normals[:, 1:]) / 2
    )


def kept_along_rows(points, normals, density):
    """Size of the jumps that stay, times sqrt(13 x sheets per voxel)."""
    sheets = np.maximum((density[:, :-1] + density[:, 1:]) / 2, 0)
    size = abs(stays(climb(points, normals))) * np.sqrt(13 * sheets)
    return np.nan_to_num(size, nan=0).astype("f4")


def kept_steps(points, normals, density):
    """Edge maps of jumps that stay, in voxels scaled to a 13-voxel sheet spacing.

    Six vertices in a row must be free of holes. The same jump counts for more where
    sheets are packed closer; density is sheets per voxel, NaN where unknown.
    """
    normals = outward(points, normals)
    return kept_along_rows(points, normals, density), kept_along_rows(
        points.swapaxes(0, 1), normals.swapaxes(0, 1), density.T
    ).T


def either(kept, spikes):
    """One score from both detectors: 1 is the published cutoff of the surer one.

    v0.15's review cutoff for jumps that stay, v0.11's for coherent spikes.
    """
    return tuple(np.maximum(a / 11.9, b / 19) for a, b in zip(kept, spikes))
