"""Compare frozen original pixels with the current rendered local terrain."""
import json
from pathlib import Path
import numpy as np
from PIL import Image

research = Path(__file__).resolve().parent
replica = research.parent.parent / "only-one-door-replica"
raw = research / "poki-live/fifteenth-door-raw"
sources = [
    "poki15-1-initial-settled.png",
    "poki15-2-left-door-probe-0-initial.png",
    "poki15-3-blocked-right-probe-0-initial.png",
    "poki15-4-first-column-gap-probe-0-initial.png",
    "poki15-5-observed-original-initial-0-initial.png",
]
results = []
for stage, source in enumerate(sources, 1):
    local = replica / f"tests/1-15-{stage}-loop-start.png"
    a = np.array(Image.open(raw / source).convert("RGB").resize((960, 540)))[:,:,:3]
    b = np.array(Image.open(local).convert("RGB").resize((960, 540)))[:,:,:3]
    # Match measured terrain color, excluding HUD and the independently drawn door.
    ma = np.max(np.abs(a.astype(int) - np.array([61, 30, 15])), axis=2) <= 4
    mb = np.max(np.abs(b.astype(int) - np.array([61, 30, 15])), axis=2) <= 4
    valid = np.ones((540, 960), dtype=bool)
    valid[:65, :140] = False
    valid[:36, 410:550] = False
    doors = [[426, 180], [30, 324], [174, 324], [912, 252], [210, 72]]
    x,y = doors[stage-1]
    valid[y:y+36, x:x+36] = False
    union = ((ma | mb) & valid).sum()
    intersection = ((ma & mb) & valid).sum()
    diff = (ma != mb) & valid
    overlay = np.full((540,960,3), [171,112,80], dtype=np.uint8)
    overlay[(ma & mb) & valid] = [61,30,15]
    overlay[ma & ~mb & valid] = [220,45,70]
    overlay[mb & ~ma & valid] = [20,150,220]
    image = f"poki-loop-terrain-{stage}-difference.png"
    Image.fromarray(overlay).save(research / image)
    results.append(dict(id=f"1-15-{stage}", source=source, local=local.name,
        terrain_iou=float(intersection/union), different_pixels=int(diff.sum()),
        original_terrain_pixels=int((ma&valid).sum()), local_terrain_pixels=int((mb&valid).sum()),
        difference_image=image))
report = dict(method="Independent RGB terrain masks from frozen original and current browser PNGs; red=missing, blue=extra.",
    excluded="HUD and door outlines; black sprite not terrain.",
    results=results, ready_for_1_to_1=False,
    limitation="Initial static terrain only. Does not validate moving hazards, collision boxes, triggers or branch fidelity.")
(research / "poki-loop-terrain-comparison.json").write_text(json.dumps(report, indent=2)+"\n")
print(json.dumps(report, indent=2))
