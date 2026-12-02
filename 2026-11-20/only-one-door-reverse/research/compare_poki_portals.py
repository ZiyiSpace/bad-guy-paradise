"""Compare actual source and browser canvas frames; does not certify physics parity."""
import json
import subprocess
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw

research = Path(__file__).resolve().parent
replica = research.parent.parent / "only-one-door-replica"
raw = research / "poki-live/eighth-door-raw"
names = ["poki8-1-spawn.png", "poki8-2-settled-spawn.png",
         "poki8-3-settled-spawn.png", "poki8-4-settled.png", "poki8-5-spawn.png"]
levels = json.loads(subprocess.run(
    ["node", "-e", "console.log(JSON.stringify(require('./outputs/js/levels').filter(l=>l.doorNo===8&&l.chapter===1)))"],
    cwd=replica, capture_output=True, text=True, check=True).stdout)
solid = (180, 77, 42)
sheet = Image.new("RGB", (960, 5 * 300), "white")
draw = ImageDraw.Draw(sheet)
results = []
for n, (name, level) in enumerate(zip(names, levels)):
    original = Image.open(raw / name).convert("RGB")
    current = Image.open(replica / f"tests/1-8-{n+1}-portal-start.png").convert("RGB")
    assert original.size == current.size == (960, 540)
    usable = Image.new("L", original.size, 255)
    exclude = ImageDraw.Draw(usable)
    exclude.rectangle((0, 0, 959, 71), fill=0)
    for p in level["portals"]:
        exclude.rectangle((p["x"]-24,p["y"]-24,p["x"]+24,p["y"]+24),fill=0)
    p, d = level["spawn"], level["door"]
    exclude.rectangle((p["x"]-12,p["y"]-12,p["x"]+30,p["y"]+42),fill=0)
    exclude.rectangle((d["x"]-8,d["y"]-8,d["x"]+d["w"]+8,d["y"]+d["h"]+8),fill=0)
    def solid_mask(im):
        out = Image.new("L",im.size)
        out.putdata([255 if tuple(rgb)==solid else 0 for rgb in im.getdata()])
        return out
    mismatch = ImageChops.multiply(ImageChops.difference(solid_mask(original),solid_mask(current)),usable)
    pixels = sum(usable.histogram()[1:])
    different = sum(mismatch.histogram()[1:])
    results.append({"id":level["id"],"source":name,
                    "replica":f"tests/{level['id']}-portal-start.png",
                    "compared_pixels":pixels,"solid_mask_different_pixels":different,
                    "solid_mask_difference_fraction":round(different/pixels,6)})
    y=n*300
    draw.text((10,y+7),f"{level['id']} ORIGINAL",fill="black")
    draw.text((490,y+7),f"{level['id']} REPLICA",fill="black")
    sheet.paste(original.resize((480,270)),(0,y+25))
    sheet.paste(current.resize((480,270)),(480,y+25))
sheet.save(research / "poki-portal-initial-comparison.png")
(research / "poki-portal-initial-comparison.json").write_text(json.dumps({
    "method":"Pillow comparison of frozen original and current visible Canvas; dominant solid color masks, excluding HUD and moving entities",
    "results":results,
    "limit":"Initial visible geometry only. Pixel fractions are not 1:1 scores or collision/physics acceptance."
},indent=2)+"\n")
print(json.dumps(results,indent=2))
