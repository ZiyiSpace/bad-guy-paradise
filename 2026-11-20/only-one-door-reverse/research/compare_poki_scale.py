"""Compare frozen original shapes to actual current browser Canvas pixels."""
import json
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw

research = Path(__file__).resolve().parent
replica = research.parent.parent / "only-one-door-replica"
sheet = Image.new("RGB", (960, 1500), "white")
draw = ImageDraw.Draw(sheet)
results = []
source = json.loads((research / "poki-scale-observations.json").read_text())
for n, stage in enumerate(source["stages"]):
    original_path = research / f"poki-live/ninth-door-raw/poki9-{n+1}-entry-final.png"
    current_path = replica / f"tests/1-9-{n+1}-scale-start.png"
    original, current = [Image.open(p).convert("RGB") for p in (original_path,current_path)]
    assert original.size == current.size == (960,540)
    usable = Image.new("L", original.size, 255)
    exclude = ImageDraw.Draw(usable)
    exclude.rectangle((0,0,959,71),fill=0)
    x,y = stage["geometry"]["spawn_visible"]
    exclude.rectangle((x-15,y-15,x+40,y+45),fill=0)
    x,y,w,h = stage["geometry"]["door"]
    exclude.rectangle((x-8,y-8,x+w+8,y+h+8),fill=0)
    def mask(image):
        m = Image.new("L",image.size)
        m.putdata([255 if rgb == (162,71,40) else 0 for rgb in image.getdata()])
        return m
    difference = ImageChops.multiply(ImageChops.difference(mask(original),mask(current)),usable)
    pixels, changed = sum(usable.histogram()[1:]), sum(difference.histogram()[1:])
    difference.save(research / f"poki-scale-{n+1}-initial-difference.png")
    results.append(dict(id=stage["id"],compared_pixels=pixels,different_solid_pixels=changed,
        difference_fraction=round(changed/pixels,6),
        source=str(original_path.relative_to(research)),replica=str(current_path.relative_to(replica))))
    y=n*300
    draw.text((10,y+7),f"{stage['id']} ORIGINAL",fill="black")
    draw.text((490,y+7),f"{stage['id']} REPLICA",fill="black")
    sheet.paste(original.resize((480,270)),(0,y+25))
    sheet.paste(current.resize((480,270)),(480,y+25))
sheet.save(research / "poki-scale-initial-comparison.png")
value = dict(method="Pillow exact dominant-solid-color mask; frozen source vs current visible Canvas; HUD, player and door excluded",
    results=results,ready_for_1_to_1=False,
    limit="Initial visible geometry only; fractions do not certify collisions, animations, input boundaries or exact parity.")
(research / "poki-scale-initial-comparison.json").write_text(json.dumps(value,indent=2)+"\n")
print(json.dumps(results,indent=2))
