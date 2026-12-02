"""Freeze the source room's visible door and shelf boundary, from pixels only."""
from pathlib import Path
import json
from PIL import Image

root = Path(__file__).resolve().parent
source = root / "poki-live/third-ninth/poki3-ninth2-lower-shelter-route-r2-0-entry.png"
image = Image.open(source).convert("RGB")

def bands(left, top, width, height):
    result, previous = [], {}
    for y in range(height):
        runs, start, color = [], 0, image.getpixel((left, top + y))
        for x in range(1, width + 1):
            next_color = image.getpixel((left + x, top + y)) if x < width else None
            if next_color != color:
                runs.append((start, x - start, "#" + "".join(f"{v:02x}" for v in color)))
                start, color = x, next_color
        current = {}
        for run in runs:
            if run in previous:
                index = previous[run]
                result[index][3] += 1
            else:
                index = len(result)
                result.append([run[0], y, run[1], 1, run[2]])
            current[run] = index
        previous = current
    return result

pixels = {"door": bands(678, 396, 36, 36), "remnant": bands(858, 324, 36, 36)}
output = root.parent.parent / "only-one-door-replica/outputs/js/part-three-ninth-second-pixels.js"
output.write_text(
    "/* Frozen native visible pixels; collision geometry stays separate. */\n"
    "(function(root){var pixels=" + json.dumps(pixels, separators=(",", ":")) +
    ";if(typeof module==='object'&&module.exports)module.exports=pixels;"
    "else root.partThreeNinthSecondPixels=pixels;})(typeof globalThis!=='undefined'?globalThis:this);\n"
)
print(output)
