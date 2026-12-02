"""Freeze third room button and door pixels from recorded native play."""
from pathlib import Path
import json
from PIL import Image

root = Path(__file__).resolve().parent
captures = root / "poki-live/third-ninth"
prefix = "poki3-ninth3-four-buttons-route-r5-"
solid = (145, 23, 35)

def bands(name, box, colored=False):
    image = Image.open(captures / (prefix + name + ".png")).convert("RGB")
    left, top, width, height = box
    result, previous = [], {}
    for y in range(height):
        runs, x = [], 0
        while x < width:
            color = image.getpixel((left + x, top + y))
            start = x
            while x < width and image.getpixel((left + x, top + y)) == color:
                x += 1
            if colored or color == solid:
                runs.append((start, x - start, color))
        current = {}
        for run in runs:
            if run in previous:
                index = previous[run]
                result[index][3] += 1
            else:
                index = len(result)
                value = [run[0], y, run[1], 1]
                if colored:
                    value.append("#" + "".join(f"{v:02x}" for v in run[2]))
                result.append(value)
            current[run] = index
        previous = current
    return result

pixels = {
    "door": bands("50-phase-end-6", (462, 432, 36, 36), True),
    "right-wall-button": {
        "raised": bands("8-target-1", (772, 222, 14, 24)),
        "pressed": bands("29-phase-end-3", (772, 222, 14, 24))
    },
    "left-wall-button": {
        "raised": bands("29-phase-end-3", (174, 222, 14, 24)),
        "pressed": bands("50-phase-end-6", (174, 222, 14, 24))
    },
    "right-floor-button": {
        "raised": bands("33-phase-5-253", (684, 382, 24, 14)),
        "pressed": bands("50-phase-end-6", (684, 382, 24, 14))
    },
    "left-floor-button": {
        "raised": bands("50-phase-end-6", (252, 382, 24, 14)),
        "pressed": bands("50-phase-end-6", (684, 382, 24, 14))
    }
}
output = root.parent.parent / "only-one-door-replica/outputs/js/part-three-ninth-third-pixels.js"
output.write_text(
    "/* Native visible pixels; collision geometry stays separate. */\n"
    "(function(root){var pixels=" + json.dumps(pixels, separators=(",", ":")) +
    ";if(typeof module==='object'&&module.exports)module.exports=pixels;"
    "else root.partThreeNinthThirdPixels=pixels;})(typeof globalThis!=='undefined'?globalThis:this);\n"
)
print(output)
