"""Compare current screenshots against fixed source terrain masks, excluding moving entities."""
import json
from pathlib import Path
import numpy as np
from PIL import Image

research = Path(__file__).resolve().parent
local = research.parents[1] / "only-one-door-replica/tests"
raw = research / "poki-live/eleventh-door-raw"
pairs = [
    ("1-11-1", "poki11-1-first-crossing-0-approach-running-saw.png",
     [(30, 320, 930, 360)]),
    ("1-11-2", "poki11-2-double-crossing-0-approach.png",
     [(30, 320, 930, 360)]),
    ("1-11-3", "poki11-3-continuous-top-route-0-left-approach.png",
     [(35, 245, 170, 288), (330, 145, 640, 288), (850, 250, 900, 288)]),
    ("1-11-4", "poki11-4-idle-saw-positions-0-saw-positions-observed.png",
     [(125, 110, 225, 180), (125, 310, 225, 375)]),
    ("1-11-5", "poki11-5-upper-to-lower-transfer-0-approach-edge.png",
     [(125, 105, 210, 144), (850, 390, 900, 432)])
]
results = []
for id_, name, excluded in pairs:
    a = np.array(Image.open(raw / name).convert("RGB"))
    b = np.array(Image.open(local / (id_ + "-saws-start.png")).convert("RGB"))
    mask = np.ones(a.shape[:2], dtype=bool)
    mask[:72] = False
    for x0, y0, x1, y1 in excluded:
        mask[y0:y1, x0:x1] = False
    brown = np.array([114, 79, 58])
    src = np.all(a == brown, axis=2)
    dst = np.all(b == brown, axis=2)
    mismatch = mask & (src != dst)
    ys, xs = np.where(mismatch)
    overlay = a.copy()
    overlay[mismatch] = [255, 0, 180]
    file = "poki-saws-" + id_ + "-terrain-difference.png"
    Image.fromarray(overlay).save(research / file)
    results.append(dict(id=id_, source=name, local=id_ + "-saws-start.png",
        compared_pixels=int(mask.sum()), differing_brown_pixels=int(mismatch.sum()),
        mismatch_bounds=None if len(xs) == 0 else [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
        excluded_rectangles=excluded, overlay=file))
output = dict(method="Exact brown terrain masks, observed source vs current browser screenshots. Fixed exclusions omit HUD, players, doors, and variable saw poses.",
    results=results, caveat="Terrain comparisons are not whole-game fidelity scores and do not verify trigger or collision edges.")
(research / "poki-saws-terrain-comparison.json").write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps(output, indent=2))
