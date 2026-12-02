"""Fit oriented plank rectangles to rendered PNGs, independent of replica code."""
from pathlib import Path
import json
import math
import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent
RAW = BASE / "poki-live/part-two-fourth-door-raw"
TAGS = ["poki4-stage5-center-ride", "poki4-stage5-short-return-dodge"]
measurements = []
for tag in TAGS:
    run = json.loads((RAW / (tag + ".json")).read_text())
    by_frame = {r["frame"]: r for r in run["records"]}
    for shot in run["images"]:
        if shot["state"] in ["final"] or shot["frame"] < 25:
            continue
        rgb = np.asarray(Image.open(RAW / shot["file"]).convert("RGB"))
        yy, xx = np.indices(rgb.shape[:2])
        mask = (rgb == [58, 105, 85]).all(axis=2)
        mask[:60] = False
        mask[144:219, 27:69] = False
        record = by_frame[shot["frame"]]
        centers = [(228, 198), (480, 342), (732, 198), (264, 450), (696, 450)]
        # Circle peaks above and below the 18px board remain separable even when
        # their central holes are covered by the board.
        peaks = []
        i = 72
        while i < 654:
            if not (mask[183, i] and mask[213, i]):
                i += 3
                continue
            first = i
            while i < 654 and mask[183, i] and mask[213, i]:
                i += 3
            if 6 <= i-first <= 36:
                peaks.append((first+i-3)/2)
        moving = [p for p in peaks if abs(p-228) > 30]
        centers.append((moving[0] if moving else 480, 198))
        for cx, cy in centers:
            radius = 23
            if cx == 228 and cy == 198:
                circles = [o for o in record.get("coloredObjects", [])
                           if o["w"] >= 45 and abs(o["x"]+o["w"]/2-228) < 9
                           and abs(o["y"]+o["h"]/2-198) < 9
                           and .8 < o["w"]/o["h"] < 1.2]
                if circles:
                    radius = max(radius, max(o["w"] for o in circles)/2+7)
            mask[(xx-cx)**2+(yy-cy)**2 <= radius**2] = False
        points = np.column_stack((xx[mask][::3], yy[mask][::3])).astype(float)
        if len(points) < 50:
            continue
        mean = points.mean(axis=0)
        _, vectors = np.linalg.eigh(np.cov((points-mean).T))
        direction = vectors[:, -1]
        angle = math.degrees(math.atan2(direction[1], direction[0]))
        while angle > 90:
            angle -= 180
        while angle < -90:
            angle += 180
        best = None
        for candidate in np.arange(angle-4, angle+4.01, .05):
            a = math.radians(candidate)
            u = np.array([math.cos(a), math.sin(a)])
            v = np.array([-math.sin(a), math.cos(a)])
            pu = points[:, 0]*u[0]+points[:, 1]*u[1]
            pv = points[:, 0]*v[0]+points[:, 1]*v[1]
            lo, hi, low, high = pu.min(), pu.max(), pv.min(), pv.max()
            area = (hi-lo+3)*(high-low+3)
            if best is None or area < best[0]:
                best = (area, candidate, lo, hi, low, high, u, v)
        _, angle, lo, hi, low, high, u, v = best
        cropped_left = bool(points[:, 0].min() <= 3)
        cropped_right = bool(points[:, 0].max() >= 954)
        midpoint = (lo+hi)/2
        if cropped_left:
            midpoint = hi+1.5-126
        elif cropped_right:
            midpoint = lo-1.5+126
        center = midpoint*u+(low+high)/2*v
        measurements.append({
            "file": shot["file"], "frame": shot["frame"],
            "state": shot["state"], "at_ms": record.get("at"),
            "center": [round(float(q), 2) for q in center],
            "angle_degrees": round(float(angle), 2),
            "observed_length": round(float(hi-lo+3), 2),
            "thickness": round(float(high-low+3), 2),
            "cropped_left": cropped_left, "cropped_right": cropped_right,
            "method": "PNG terrain mask; circular gears excluded; minimum-area oriented rectangle.",
        })
out = BASE / "poki-part-two-fourth-fifth-plank-measurements.json"
out.write_text(json.dumps(measurements, indent=2)+"\n")
print(json.dumps({"output": str(out), "measurements": measurements}, ensure_ascii=False))
