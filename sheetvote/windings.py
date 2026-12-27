"""What a finished spiral fit is good for: one flat surface for every winding, ready for an ink model.

villa's fitter writes every winding with a vertex each 20 voxels of its round model.  In the pressed scroll they lie 25 to 30
voxels apart, so letters come out narrow; the windings also run on where the papyrus has ended.  Here the vertices are spread
evenly, everything outside of the masked scan is cut off, and support.tif says where a patch lies on the winding.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import tifffile
from scipy.ndimage import uniform_filter1d
from scipy.spatial import cKDTree

from . import tifxyz
from .links import polar
from .surface import Scan
from .votes import normals

NEAR = 3.0                                                       # voxels; a patch as close as this confirms the winding
LEAST = 0.3                                                      # cm2, smallest winding to write


def even(net, wide=None, step=tifxyz.SPACING):
    """The same surface with vertices ``step`` voxels apart.  Rows and columns move as a whole, by the median distance to the next one.
    ``wide``: the net that the distances of the rows are taken from, so that all windings of a fit keep the same rows."""
    places = []
    for axis, q in enumerate((net if wide is None else wide, net)):
        gap = np.linalg.norm(np.diff(q, axis=axis), axis=-1)
        gap = gap if axis == 0 else gap.T
        known, i = np.isfinite(gap).sum(1) >= 5, np.arange(len(gap))
        if not known.any():
            return None                                          # a scrap, too small to measure
        middle = np.interp(i, i[known], np.nanmedian(gap[known], axis=1))
        at = np.r_[0, np.cumsum(uniform_filter1d(middle, 7, mode="nearest"))]
        places.append(np.interp(np.arange(0, at[-1], step), at, np.arange(len(at))))
    return tifxyz.sample(net, *places)


class Patches:
    """The vertices of all patches, to ask where one of them lies on a surface."""

    def __init__(self, folders):
        nets = [net for net in (tifxyz.read_tifxyz(folder)[0] for folder in folders) if min(net.shape[:2]) > 1]
        ok = [np.isfinite(net[..., 0]) for net in nets]
        self.place = np.concatenate([net[k] for net, k in zip(nets, ok)]).astype("f4")
        self.side = np.concatenate([normals(net)[k] for net, k in zip(nets, ok)]).astype("f4")
        self.tree = cKDTree(self.place)

    def on(self, points):
        distance, k = self.tree.query(points, k=32, distance_upper_bound=tifxyz.SPACING, workers=-1)
        k = np.minimum(k, len(self.place) - 1)
        off = np.abs(((points[:, None] - self.place[k]) * self.side[k]).sum(-1))
        return ((off <= NEAR) & np.isfinite(distance)).any(1)


def windings(scroll, fit, made, out, *, add=0, name=None, say=print):
    """FIT = the folder with wNNN_spliced that the fitter wrote, MADE = the folder of `sheetvote spiral` for this window
    -> OUT/NAME_wNNN (tifxyz, laid out like the published sheets) and OUT/windings.csv"""
    nets = {int(p.name[1:4]): tifxyz.read_tifxyz(p)[0] for p in sorted(Path(fit).glob("w[0-9][0-9][0-9]_spliced"))}
    if not nets:
        raise SystemExit(f"{fit}: no wNNN_spliced in it; the fitter writes them at the end, to RUN/meshes/")
    data, out, factor = Path(made) / "dataset", Path(out), 2 ** scroll.level      # the fit is in voxels of the patches; files are in full voxels of the scan
    folders = sorted(p.parent for p in (data / "verified_patches").glob("*/meta.json"))
    if not folders:
        raise SystemExit(f"{data}: no patches; --spiral is the folder that `sheetvote spiral` made for this window")
    if next(out.glob("*_w[0-9]*"), None):
        raise SystemExit(f"{out} holds windings already; take another folder")
    wide = np.concatenate(list(nets.values()), 1)
    scan = Scan(scroll.scan, scroll.scan_level, 2 ** (scroll.scan_level - scroll.level), np.nanmin(wide, (0, 1)) - 8, np.nanmax(wide, (0, 1)) + 9)
    patches = Patches(folders)
    # the first row is the top of the scroll, and the normal points away from the middle, which the written side faces
    rising = np.nanmedian(np.diff(wide[..., 0], axis=0)) > 0
    down = 1 if rising == (scroll.top_down is not False) else -1
    place, side = wide[::9, ::9], normals(wide)[::9, ::9] * down
    ok = np.isfinite(place[..., 0])
    distance = lambda p: polar(data / "umbilicus.json", p)[1]
    along = 1 if np.median(distance(place[ok] + side[ok]) - distance(place[ok])) > 0 else -1
    name, square = name or f"{scroll.name}_z{np.nanmin(wide[..., 0]) * factor:05.0f}", (tifxyz.SPACING * scroll.um * 1e-4) ** 2
    table, total, sure = "name,area_cm2,with_a_patch,z_low,z_high\n", 0.0, 0.0
    out.mkdir(parents=True, exist_ok=True)
    for number, net in nets.items():
        net = even(net, wide)
        if net is None:
            continue
        net = net[::down, ::along]
        ok = np.isfinite(net[..., 0])
        ok[ok] = scan.at(net[ok]) > 0
        if ok.sum() * square < LEAST:
            continue
        box = tuple(slice(k.min(), k.max() + 1) for k in np.nonzero(ok))
        ok, net = ok[box], np.where(ok[..., None], net, np.nan)[box]
        support = np.zeros(ok.shape, "u1")
        support[ok] = patches.on(net[ok])
        title = f"{name}_w{number + add:03d}"
        tifxyz.write_tifxyz(out, title, tifxyz.tifxyz_files(net * factor, spacing=tifxyz.SPACING * factor, um=scroll.um / factor, uuid=title, volume=scroll.volume,
                                                            source="sheetvote + villa fit_spiral", winding=number + add, winding_in_the_fit=number))
        tifffile.imwrite(out / title / "support.tif", support, compression="adobe_deflate")
        area, share = ok.sum() * square, support.sum() / ok.sum()
        table += f"{title},{area:.2f},{share:.2f},{np.nanmin(net[..., 0]) * factor:.0f},{np.nanmax(net[..., 0]) * factor:.0f}\n"
        total, sure = total + area, sure + area * share
    (out / "windings.csv").write_text(table)
    say(f"{table.count(chr(10)) - 1} windings, {total:.0f} cm2 of papyrus, a patch lies on {sure:.0f} cm2 of it -> {out}")
