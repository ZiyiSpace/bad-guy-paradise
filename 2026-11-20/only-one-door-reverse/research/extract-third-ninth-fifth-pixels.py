"""Freeze native fifth room pixels independently of its collision geometry."""
from pathlib import Path
import json
from PIL import Image

root = Path(__file__).resolve().parent
captures = root / "poki-live/third-ninth"
source = json.loads((captures / "poki3-ninth5-complete-route-r2.json").read_text())
initial = next(i["file"] for i in source["images"] if i["label"] == "target-0")
shifted = next(i["file"] for i in source["images"] if i["label"] == "target-7")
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

parts = {
    "left-wall": (174, 0, 36, 288),
    "right-wall": (678, 0, 36, 288),
    "right-roof": (894, 108, 66, 36),
    "right-floor": (894, 216, 66, 36),
    "middle-block": (426, 252, 36, 36),
    "left-landing": (30, 252, 72, 5),
    "right-bottom": (894, 396, 66, 5),
}
for side, xs in [("left", [320, 282, 246, 210, 174]),
                 ("right", [498, 534, 570, 606, 642])]:
    for i, x in enumerate(xs):
        parts[f"{side}-step-{i}"] = (x, 216 + i * 36, 72, 5)
pixels = {
    "platforms": {name: bands(initial, box, True) for name, box in parts.items()},
    "goal": {
        "shiftAtX": 50,
        "initial": bands(initial, (30, 108, 36, 36), True),
        "shifted": bands(shifted, (66, 108, 36, 36), True)
    },
    "door": {
        "shiftAtX": 50,
        "shiftDirection": "right",
        "initial": bands(initial, (30, 72, 36, 36), True),
        "shifted": bands(shifted, (66, 72, 36, 36), True)
    }
}
pixels["platforms"]["goal"] = pixels["goal"]
output = root.parent.parent / "only-one-door-replica/outputs/js/part-three-ninth-fifth-pixels.js"
output.write_text(
    "/* Frozen native pixels; collision and gravity stay independent. */\n"
    "(function(root){var pixels=" + json.dumps(pixels, separators=(",", ":")) +
    ";if(typeof module==='object'&&module.exports)module.exports=pixels;"
    "else root.partThreeNinthFifthPixels=pixels;})(typeof globalThis!=='undefined'?globalThis:this);\n"
)
print(output)
