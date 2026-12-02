"""Measure only saved visible canvas pixels and the recorded grey door."""
import json
from pathlib import Path

import numpy as np
from PIL import Image

root = Path(__file__).parent / "poki-live/third-third"
record = json.loads((root / "poki3-third-continuous-r3.json").read_text())
frames = {r["frame"]: r for r in record["records"]}
output = []
for image in record["images"]:
    pixels = np.asarray(Image.open(root / image["file"]).convert("RGB"))
    mask = np.all(pixels == [171, 125, 80], axis=2)
    mask[252:288] = False
    mask[:72, :145] = False
    mask[:30, 410:550] = False
    frame = frames.get(image["frame"], {})
    door = frame.get("door")
    if door:
        x, y = max(0, door["x"]-9), max(0, door["y"]-9)
        mask[y:min(540, y+door["h"]+18), x:min(960, x+door["w"]+18)] = False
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
            center = (lo+hi+1)/2
            radius = float(np.linalg.norm(center-[480, 252]))
            points.append({"center": center.tolist(), "radius": radius,
                           "ring": "inner" if radius < 190 else "outer"})
    output.append({"frame": image["frame"], "state": image["state"],
                   "at": frame.get("at"), "stars": points})
doors = np.asarray([[r["door"]["x"]+13.5, r["door"]["y"]+15]
                    for r in record["records"]
                    if r.get("door") and r["door"]["w"] == 27 and r["door"]["h"] == 30])
c, _, _, _ = np.linalg.lstsq(np.column_stack([2*doors, np.ones(len(doors))]),
                             (doors*doors).sum(axis=1), rcond=None)
radius = float((c[2]+c[0]**2+c[1]**2)**0.5)
door_fit = {"center": c[:2].tolist(), "radius": radius, "samples": len(doors),
            "meanError": float(np.abs(np.linalg.norm(doors-c[:2], axis=1)-radius).mean())}
path = root / "source-third-orbit-visible-fit.json"
path.write_text(json.dumps({"frames": output, "door": door_fit}, indent=2))
print("door", door_fit)
for row in output:
    print(row["frame"], row["state"],
          {ring: [round(p["radius"], 2) for p in row["stars"] if p["ring"] == ring]
           for ring in ["inner", "outer"]})
