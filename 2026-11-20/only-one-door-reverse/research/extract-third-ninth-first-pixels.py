"""Freeze only the visible painted tooth pixels from the native entry image."""
from pathlib import Path
import json
from PIL import Image

root = Path(__file__).resolve().parent
source = root / "poki-live/third-ninth/poki3-ninth1-gravity-cycle-route-r2-0-entry.png"
image = Image.open(source).convert("RGB")
solid = (145, 23, 35)
result = {}
for name, left, top, width, height in [
    ("upper", 390, 204, 180, 12),
    ("lower", 390, 384, 180, 12),
]:
    bands = []
    previous = {}
    for y in range(height):
        runs = []
        start = None
        for x in range(width + 1):
            painted = x < width and image.getpixel((left + x, top + y)) == solid
            if painted and start is None:
                start = x
            if not painted and start is not None:
                runs.append((start, x - start))
                start = None
        current = {}
        for run in runs:
            if run in previous:
                index = previous[run]
                bands[index][3] += 1
            else:
                index = len(bands)
                bands.append([run[0], y, run[1], 1])
            current[run] = index
        previous = current
    result[name] = bands
output = root.parent.parent / "only-one-door-replica/outputs/js/part-three-ninth-first-pixels.js"
output.write_text(
    "/* Native visible canvas pixels; no source game data. */\n"
    "(function(root){var pixels=" + json.dumps(result, separators=(",", ":")) +
    ";if(typeof module==='object'&&module.exports)module.exports=pixels;"
    "else root.partThreeNinthFirstPixels=pixels;})(typeof globalThis!=='undefined'?globalThis:this);\n"
)
print(output)
