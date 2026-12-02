from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
from scipy.ndimage import label, find_objects
import json

root = Path(__file__).parent / "poki-live/third-twelfth"
files = sorted(root.glob("guide-*.png"), key=lambda p: float(p.stem.split("-")[-1]))
for stage, (a, b) in enumerate([(932, 952), (953, 984), (985, 994), (995, 1021), (1022, 1049)], 1):
    chosen = [f for f in files if a <= float(f.stem.split("-")[-1]) <= b]
    out = Image.new("RGB", (1600, ((len(chosen) + 3) // 4) * 250), "#151515")
    draw = ImageDraw.Draw(out)
    for i, f in enumerate(chosen):
        out.paste(Image.open(f).resize((400, 225)), ((i % 4) * 400, (i // 4) * 250))
        draw.text(((i % 4) * 400 + 8, (i // 4) * 250 + 228), f.stem, fill="white")
    out.save(root / f"stage{stage}-contact.png")

positions = []
for f in files:
    t = float(f.stem.split("-")[-1])
    im = np.asarray(Image.open(f).convert("RGB").resize((960, 540), Image.Resampling.NEAREST)).astype(int)
    mask = (im[:, :, 0] - im[:, :, 1] > 30) & (im[:, :, 0] > 80)
    # Exclude UI and static walls. Components that meet the floor are separated
    # by the companion's visible notched lower corners.
    mask[:80, :] = False
    mask[:, :31] = False
    if 993 <= t <= 1018:
        mask[:108, :] = False
        mask[419:, :] = False
        mask[:, :318] = False
        mask[:, 642:] = False
    elif 953 < t < 981:
        mask[389:, :] = False
        mask[:, :145] = False
        mask[:, 607:] = False
    elif 1022 <= t <= 1047:
        for y in [39, 111, 252, 393]:
            mask[y:y + 36, :] = False
        mask[:, 930:] = False
    else:
        continue
    labs, _ = label(mask)
    boxes = []
    for ys, xs in find_objects(labs):
        w, h = xs.stop - xs.start, ys.stop - ys.start
        if 993 <= t <= 1018 and 26 <= w <= 300 and 24 <= h <= 300 or 26 <= w <= 38 and 23 <= h <= 35:
            boxes.append([xs.start, ys.start, w, h])
    positions.append({"time": t, "boxes": boxes})
(root / "visible-block-positions.json").write_text(json.dumps(positions, indent=2))
print(json.dumps(positions))
