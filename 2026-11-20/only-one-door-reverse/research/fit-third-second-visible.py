"""Fit moving stars from saved, displayed source images only."""
import itertools
import json
from pathlib import Path

import numpy as np
from PIL import Image

root = Path(__file__).parent / "poki-live/third-second"
record = json.loads((root / "poki3-second-continuous-r19.json").read_text())
terrain = [(66, 0, 36, 432), (858, 0, 36, 432), (138, 108, 720, 36),
           (174, 144, 36, 144), (102, 324, 756, 108),
           (104, 180, 32, 4), (140, 216, 32, 4),
           (104, 252, 32, 4), (140, 288, 32, 4), (498, 288, 36, 36),
           (786, 288, 36, 36)]
times = {r["frame"]: r["at"] / 1000 for r in record["records"]}
output = []
for image in record["images"]:
    pixels = np.asarray(Image.open(root / image["file"]).convert("RGB"))
    mask = np.all(pixels == [171, 125, 80], axis=2)
    for x, y, w, h in terrain:
        mask[y:y+h, x:x+w] = False
    mask[:72, :145] = False
    mask[:72, 800:] = False
    points = []
    for yy, xx in zip(*np.where(mask)):
        if not mask[yy, xx]:
            continue
        todo, component = [(int(xx), int(yy))], []
        mask[yy, xx] = False
        while todo:
            x, y = todo.pop()
            component.append((x, y))
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = x+dx, y+dy
                if 0 <= nx < 960 and 0 <= ny < 540 and mask[ny, nx]:
                    mask[ny, nx] = False
                    todo.append((nx, ny))
        a = np.asarray(component)
        lo, hi = a.min(axis=0), a.max(axis=0)
        size = hi-lo+1
        if len(a) >= 200 and np.all(size >= 28) and np.all(size <= 40):
            points.append(((lo+hi+1)/2).tolist())
    best = None
    a = np.asarray(points)
    if len(a) >= 3:
        for triple in itertools.combinations(range(len(a)), 3):
            b = a[list(triple)]
            c, _, _, _ = np.linalg.lstsq(
                np.column_stack([2*b, np.ones(3)]), (b*b).sum(axis=1), rcond=None)
            radius_sq = c[2] + c[0]**2 + c[1]**2
            if radius_sq <= 0:
                continue
            radius = radius_sq**0.5
            if not 95 < radius < 155:
                continue
            errors = np.abs(np.linalg.norm(a-c[:2], axis=1)-radius)
            good = errors < 2
            score = (int(good.sum()), -float(errors[good].mean()))
            if best is None or score > best["score"]:
                best = {"score": score, "center": c[:2].tolist(),
                        "radius": radius, "error": float(errors[good].mean())}
    output.append({"frame": image["frame"], "time": times.get(image["frame"]),
                   "state": image["state"], "centers": points, "fit": best})
path = root / "source-second-orbit-visible-fit.json"
path.write_text(json.dumps(output, indent=2))
print(path)
for o in output:
    if o["fit"] and not o["state"].startswith("frame-"):
        print(o["frame"], o["time"], o["state"], o["fit"])
