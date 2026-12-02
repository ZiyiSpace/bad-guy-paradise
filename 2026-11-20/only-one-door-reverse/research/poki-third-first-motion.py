"""Measure visible gear pixels from recorded screenshots, excluding fixed terrain."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image

root = Path(__file__).parent / "poki-live/third-first"
tag = sys.argv[1] if len(sys.argv) > 1 else "poki3-first-continuous-r6"
recording = json.loads((root / (tag + ".json")).read_text())
samples = []
for shot in recording["images"]:
    if not shot["state"].startswith("frame-"):
        continue
    pixels = np.asarray(Image.open(root / shot["file"]).convert("RGB"))
    mask = np.all(pixels == [171, 125, 80], axis=2)
    mask[:, :102] = False
    mask[:, 858:] = False
    mask[108:144, 102:822] = False
    mask[252:288, 138:858] = False
    mask[396:] = False
    mask[:65] = False
    mask[350:396, 775:835] = False
    components = []
    ys, xs = np.nonzero(mask)
    for sy, sx in zip(ys, xs):
        if not mask[sy, sx]:
            continue
        stack = [(int(sx), int(sy))]
        mask[sy, sx] = False
        points = []
        while stack:
            x, y = stack.pop()
            points.append((x, y))
            for nx, ny in [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]:
                if 0 <= nx < 960 and 0 <= ny < 540 and mask[ny, nx]:
                    mask[ny, nx] = False
                    stack.append((nx, ny))
        if len(points) < 80:
            continue
        x0, y0 = np.min(points, axis=0)
        x1, y1 = np.max(points, axis=0)
        if x1 - x0 < 30 or y1 - y0 < 30:
            continue
        cx, cy = (x0 + x1 + 1) / 2, (y0 + y1 + 1) / 2
        components.append([cx, cy])
    match = next((r for r in recording["records"] if r["frame"] == shot["frame"]), None)
    samples.append({"frame": shot["frame"], "at": match["at"] if match else None,
                    "centers": components})

all_centers = np.array([xy for s in samples for xy in s["centers"]])
distances = np.hypot(all_centers[:, 0] - 480, all_centers[:, 1] - 252)
centers = all_centers[(distances > 100) & (distances < 200)]
a = np.column_stack([2 * centers[:, 0], 2 * centers[:, 1], np.ones(len(centers))])
cx, cy, offset = np.linalg.lstsq(a, np.sum(centers * centers, axis=1), rcond=None)[0]
radius = math.sqrt(offset + cx * cx + cy * cy)
errors = np.abs(np.hypot(centers[:, 0] - cx, centers[:, 1] - cy) - radius)
inner = all_centers[np.hypot(all_centers[:, 0] - cx, all_centers[:, 1] - cy) < 100]
inner_radii = np.hypot(inner[:, 0] - cx, inner[:, 1] - cy)
result = {"circle_fit": {"center": [cx, cy], "radius": radius,
                         "mean_error": float(np.mean(errors)), "max_error": float(np.max(errors)),
                         "visible_centers": len(centers)},
          "inner_orbit": {"radius_mean": float(np.mean(inner_radii)),
                          "radius_range": [float(np.min(inner_radii)), float(np.max(inner_radii))],
                          "visible_centers": len(inner)},
          "samples": samples}
for sample in samples:
    sample["quarter_phases"] = [
        round(math.atan2(y - cy, x - cx) % (math.pi / 2), 4)
        for x, y in sample["centers"]]
(root / (tag + "-motion-fit.json")).write_text(json.dumps(result, indent=2))
print(json.dumps(result["circle_fit"], indent=2))
for sample in samples[:15]:
    print(sample["frame"], round(sample["at"]), sample["quarter_phases"])
