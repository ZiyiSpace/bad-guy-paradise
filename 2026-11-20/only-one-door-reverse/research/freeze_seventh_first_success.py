"""Freeze a continuous visible route plus a separate successor observation."""
import hashlib
import json
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
TEMP = Path("/tmp/poki-seventh-raw")
DEST = ROOT / "poki-live/part-two-seventh-door-raw"
TAGS = ["poki2-seventh1-full-route2", "poki2-seventh2-independent-entry"]
route, successor = [json.loads((TEMP / (tag + ".json")).read_text()) for tag in TAGS]
assert not route["actionError"] and not successor["actionError"]
assert route["records"][0]["player"]["x"] == 42
assert any(r.get("player") and r["player"]["x"] >= 885 and r["player"]["y"] == 330
           for r in route["records"])
assert successor["records"][0]["progress"] == [True, True, False, False, False]
assert successor["records"][-1]["player"] == {"x": 762, "y": 186, "w": 12, "h": 30}


def picture(data, state):
    return Image.open(TEMP / next(q["file"] for q in data["images"]
                                  if q["state"] == state)).convert("RGB")


solid = (17, 87, 144)
initial = picture(route, "initial")
wall = picture(route, "exit-wall")
crossed = picture(route, "lower-shot-crossed")
entry = picture(successor, "independent-entry")
assert initial.getpixel((801, 342)) == solid
assert wall.getpixel((801, 342)) == solid
assert crossed.getpixel((801, 342)) != solid
assert all(entry.getpixel((x, 15)) == (0, 0, 0) for x in [435, 456])
assert entry.getpixel((477, 15)) != (0, 0, 0)
manifest = []
DEST.mkdir(parents=True, exist_ok=True)
for tag, data in zip(TAGS, [route, successor]):
    files = [TEMP / (tag + ".json"), TEMP / (tag + "-action.js")]
    files += [TEMP / q["file"] for q in data["images"]]
    for source in files:
        target = DEST / source.name
        shutil.copy2(source, target)
        manifest.append({"file": str(target.relative_to(ROOT)),
                         "sha256": hashlib.sha256(target.read_bytes()).hexdigest()})
evidence = {
    "id": "2-7-1", "source_passed": True, "replica_passed": False,
    "ready_for_1_to_1": False,
    "method": "Ordinary visible keyboard route, visible PNG wall comparison, independent successor capture.",
    "continuous_route": TAGS[0] + ".json",
    "successor": TAGS[1] + ".json",
    "capture_detector_note": "Unmodified route detector called the exit transition dead before the next stage finished loading. The independent visible successor confirms passage; the raw record is retained unchanged.",
    "observed": [
        "Delayed left-to-right lower jump crosses the first projectile.",
        "Exit wall is present at exit-wall and absent at lower-shot-crossed.",
        "Actor runs through the wall position and reaches x885,y330, then enters the exit.",
        "Independent successor shows different geometry, spawn x762,y186, and two filled progress boxes.",
    ],
    "files": manifest,
}
(ROOT / "poki-part-two-seventh-1-source.json").write_text(
    json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
checkpoint_path = ROOT / "poki-part-two-seventh-checkpoint.json"
checkpoint = json.loads(checkpoint_path.read_text())
checkpoint.update(active="2-7-2", phase="first-source-pass-second-visible",
                  source_passed=["2-7-1"], original_success_observed=True)
checkpoint["current_original"]["state"] = "Second stage visibly entered, actor x762,y186; first stage has a continuous route and independent successor evidence."
checkpoint["remaining"] = "Observe and pass remaining seventh stages; reconstruct verified sources, local browser routes, independent PNG checks and regressions. Exact native and phone checks remain."
checkpoint_path.write_text(json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"source_passes_added": 1, "retained_files": len(manifest),
                  "replica_passes_added": 0, "ready_for_1_to_1": False}))
