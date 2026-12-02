"""Compare canonical 1-6 Platforms replay terrain, excluding HUD and actors."""
import json
from pathlib import Path
import numpy as np
from PIL import Image

research = Path(__file__).resolve().parent
tests = research.parent.parent / "only-one-door-replica/tests"
raw = research / "poki-live/part-two-second-door-raw"
names = [
    "poki2-2-1-stay-left-final-ferry-0-initial.png",
    "poki2-2-2-reversal-left-jumps-main-0-initial.png",
    "poki2-2-3-alternating-stack-edge-jump-main-0-initial.png",
    "poki2-2-4-forward-jumping-probe-0-initial.png",
    "poki2-2-5-first-stair-change-probe-0-initial.png",
]
results = []
for stage, name in enumerate(names, 1):
    original = np.array(Image.open(raw / name).convert("RGB"))
    local_name = f"1-6-{stage}-shapes-main-start.png"
    local = np.array(Image.open(tests / local_name).convert("RGB"))
    assert original.shape == local.shape == (540, 960, 3)
    mask = np.ones((540, 960), dtype=bool)
    mask[:75] = False
    for x in [114, 834]:
        mask[310:365, x-30:x+45] = False
    for x,y in [(222,222),(114,222),(222,402)]:
        mask[y-15:y+45,x-30:x+45] = False
    solid = np.array([217, 91, 43])
    a = np.max(np.abs(original.astype(int)-solid),axis=2) <= 2
    b = np.max(np.abs(local.astype(int)-solid),axis=2) <= 2
    union = int(np.count_nonzero((a | b) & mask))
    iou = int(np.count_nonzero(a & b & mask)) / union
    results.append(dict(id=f"1-6-{stage}", source=name, local=local_name,
                        initial_terrain_mask_iou=iou,
                        full_frame_exact_match=bool(np.array_equal(original,local))))
    Image.fromarray(np.concatenate([original,local],axis=1)).save(
        research / f"poki-platforms-refresh-{stage}-source-local.png")
report = dict(method="Actual current-browser RGB terrain-mask comparison against frozen original initial PNGs.",
              results=results,ready_for_1_to_1=False,
              limitations=["Input timing, colliders, spawn animation and HUD remain reconstructed.",
                           "Initial terrain agreement does not establish motion agreement.",
                           "Historical 2-2 raw filenames are Platforms replays from the first campaign, now mapped to 1-6."])
(research / "poki-platforms-refresh-pixel-comparison.json").write_text(
    json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
assert all(r["initial_terrain_mask_iou"] > .99 for r in results)
