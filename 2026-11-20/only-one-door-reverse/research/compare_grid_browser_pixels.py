"""Independent pixel comparison of frozen source versus the browser-rendered rooms."""
import json
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
TESTS = ROOT.parent.parent / "only-one-door-replica/tests"
EXCLUDES = {
    1: [(500, 396, 200, 108), (246, 72, 36, 36), (318, 396, 36, 36),
        (600, 105, 42, 30), (522, 210, 48, 48), (600, 321, 42, 39)],
    2: [(498, 72, 36, 36), (498, 432, 36, 36)],
    3: [(462, 36, 36, 36), (462, 432, 36, 36)],
    4: [(498, 180, 36, 36), (426, 180, 36, 36), (786, 174, 108, 24),
        (210, 180, 36, 36), (642, 108, 36, 36), (102, 288, 36, 36),
        (390, 252, 36, 36), (714, 252, 36, 36), (426, 324, 36, 36), (786, 252, 36, 36)],
    5: [(438, 294, 12, 30), (426, 324, 36, 36), (606, 360, 36, 72)],
}
results = []
contact = Image.new("RGB", (1440, 5 * 290), "#101010")
draw = ImageDraw.Draw(contact)
for stage in range(1, 6):
    source = json.loads((ROOT / f"poki-part-two-grid-{stage}-source.json").read_text())
    initial = source.get("initial_image", source.get("stable_image"))
    original = Image.open(ROOT / initial).convert("RGB")
    replica = Image.open(TESTS / f"2-5-{stage}-grid-browser-main-start.png").convert("RGB")
    if original.size != replica.size:
        raise ValueError((original.size, replica.size))
    mismatch = Image.new("RGB", original.size, "#202020")
    pix = mismatch.load()
    considered = errors = 0
    for y in range(72, 540):
        for x in range(960):
            if any(a <= x < a + w and b <= y < b + h for a, b, w, h in EXCLUDES[stage]):
                continue
            a = original.getpixel((x, y)) == (48, 129, 118)
            b = replica.getpixel((x, y)) == (48, 129, 118)
            considered += 1
            if a != b:
                errors += 1
                pix[x, y] = (255, 80, 100) if a else (80, 190, 255)
    results.append({"id": f"2-5-{stage}", "pixels_compared": considered,
                    "solid_mask_differences": errors, "excluded": EXCLUDES[stage],
                    "source": initial,
                    "browser": f"2-5-{stage}-grid-browser-main-start.png"})
    for column, image in enumerate((original, replica, mismatch)):
        contact.paste(image.resize((480, 270)), (column * 480, (stage - 1) * 290 + 20))
    draw.text((0, (stage - 1) * 290), f"2-5-{stage} source | browser | wall-mask difference", fill="white")
contact.save(TESTS / "poki-part-two-grid-five-source-browser-comparison.png")
(TESTS / "poki-part-two-grid-five-pixel-comparison.json").write_text(json.dumps({
    "method": "Full visible solid-mask comparison below UI, with explicit player/door/moving-object exclusions.",
    "scope": "Initial static rooms only; does not certify timing, collision, HUD, phone or exact 1:1.",
    "results": results}, indent=2) + "\n")
print(json.dumps(results, indent=2))
