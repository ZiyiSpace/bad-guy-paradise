"""Compare source pixel checkpoints to native browser contact results."""
import json
from pathlib import Path
from PIL import Image, ImageDraw

RESEARCH = Path(__file__).resolve().parent
TESTS = RESEARCH.parent.parent / "only-one-door-replica/tests"
RAW = RESEARCH / "poki-live/part-two-fifth-door-raw"
read = lambda path: json.loads(path.read_text())
browser = read(TESTS / "poki-part-two-grid-fifth-browser.json")
main = next(q for q in browser["results"] if q["mode"] == "main")
source = read(RAW / "poki2-fifth5-top-pusher.json")
drop = read(RAW / "poki2-fifth5-drop-continuation.json")
checks = []
for phase, player, block in [
    (1, (438, 78), (426, 108)),
    (3, (618, 78), (606, 108)),
]:
    frames = [f for f in main["frames"] if f["phase"] == phase]
    f = frames[-1]
    b = next(q for q in f["platforms"] if q["id"] == "lift-block")
    c = next(q for q in f["platforms"] if q["id"] == "upper-pusher")
    assert (f["player"]["x"], f["player"]["y"]) == player
    assert (b["x"], b["y"]) == block
    assert (c["x"], c["y"], c["w"], c["h"]) == (b["x"] - 36, b["y"] - 36, 36, 36)
    assert any(q["player"] and (q["player"]["x"], q["player"]["y"]) == player for q in source["records"])
    checks.append({"phase": phase, "source_and_browser_actor": player,
                   "browser_block": block, "companion": c})
fall = main["frames"][-1]
assert fall["player"]["x"] == 618 and fall["player"]["y"] >= 336 and main["end"] == "won"
assert any(q["player"] and q["player"]["x"] == 612 and q["player"]["y"] >= 336 for q in drop["records"])
for mode in ["initial-right", "low-right"]:
    case = next(q for q in browser["results"] if q["mode"] == mode)
    assert all(q["player"]["x"] == 438 for q in case["frames"])
    assert case["end"] == "dead" and case["cause"] == "fall"

pairs = [
    ("upper-companion-grown", "poki2-fifth5-top-pusher-15-before-right.png",
     "2-5-5-grid-browser-main-phase-1.png", (426, 72, 36, 36)),
    ("stopped-door-column", "poki2-fifth5-top-pusher-33-door-result.png",
     "2-5-5-grid-browser-main-phase-3.png", (606, 72, 36, 36)),
]
sheet = Image.new("RGB", (1440, 580), "#202020")
draw = ImageDraw.Draw(sheet)
masks = []
for i, (name, original_name, replica_name, actor_zone) in enumerate(pairs):
    original = Image.open(RAW / original_name).convert("RGB")
    replica = Image.open(TESTS / replica_name).convert("RGB")
    delta = Image.new("RGB", (960, 540), "#202020")
    errors = count = 0
    for y in range(72, 324):
        for x in range(282, 678):
            a, b, w, h = actor_zone
            if a <= x < a + w and b <= y < b + h:
                continue
            s = original.getpixel((x, y)) == (48, 129, 118)
            r = replica.getpixel((x, y)) == (48, 129, 118)
            count += 1
            if s != r:
                errors += 1
                delta.putpixel((x, y), (255, 80, 100) if s else (80, 190, 255))
    masks.append({"name": name, "solid_mask_differences": errors,
                  "pixels_compared": count, "actor_exclusion": actor_zone,
                  "source": original_name, "browser": replica_name})
    for col, img in enumerate((original, replica, delta)):
        sheet.paste(img.resize((480, 270)), (col * 480, i * 290 + 20))
    draw.text((0, i * 290), name + ": source | browser | mask difference", fill="white")
sheet.save(TESTS / "poki-part-two-grid-fifth-motion-comparison.png")
result = {
    "method": "Source visible PNG masks and measured actor positions versus current native browser frames.",
    "checks": checks, "moving_block_masks": masks,
    "remaining": "Moving/running/falling silhouettes and rates differ or remain uncalibrated; stop positions and block masks do not certify exact 1:1.",
    "ready_for_1_to_1": False,
}
(TESTS / "poki-part-two-grid-fifth-motion-comparison.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
assert all(q["solid_mask_differences"] == 0 for q in masks)
