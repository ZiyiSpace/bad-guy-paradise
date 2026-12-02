"""Compare rendered source and current local PNGs without using runtime geometry."""
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent
RAW = BASE / "poki-live/part-two-fourth-door-raw"
TESTS = BASE.parent.parent / "only-one-door-replica/tests"


def terrain(path):
    rgb = np.asarray(Image.open(path).convert("RGB"))
    assert rgb.shape == (540, 960, 3)
    return rgb, (rgb == [58, 105, 85]).all(axis=2)


def fit(mask):
    yy, xx = np.where(mask)
    points = np.column_stack((xx, yy)).astype(float)[::3]
    assert len(points) > 100
    mean = points.mean(axis=0)
    _, vectors = np.linalg.eigh(np.cov((points - mean).T))
    direction = vectors[:, -1]
    angle = math.degrees(math.atan2(direction[1], direction[0]))
    angle = (angle + 90) % 180 - 90
    best = None
    for candidate in np.arange(angle - 3, angle + 3.01, .05):
        a = math.radians(candidate)
        u = np.array([math.cos(a), math.sin(a)])
        v = np.array([-math.sin(a), math.cos(a)])
        pu = points[:, 0] * u[0] + points[:, 1] * u[1]
        pv = points[:, 0] * v[0] + points[:, 1] * v[1]
        lo, hi, low, high = pu.min(), pu.max(), pv.min(), pv.max()
        area = (hi - lo + 3) * (high - low + 3)
        if best is None or area < best[0]:
            best = area, candidate, lo, hi, low, high, u, v
    _, angle, lo, hi, low, high, u, v = best
    center = (lo + hi) / 2 * u + (low + high) / 2 * v
    return {"center": [round(float(v), 2) for v in center],
            "angle": round(float(angle), 2), "length": round(float(hi - lo + 3), 2),
            "thickness": round(float(high - low + 3), 2)}


def compare():
    results = []
    for source, local, label, roi_box, circles in [
        ("poki4-stage5-short-return-dodge-0-initial.png", "2-4-5-plank-browser-main-start.png",
         "initial-board", [0, 390, 225, 430], []),
        ("poki4-stage5-short-return-dodge-2-frame-72.png", "2-4-5-plank-browser-main-lower-angle30.png",
         "lower-angle30", [210, 330, 465, 495], [(264, 450, 24), (480, 342, 24)]),
        ("poki4-stage5-short-return-dodge-27-frame-576.png", "2-4-5-plank-browser-main-board-stopped.png",
         "stopped-board", [95, 180, 361, 216], [(264, 198, 24)]),
    ]:
        a, ma = terrain(RAW / source)
        b, mb = terrain(TESTS / local)
        roi = np.zeros(ma.shape, dtype=bool)
        x0, y0, x1, y1 = roi_box
        roi[y0:y1, x0:x1] = True
        yy, xx = np.indices(ma.shape)
        for cx, cy, radius in circles:
            roi[(xx - cx) ** 2 + (yy - cy) ** 2 <= radius ** 2] = False
        union = int(np.sum((ma | mb) & roi))
        assert union > 0
        iou = int(np.sum((ma & mb) & roi)) / union
        if label == "initial-board":
            assert iou == 1.0
        pair = Image.new("RGB", (1920, 540))
        pair.paste(Image.fromarray(a), (0, 0))
        pair.paste(Image.fromarray(b), (960, 0))
        output = "2-4-5-plank-" + label + "-source-local.png"
        pair.save(BASE / output)
        source_fit, local_fit = fit(ma & roi), fit(mb & roi)
        results.append({"state": label, "source": "poki-live/part-two-fourth-door-raw/" + source,
                        "local": "../../only-one-door-replica/tests/" + local, "comparison": output,
                        "roi": roi_box, "excluded_circles": circles, "terrain_iou": iou,
                        "source_fit": source_fit, "local_fit": local_fit,
                        "angle_delta": round(local_fit["angle"] - source_fit["angle"], 2)})
    result = {"comparisons": results, "ready_for_1_to_1": False,
              "limits": "Initial board mask matches. Dynamic screenshots are similar states, not synchronized times. "
                        "Fits have aliasing and circle-exclusion bias. Gears, player, doors, HUD, exact timing and phone are not validated here."}
    (BASE / "poki-part-two-plank-pixels.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))
    return result


if __name__ == "__main__":
    compare()
