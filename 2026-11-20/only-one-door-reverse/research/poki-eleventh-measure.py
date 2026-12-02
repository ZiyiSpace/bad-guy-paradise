from pathlib import Path
from PIL import Image
import numpy as np
from scipy.ndimage import label, find_objects
import sys, json

root = Path(__file__).resolve().parent / "poki-live/third-eleventh"
times = [float(t) for t in sys.argv[1:]] or list(range(814, 854))
out = []
for time in times:
    tag = str(int(time)) if time.is_integer() else str(time)
    path = root / ("guide-eleventh-" + tag + ".png")
    if not path.exists():
        continue
    image = np.asarray(Image.open(path).convert("RGB").resize((960, 540))).astype(int)
    red = (image[:, :, 0] > 90) & (image[:, :, 0] < 145) & (image[:, :, 1] < 65)
    black = np.max(image, axis=2) < 35
    black[:90] = False
    regions, count = label(black)
    players = []
    for area in find_objects(regions):
        if area is None:
            continue
        y, x = area
        if x.stop-x.start >= 5 and y.stop-y.start >= 10:
            players.append([x.start, y.start, x.stop-x.start, y.stop-y.start])
    runs = {}
    for y in [180, 216, 240, 246, 251, 252, 264, 288, 310, 312, 323, 324]:
        row = red[y]
        edge = np.diff(np.r_[False, row, False].astype(int))
        runs[str(y)] = [[int(x), int(z-x)] for x,z in zip(np.where(edge==1)[0],np.where(edge==-1)[0])]
    out.append({"time": time, "players": players, "redRuns": runs})
    print(time, players, {y:runs[str(y)] for y in [180,216,240,246,251,288,310,323]})
output = root / ("eleventh-measured-" + str(sys.argv[1] if len(sys.argv)>1 else "early") + ".json")
output.write_text(json.dumps(out, indent=2))
