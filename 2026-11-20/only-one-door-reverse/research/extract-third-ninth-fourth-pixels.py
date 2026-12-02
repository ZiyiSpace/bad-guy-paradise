"""Freeze native fourth-room teeth and door; no source engine or assets."""
from pathlib import Path
import json
from PIL import Image

root = Path(__file__).resolve().parent
captures = root / "poki-live/third-ninth"
source = json.loads((captures / "poki3-ninth4-left-lower-shelter-r2.json").read_text())
last = source["images"][-1]["file"]
connected = json.loads((captures / "poki3-ninth4-lower-return-r2.json").read_text())
middle = next(i["file"] for i in connected["images"] if i["label"] == "target-8")
initial = next(i["file"] for i in connected["images"] if i["label"] == "target-0")
returned = next(i["file"] for i in connected["images"] if i["label"] == "target-17")
solid = (145, 23, 35)

def bands(file, box, colored=False):
    image = Image.open(captures / file).convert("RGB")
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
    "door": {
        "shiftAtX": 300,
        "initial": bands(initial, (678, 144, 36, 36), True),
        "shifted": bands(returned, (246, 144, 36, 36), True)
    },
    "shelf": bands(initial, (246, 180, 468, 72), True),
    "left": bands(middle, (246, 252, 36, 12)),
    "center": bands(last, (282, 252, 288, 12)),
    "gap": bands(last, (570, 252, 36, 12)),
    "right": bands(last, (606, 252, 108, 12))
}
output = root.parent.parent / "only-one-door-replica/outputs/js/part-three-ninth-fourth-pixels.js"
output.write_text(
    "/* Frozen native visible pixels; collision geometry stays separate. */\n"
    "(function(root){var pixels=" + json.dumps(pixels, separators=(",", ":")) +
    ";if(typeof module==='object'&&module.exports)module.exports=pixels;"
    "else root.partThreeNinthFourthPixels=pixels;})(typeof globalThis!=='undefined'?globalThis:this);\n"
)
print(output)
