"""Retain second-stage source passage with independent visible successor."""
import hashlib
import json
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
TEMP = Path("/tmp/poki-seventh-raw")
DEST = ROOT / "poki-live/part-two-seventh-door-raw"
TAGS = ["poki2-seventh2-final-retreat", "poki2-seventh3-visible-actor-entry"]
route, successor = [json.loads((TEMP / (tag + ".json")).read_text()) for tag in TAGS]
assert not route["actionError"] and not successor["actionError"]
assert route["records"][0]["player"]["x"] == 762
assert route["records"][-1]["progress"] == [True, True, True, False, False]
assert successor["records"][0]["player"] == {"x": 906, "y": 42, "w": 9, "h": 30}
assert successor["records"][-1]["progress"] == [True, True, True, False, False]


def image(state):
    return Image.open(TEMP / next(q["file"] for q in route["images"]
                                  if q["state"] == state)).convert("RGB")


solid = (17, 87, 144)
for state, clear_until in [("wall-after-1", 714), ("wall-after-2", 750)]:
    img = image(state)
    assert all(img.getpixel((x, 300)) != solid for x in range(678, clear_until, 3))
    assert all(img.getpixel((x, 300)) == solid for x in range(clear_until, 822, 3))
assert image("final-proximity-trigger").getpixel((801, 300)) != solid
assert image("final-safe-left").getpixel((801, 300)) == solid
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
recorder = DEST / "seventh-visible-capture-v2.mjs"
shutil.copy2(Path("/tmp/poki2-seventh-visible-capture.mjs"), recorder)
manifest.append({"file": str(recorder.relative_to(ROOT)),
                 "sha256": hashlib.sha256(recorder.read_bytes()).hexdigest()})
evidence = {
    "id": "2-7-2", "name": "按钮逐段拆墙与最后的再生障碍",
    "source_url": "https://poki.com/zh/g/level-devil", "observed_at": "2026-11-25",
    "original_success_observed": True, "original_success_recording_complete": True,
    "single_capture_complete": True, "replica_rebuilt": False,
    "replica_browser_success": False, "ready_for_1_to_1": False,
    "source_captures": [TAGS[0]], "successor_capture": TAGS[1], "successor": "2-7-3",
    "method": "Ordinary keyboard input, visible Canvas capture and independent Pillow PNG checks.",
    "observations": [
        "The actor starts at visible x762,y186 above the lower corridor.",
        "The lower button launches one rightward projectile from the left gun.",
        "Visible projectile speed is greater than actor running speed; a direct run dies against the wall.",
        "Each of the first four projectiles removes a36px portion of the144px lower wall.",
        "Jumping left near the button crosses the projectile; repeat button landings progressively clear the wall.",
        "After the wall clears, an additional36px obstacle reappears near the exit and another projectile launches on the final approach.",
        "Retreat left beyond the overhead platform, jump across the last projectile, then follow it into the exit.",
        "Separate third-stage geometry, actor x906,y42 and three filled progress boxes confirm passage.",
    ],
    "limits": "Precise proximity threshold, delay, wall regeneration trigger and collision remain to be isolated. Row scans of the third impact include camera shake; no exact native mask claim.",
    "original_solution": [
        "Drop off the upper-left ledge and jump onto the lower button.",
        "Wait for each shot, jump left across it, wait for the wall impact, then land on the button again; repeat four times.",
        "Jump across the button while leaving, approach about678, then retreat to about486.",
        "Jump left across the final projectile, reverse after crossing, then follow it into the exit.",
    ],
    "files": manifest,
}
(ROOT / "poki-part-two-seventh-2-source.json").write_text(
    json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
checkpoint_path = ROOT / "poki-part-two-seventh-checkpoint.json"
checkpoint = json.loads(checkpoint_path.read_text())
checkpoint.update(active="2-7-3", phase="first-two-source-passed-third-visible",
                  source_passed=["2-7-1", "2-7-2"], original_success_observed=True)
checkpoint["current_original"]["state"] = "Third stage independently visible: actor906,42; three filled progress boxes. Second-stage continuous source pass retained."
checkpoint["quality"] = {
    "first_round": "Direct second-stage exit running died; first safe projectile removed only36px of wall.",
    "comparison": "Repeated button shots versus straight pursuit showed four-step removal; jumping over the button did not prevent the last extra shot.",
    "revision": "Retreat after final approach, cross the last projectile in the open left corridor, then follow it.",
    "second_round": "Current continuous route reaches three filled progress boxes; independent successor shows distinct five-floor geometry and actor906,42. Pillow compares initial removal and final wall reappearance. Replica and exact1:1 pending.",
}
checkpoint_path.write_text(json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"source_passes_added": 1, "retained_files": len(manifest),
                  "active": "2-7-3", "ready_for_1_to_1": False}))
