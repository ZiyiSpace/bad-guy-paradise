"""Measure rendered spring/base separation using a second pixel scan method."""
import json
from pathlib import Path
from PIL import Image

research = Path(__file__).resolve().parent
archive = research / "poki-live/seventh-door-raw"
record = json.loads((archive / "poki7-3-controller-1795516826578.json").read_text())

def spans(image, y):
    result, start = [], None
    for x in range(211, 750):
        r, g, b, *_ = image.getpixel((x, y))
        solid = 150 < r < 235 and 50 < g < 120 and b < 65
        if solid and start is None:
            start = x
        if not solid and start is not None:
            result.append([start, x])
            start = None
    if start is not None:
        result.append([start, 750])
    return result

measurements = []
for sample in record["records"]:
    if sample["player"] is None:
        continue
    path = archive / Path(sample["file"]).name
    image = Image.open(path)
    measurements.append({
        "tag": sample["tag"], "time_ms": sample["at"], "file": path.name,
        "player": sample["player"], "bar_row_390": spans(image, 390),
        "stem_row_394": spans(image, 394), "base_row_398": spans(image, 398),
    })
before = next(m for m in measurements if m["tag"] == "follow-72")
after = next(m for m in measurements if m["tag"] == "follow-120")
assert abs(before["bar_row_390"][0][0] + 9 - before["base_row_398"][0][0]) <= 1
assert after["bar_row_390"][0][0] > 590 and after["base_row_398"][0][0] < 300
(research / "poki-spring-separation-measurements.json").write_text(json.dumps({
    "method": "Independent Pillow RGB runs in frozen 960x540 visible frames",
    "conclusion": "Bar/stem continues right while base retreats left. Base itself supports a player in failed trace; it no longer bounces.",
    "not_calibrated": "Exact separation trigger and motion law; reconstructed runtime thresholds remain provisional.",
    "measurements": measurements,
}, ensure_ascii=False, indent=2) + "\n")
print("Verified source spring bar/base separation from independent row scans.")
