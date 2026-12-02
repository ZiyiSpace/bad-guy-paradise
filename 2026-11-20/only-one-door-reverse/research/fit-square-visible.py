import json
from pathlib import Path
import numpy as np
from PIL import Image

base = Path("/tmp/poki-part-two-fourth-door-raw")
color = np.array([58, 105, 85])
out = {}
for tag in ["poki4-stage3-straight", "poki4-stage3-hop-square", "poki4-stage3-balanced-long", "poki4-stage3-full-route"]:
    source = json.loads((base / (tag + ".json")).read_text())
    fitted = []
    for image in source["images"]:
        mask = np.all(np.asarray(Image.open(base / image["file"]).convert("RGB")) == color, axis=2)
        row = next((r for r in source["records"] if r["frame"] == image["frame"]), None)
        if row is None:
            continue
        square = mask[80:500, 295:667].copy()
        stack = [(185, 226)]
        visited = np.zeros_like(square)
        while stack:
            x, y = stack.pop()
            if x < 0 or x >= square.shape[1] or y < 0 or y >= square.shape[0] or visited[y, x] or not square[y, x]:
                continue
            visited[y, x] = True
            stack.extend([(x-1,y),(x+1,y),(x,y-1),(x,y+1)])
        ys, xs = np.nonzero(visited)
        if len(xs):
            xs = xs + 295; ys = ys + 80
            # The fourth angular moment identifies an equal-sided square modulo 90 degrees.
            z = xs - 479.5 + 1j * (ys - 305.5)
            moment = np.mean(z ** 4)
            angle = np.degrees(np.angle(-moment)) / 4
        else:
            angle = None
        bridge_x, bridge_y = [], []
        for x in range(120, 280, 3):
            solid = np.flatnonzero(mask[72:325, x])
            if len(solid):
                bridge_x.append(x); bridge_y.append(solid[0] + 72)
        bridge_fit = None
        if len(bridge_x) > 30:
            slope, intercept = np.polyfit(bridge_x, bridge_y, 1)
            bridge_fit = {"angle": float(np.degrees(np.arctan(slope))), "slope": float(slope),
                          "intercept": float(intercept), "samples": len(bridge_x)}
        right = np.flatnonzero(mask[291, 670:859])
        left_edge = int(right[0] + 670) if len(right) else 858
        fitted.append({"image": image["file"], "frame": row["frame"], "at": row.get("at"),
                       "state": row["state"], "square_angle_mod90": angle,
                       "bridge_top": bridge_fit, "extension_left": left_edge})
    out[tag] = fitted
print(json.dumps(out, indent=2))
