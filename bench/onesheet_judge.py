"""The pieces of ``sheetvote clean`` in the layout that the judge of OneSheet reads (github.com/praysimanjuntak/onesheet).

    sheetvote clean PHerc0139 wraps/w* --out cleaned
    python bench/onesheet_judge.py cleaned cut
    python onesheet/src/winding/wraps_check.py pherc139-unrolled/turns wraps cut result.json

``wraps`` = the 37 published sheets w023 to w059 of PHerc. 139 in the voxels of scan 20250728140407 (get_wraps.py of
github.com/AndreasHad04/pherc139-unrolled fetches them).
"""
import glob
import json
import os
import shutil
import sys

cleaned, out = sys.argv[1:3]
for report in glob.glob(os.path.join(cleaned, "*.report.json")):
    trace = os.path.basename(report)[:-len(".report.json")]
    os.makedirs(os.path.join(out, trace), exist_ok=True)
    for piece in glob.glob(os.path.join(glob.escape(os.path.join(cleaned, trace)) + "_p*", "meta.json")):
        folder = os.path.dirname(piece)
        target = os.path.join(out, trace, "sheetvote", "piece_" + folder.rsplit("_p", 1)[1])
        os.makedirs(target)
        shutil.copy(os.path.join(folder, "x.tif"), target)
        with open(piece) as f, open(os.path.join(target, "meta.json"), "w") as g:
            json.dump({"onesheet_origin_rc": json.load(f)["first_row_column"]}, g)
