"""Sample the frozen visible 36px cells; keep moving obstacles out of wall data."""
import json
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "poki-live/part-two-fifth-door-raw"
OUT = ROOT.parent.parent / "only-one-door-replica/outputs/js"
FRAMES = {
    "one": "poki2-fifth1-door-height-route-1-initial.png",
    "two0": "poki2-fifth2-drop-dodge-route-1-initial.png",
    "two1": "poki2-fifth2-drop-dodge-route-3-right-end.png",
    "two2": "poki2-fifth2-drop-dodge-route-4-first-horizontal.png",
    "two3": "poki2-fifth2-drop-dodge-route-9-gap-return-aligned.png",
    "two4": "poki2-fifth2-drop-dodge-route-15-upper-horizontal.png",
    "two5": "poki2-fifth2-drop-dodge-route-19-above-dropped-block.png",
    "two6": "poki2-fifth2-drop-dodge-route-23-door-horizontal.png",
    "three0": "poki2-fifth3-left-door-route-1-initial.png",
    "three1": "poki2-fifth3-left-door-route-4-side-entry-column.png",
    "three2": "poki2-fifth3-left-door-route-8-upper-layout-change.png",
    "three3": "poki2-fifth3-left-door-route-17-door-left-column.png",
    "four": "poki2-fifth4-continuous-door-route-1-initial.png",
    "five": "poki2-fifth5-reset-initial-4-stable-initial.png",
}
EXCLUDE = {
    "one": [(500, 396, 200, 108)],
    "four": [(210, 180, 36, 36), (642, 108, 36, 36), (102, 288, 36, 36),
             (390, 252, 36, 36), (714, 252, 36, 36), (426, 324, 36, 36),
             (786, 252, 36, 36)],
    "five": [(426, 324, 36, 36), (606, 360, 36, 72)],
}


def sample(image, omit):
    pixels = image.load()
    rows = []
    for y in range(18, 540, 36):
        row = ""
        for x in range(48, 930, 36):
            excluded = any(a <= x < a + w and b <= y < b + h for a, b, w, h in omit)
            # UI overlays occupy the first row; geometry below it remains source pixels.
            solid = y < 36 or (pixels[x, y][:3] == (48, 129, 118) and not excluded)
            row += "#" if solid else "."
        rows.append(row)
    return rows


def pixel_rects(image, zones):
    out = []
    for a, b, w, h in zones:
        for y in range(b, b + h, 3):
            x = a
            while x < a + w:
                if image.getpixel((x, y)) != (48, 129, 118):
                    x += 3
                    continue
                start = x
                while x < a + w and image.getpixel((x, y)) == (48, 129, 118):
                    x += 3
                out.append({"x": start, "y": y, "w": x - start, "h": 3})
    return out


def main():
    maps = {}
    contact = Image.new("RGB", (1440, ((len(FRAMES) + 2) // 3) * 290), "#111111")
    draw = ImageDraw.Draw(contact)
    for i, (name, filename) in enumerate(FRAMES.items()):
        image = Image.open(RAW / filename).convert("RGB")
        if image.size != (960, 540):
            raise ValueError((filename, image.size))
        maps[name] = sample(image, EXCLUDE.get(name, []))
        # The source controls/ad cover cell centres in row 1.
        maps[name][1] = ("#" * 5 + "." * 15 + "#" * 5 if name == "one" else
                         "#" * 10 + "." * 5 + "#" * 10 if name.startswith("three") else "#" * 25)
        if name == "one":
            maps[name][0] = "#" * 5 + "." * 15 + "#" * 5
        if name.startswith("three"):
            maps[name][0] = "#" * 11 + "." * 3 + "#" * 11
        if name.startswith("two") and name not in ("two0", "two1", "two2"):
            maps[name][10] = "." * 17 + "#" * 8  # two round movers obscure this open row
        if name == "three1":
            maps[name][14] = maps["three0"][14]
        if name in ("three2", "three3"):
            # Gears hide the lower maze; retain the last unobscured wall rows.
            maps[name][7:] = maps["three0"][7:]
        if name == "three2":
            maps[name][6] = maps["three0"][6]
        if name == "three3":
            maps[name][6] = maps["three2"][6]
        if name == "two5" or name == "two6":
            # The falling solid is represented separately at y216.
            for row in (6, 7):
                maps[name][row] = maps[name][row][:11] + "." * 3 + maps[name][row][14:]
        contact.paste(image.resize((480, 270)), ((i % 3) * 480, (i // 3) * 290 + 20))
        draw.text(((i % 3) * 480, (i // 3) * 290), name + " " + filename, fill="white")
        print(name + "\n" + "\n".join(maps[name]))
    # First long passage has the old left connector; the next image shows it moved right.
    maps["two2"] = list(maps["two3"])
    maps["two2"][9] = "#" * 7 + "." + "#" * 8 + "." + "#" * 8
    maps["oneDetails"] = pixel_rects(Image.open(RAW / FRAMES["one"]).convert("RGB"),
                                    [(606, 108, 36, 36), (570, 216, 36, 36), (606, 324, 36, 36)])
    maps["fourDetails"] = pixel_rects(Image.open(RAW / FRAMES["four"]).convert("RGB"),
                                     [(786, 180, 108, 36)])
    maps["fiveDetails"] = pixel_rects(Image.open(RAW / FRAMES["five"]).convert("RGB"),
                                     [(432, 72, 24, 18), (282, 294, 18, 24)])
    maps["fiveTopRetracted"] = pixel_rects(
        Image.open(RAW / "poki2-fifth5-top-pusher-15-before-right.png").convert("RGB"),
        [(432, 72, 24, 18)])
    (ROOT / "poki-part-two-grid-geometry.json").write_text(
        json.dumps({"method": "Frozen PNG cell-centre sampling, moving objects excluded; UI row unmeasured.",
                    "frames": FRAMES, "maps": maps}, indent=2) + "\n")
    (OUT / "part-two-grid-geometry.js").write_text(
        "/* Generated from frozen visible PNGs by research/extract_grid_geometry.py. */\n"
        "(function(root){var maps=" + json.dumps(maps, separators=(",", ":")) +
        ";if(typeof module==='object'&&module.exports)module.exports=maps;"
        "else root.partTwoGridGeometry=maps;})(typeof globalThis!=='undefined'?globalThis:this);\n")
    contact.save("/tmp/grid-stage-layouts.png")


if __name__ == "__main__":
    main()
