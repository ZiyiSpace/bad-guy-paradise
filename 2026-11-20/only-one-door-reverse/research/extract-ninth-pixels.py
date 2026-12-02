"""Decode frozen visible terrain; this does not extract original collision data."""
import json
from pathlib import Path
from PIL import Image

RESEARCH = Path(__file__).resolve().parent
RAW = RESEARCH / "poki-live/part-two-ninth-door-raw"
DEST = RESEARCH.parents[1] / "only-one-door-replica/outputs/js"
RGB = (34, 50, 159)
NAMES = ["first", "second", "third", "fourth", "fifth"]
INITIAL = [
    "poki2-ninth1-low-return-progress-guard-1-spawn.png",
    "poki2-ninth2-independent-entry-native.png",
    "poki2-ninth3-right-aligned-top-2-stable-spawn.png",
    "poki2-ninth4-return-hurdle-route-1-stable-spawn.png",
    "poki2-ninth5-edge-saw-jump-2-stable-spawn.png",
]

def runs(image, bounds):
    x, y, w, h = bounds
    pixels = []
    for row in range(h):
        col = 0
        while col < w:
            if image.getpixel((x + col, y + row)) != RGB:
                col += 1
                continue
            start = col
            while col < w and image.getpixel((x + col, y + row)) == RGB:
                col += 1
            pixels.append([start, row, col - start, 1])
    return pixels

out = {}
for stage, name in enumerate(NAMES, 1):
    source = json.loads((RESEARCH / f"poki-part-two-ninth-{name}-source-pass.json").read_text())
    g = source["geometry_candidates"]
    image = Image.open(RAW / INITIAL[stage-1]).convert("RGB")
    if image.size != (960, 540):
        image = image.resize((960, 540), Image.Resampling.NEAREST)
    rows = g.get("left_stairs", []) + g.get("right_stairs", [])
    rows += g.get("platform_rows", []) + g.get("dashed_rows", [])
    for shaft in g.get("dashed_shafts", []):
        rows += [[shaft["x"], y, shaft["w"], shaft["visible_h"]] for y in shaft["rows"]]
    out[stage] = {"source": INITIAL[stage-1], "rows": [
        {"bounds": a, "pixels": runs(image, a)} for a in rows
    ]}
    if stage == 1:
        img = Image.open(RAW / "poki2-ninth1-low-return-progress-guard-29-descend-land-4.png").convert("RGB")
        out[stage]["left-teeth"] = runs(img, [138,72,12,216])
    if stage == 2:
        img = Image.open(RAW / "poki2-ninth2-middle-gap-route-21-column-2-bottom.png").convert("RGB")
        out[stage]["top-teeth"] = runs(img, [210,96,72,12])
        out[stage]["right-teeth"] = runs(img, [642,96,72,12])
        out[stage]["floor-tooth"] = runs(img, [402,420,12,12])
    if stage == 4:
        img = Image.open(RAW / "poki2-ninth4-return-hurdle-route-39-raised-return-block-cleared.png").convert("RGB")
        # Decode below HUD; upper body continues the same visible rectangle.
        out[stage]["left-wall"] = [[0,0,429,72]] + [
            [a,b+72,w,h] for a,b,w,h in runs(img, [0,72,438,360])
        ]
    if stage == 3:
        # Basin and side boundaries are visible, but not safe landing surfaces.
        out[stage]["basin"] = {"bounds": [0, 288, 960, 252],
                             "pixels": runs(image, [0, 288, 960, 252])}
        shifted = next(RAW.glob("*ninth3*move*d-top-land.png"), None)
        if shifted:
            img = Image.open(shifted).convert("RGB")
            out[stage]["shifted"] = {"source": shifted.name, "bounds": [462,108,72,6],
                                    "pixels": runs(img, [462,108,72,6])}

DEST.joinpath("part-two-stair-pixels.js").write_text(
    "/* Frozen visible blue masks; collision and timing are reconstructed. */\n"
    "(function(root){var pixels=" + json.dumps(out, separators=(",", ":")) + ";"
    "if(typeof module==='object'&&module.exports)module.exports=pixels;"
    "else root.partTwoStairPixels=pixels;})(typeof globalThis!=='undefined'?globalThis:this);\n")
print(DEST / "part-two-stair-pixels.js")
