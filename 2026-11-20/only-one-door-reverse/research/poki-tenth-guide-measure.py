"""Measure rendered video pixels without treating guide timing as native input."""
import json
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import label, find_objects

root = Path(__file__).parent / "poki-live/third-ninth"
times = [734.5, 735, 735.5, 736, 736.5, 737, 737.5, 738, 738.5,
         739, 739.5, 740, 740.5, 741, 741.5, 742, 742.5,
         743, 743.5, 744, 744.5, 745, 746, 746.5]
group = sys.argv[1] if len(sys.argv) > 1 else "first"
if group == "second":
    times = [747, 747.25, 747.5, 748, 748.5, 749, 749.5, 750, 751, 752,
             753, 754, 754.25, 754.5, 754.75, 755, 756, 757, 758, 759, 760, 760.5, 761, 762]
elif group == "fourth":
    times = [778, 779, 779.5, 780, 780.5, 781, 781.5, 782, 782.5, 783,
             784, 784.5, 785, 786, 790, 793]
elif group == "fourth-entry":
    times = [779.8, 779.9, 780.1, 780.2, 780.3, 780.4, 780.6, 780.7,
             780.8, 780.9, 781.1, 781.2, 781.3, 781.4]
elif group == "fifth":
    times = [797.5, 798, 798.5, 799, 799.5, 800, 800.5, 801, 801.5,
             801.6, 801.7, 801.8, 801.9, 802, 802.5, 803, 803.5,
             803.8, 803.9, 804, 804.1, 804.2, 804.5, 805, 805.5, 806,
             806.25, 806.5, 806.75, 807, 807.25, 807.5, 808]
elif group != "first":
    raise ValueError(group)

def spans(mask):
    edges = np.diff(np.r_[False, mask, False].astype(np.int8))
    return [[int(a), int(b)] for a, b in zip(np.where(edges == 1)[0],
                                            np.where(edges == -1)[0])]

results = []
for time in times:
    image = Image.open(root / f"guide-tenth-{time}.png").convert("RGB")
    image = image.resize((960, 540), Image.Resampling.NEAREST)
    a = np.array(image)
    red = (a[:, :, 0] > 100) & (a[:, :, 1] < 65) & (a[:, :, 2] < 85)
    black = np.max(a, axis=2) < 25
    black[:36, 414:546] = False
    objects, _ = label(black, structure=np.ones((3, 3)))
    actors = []
    for bounds in find_objects(objects):
        yy, xx = bounds
        w, h = xx.stop - xx.start, yy.stop - yy.start
        if 6 <= w <= 28 and 18 <= h <= 36:
            actors.append({"x": xx.start, "y": yy.start, "w": w, "h": h})
    # These are VIDEO coordinates. Y borders are not equal to source coordinates.
    rows = {str(y): spans(red[y]) for y in [72, 108, 112, 176, 216, 276,
                                           284, 304, 324, 354, 388, 432]}
    results.append({"time": time, "actors": actors, "redRows": rows})
report = {
    "scope": "Observed video pixels; no native source input or timing verification.",
    "coordinates": "Video half-resolution 960x540; native Y calibration still pending.",
    "measurements": results,
}
path = root.parent.parent / ("poki-tenth-guide-measurements.json" if group == "first"
                             else f"poki-tenth-guide-{group}-measurements.json")
path.write_text(json.dumps(report, indent=2))
print(path)
if group == "fifth":
    from PIL import ImageDraw
    contact = Image.new("RGB", (1440, ((len(times) + 2) // 3) * 220), "white")
    draw = ImageDraw.Draw(contact)
    for i, time in enumerate(times):
        tile = Image.open(root / f"guide-tenth-{time}.png").convert("RGB")
        tile = tile.crop((110, 70, 360, 810)).resize((68, 200))
        x, y = (i % 3) * 480, (i // 3) * 220
        draw.text((x + 4, y + 4), f"Video {time}s; chamber one", fill="black")
        contact.paste(tile, (x + 200, y + 20))
    contact.save(root / "guide-tenth-fifth-contact-detail.png")
for r in results:
    summary = [r["time"], "actors", [(p["x"], p["y"]) for p in r["actors"]]]
    if group == "first":
        summary += ["floor", r["redRows"]["284"], "ceiling", r["redRows"]["112"],
                    "wheel", r["redRows"]["324"], "block", r["redRows"]["354"]]
    print(*summary)
