"""Compare visible solid silhouettes, retaining raster/animation discrepancies."""
import json
from pathlib import Path
import numpy as np
from PIL import Image

research = Path(__file__).resolve().parent
replica = research.parent.parent / "only-one-door-replica"
names = [
    "poki13-1-walk-probe-0-initial.png",
    "poki13-2-initial-confirmation-final.png",
    "poki13-3-initial-confirmation-final.png",
    "poki13-4-initial-confirmation-final.png",
    "poki13-5-independent-successor-confirmation-final.png",
]
results = []
for stage, name in enumerate(names, 1):
    original = research / "poki-live/thirteenth-door-raw" / name
    local = replica / "tests" / f"1-13-{stage}-gravity-start.png"
    a, b = np.asarray(Image.open(original))[:, :, :3], np.asarray(Image.open(local))[:, :, :3]
    assert a.shape == b.shape == (540, 960, 3)
    ma, mb = np.all(a == [74, 59, 52], axis=2), np.all(b == [74, 59, 52], axis=2)
    mask = np.ones(ma.shape, dtype=bool)
    mask[:75, :130] = False  # original menu icons
    mask[:35, 415:550] = False  # progress HUD
    mask[539:] = False  # one-pixel source framebuffer border
    mask[140:185, 60:105] = False  # stage 5 door
    mask[320:400, 850:915] = False  # stage 1..4 door
    diff = (ma != mb) & mask
    ys, xs = np.where(diff)
    union = (ma | mb) & mask
    results.append({
        "id": f"1-13-{stage}", "source": str(original.relative_to(research)),
        "local": "../../only-one-door-replica/tests/" + local.name,
        "compared_pixels": int(mask.sum()), "solid_mismatch_pixels": int(diff.sum()),
        "solid_intersection_over_union": float(((ma & mb) & mask).sum() / union.sum()),
        "mismatch_bbox": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None,
    })
report = {
    "method": "Exact dark-solid RGB mask on current initial Canvas images; exclude HUD, door and source border.",
    "results": results,
    "caveat": "Residual one-pixel block edges, saw teeth and button silhouette remain. "
              "A static terrain comparison does not verify triggers, sprites, physics or every branch.",
    "ready_for_1_to_1": False,
}
(research / "poki-gravity-terrain-comparison.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
