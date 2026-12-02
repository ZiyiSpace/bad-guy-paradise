"""Check frozen hashes and selected measured masks against source PNGs."""
import hashlib
import json
from pathlib import Path
from PIL import Image

research = Path(__file__).resolve().parent
raw = research / "poki-live/part-two-sixth-door-raw"
read = lambda p: json.loads(p.read_text())
manifest = read(research / "poki-part-two-sixth-source-manifest.json")
source = read(research / "poki-part-two-sixth-4-source.json")
assert all(hashlib.sha256((raw / n).read_bytes()).hexdigest() == h
           for n, h in manifest["files"].items())
run = read(raw / "poki2-sixth4-fourth-column-clear.json")
images = {q["state"]: q["file"] for q in run["images"]}
rgb = (36,113,126)
checks = [
    ("initial", (66,300,840,540), [source["geometry"]["floor"]] + source["geometry"]["first_button_bands"]),
    ("third-cleared-before-button", (630,375,690,396), source["geometry"]["second_button_bands"]),
    ("frame-475", (102,360,138,396), [source["geometry"]["exit_wall"]])]
results = []
for name, box, rectangles in checks:
    image = Image.open(raw / images[name]).convert("RGB")
    difference = sum((image.getpixel((x,y)) == rgb) !=
                     any(a <= x < a+w and b <= y < b+h for a,b,w,h in rectangles)
                     for y in range(box[1], box[3]) for x in range(box[0], box[2]))
    results.append({"source": images[name], "region": box, "solid_mask_differences": difference})
    assert difference == 0, (name, difference)

image = Image.open(raw / images["first-low"]).convert("RGB")
points = [(x,y) for y in range(280,345) for x in range(172,213)
          if image.getpixel((x,y)) == rgb]
left, top = min(x for x,y in points), min(y for x,y in points)
right, bottom = max(x for x,y in points)+1, max(y for x,y in points)+1
bands = []
for y in range(top, bottom):
    xs = [x for x in range(left,right) if image.getpixel((x,y)) == rgb]
    if not xs:
        continue
    row = [min(xs)-left, y-top, max(xs)-min(xs)+1, 1]
    if bands and bands[-1][0] == row[0] and bands[-1][2] == row[2] and bands[-1][1]+bands[-1][3] == row[1]:
        bands[-1][3] += 1
    else:
        bands.append(row)
value = {"verified_frozen_files": len(manifest["files"]), "results": results,
         "pot_source": images["first-low"], "pot_teal_bounds": [left,top,right-left,bottom-top],
         "pot_bands_relative_teal": bands,
         "limit": "Measured static/translated outlines only; no native motion or exact collision claim."}
(research / "poki-part-two-sixth-fourth-source-mask-check.json").write_text(
    json.dumps(value, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(value, ensure_ascii=False))
