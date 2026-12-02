"""Compare current five silhouettes with the frozen original initial images."""
import json
from pathlib import Path
import numpy as np
from PIL import Image

root = Path(__file__).resolve().parent
replica = root.parent.parent / "only-one-door-replica"
names = [
    "poki14-1-initial-entry-final.png",
    "poki14-2-successor-check-final.png",
    "poki14-3-successor-check-final.png",
    "poki14-4-successor-check-final.png",
    "poki14-5-successor-check-final.png",
]
source = json.loads((root / "poki-platform-changes-live-observations.json").read_text())
results = []
for i, name in enumerate(names, 1):
    original = root / "poki-live/fourteenth-door-raw" / name
    local = replica / "tests" / f"1-14-{i}-changing-start.png"
    a, b = np.asarray(Image.open(original))[:, :, :3], np.asarray(Image.open(local))[:, :, :3]
    assert a.shape == b.shape == (540, 960, 3)
    ma, mb = np.all(a == [64, 50, 43], axis=2), np.all(b == [64, 50, 43], axis=2)
    mask = np.ones((540, 960), dtype=bool)
    mask[:75, :130] = False
    mask[:36, 410:555] = False
    mask[:65, 800:] = False
    mask[539:] = False
    x, y, w, h = source["stages"][i-1]["geometry"].get(
        "door_outer", source["stages"][i-1]["geometry"].get(
            "revealed_center_door_approximately", [462, 468, 36, 36]))
    mask[max(y-5, 0):y+h+5, max(x-5, 0):x+w+5] = False
    diff = (ma != mb) & mask
    ys, xs = np.where(diff)
    results.append(dict(id=f"1-14-{i}", source=str(original.relative_to(root)),
        local="../../only-one-door-replica/tests/" + local.name,
        compared_pixels=int(mask.sum()), solid_mismatch_pixels=int(diff.sum()),
        solid_intersection_over_union=float(((ma & mb) & mask).sum() / ((ma | mb) & mask).sum()),
        mismatch_bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None))
report = dict(method="Exact dark-terrain RGB mask; current browser initial images versus frozen source, excluding HUD/door.",
    results=results, caveat="Initial shape comparison only. Buttons, saw silhouette, sprite and pixel edges remain different; no proof of trigger/physics parity.",
    ready_for_1_to_1=False)
(root / "poki-changing-terrain-comparison.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
