"""Where the public data of a scroll lies.  scrolls.json holds the surface predictions and sheet normals of the team."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from importlib.resources import files


@dataclass
class Scroll:
    name: str
    volume: str                                                  # name of the scan
    level: int                                                   # level of the scan the patches are in
    um: float                                                    # voxel size at that level
    surface: str                                                 # surface prediction: folder, URL or key of the bucket
    fields: list = field(default_factory=list)                   # nx, ny, grad_mag; empty = votes only
    fields_level: int = 0
    fields_matrix: list | None = None
    fields_scale: float = 1.0
    scan: str = ""                                               # the masked scan; patches outside of it are dropped
    scan_level: int = 0
    middle: str = ""                                             # its middle line in full voxels of the scan: key of the bucket (drawn by the team) or URL
    top_down: bool | None = None                                 # is the lowest slice the top of the scroll?  None = the catalogue does not say


def known() -> dict:
    return json.loads((files("sheetvote") / "scrolls.json").read_text(encoding="utf-8"))


def find(name: str) -> Scroll:
    table = known()
    if name not in table:
        raise SystemExit(f"{name} is not in scrolls.json; known: {', '.join(sorted(table))}")
    return Scroll(name=name, **table[name])
