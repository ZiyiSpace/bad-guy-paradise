"""Freeze third-stage input route and independently observed fourth stage."""
import hashlib
import json
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
TEMP = Path("/tmp/poki-seventh-raw")
DEST = ROOT / "poki-live/part-two-seventh-door-raw"
TAGS = ["poki2-seventh3-door-return", "poki2-seventh4-independent-entry"]
route, successor = [json.loads((TEMP / (tag + ".json")).read_text()) for tag in TAGS]
assert not route["actionError"] and not successor["actionError"]
assert any(r.get("player") == {"x": 726, "y": 42, "w": 12, "h": 30}
           for r in route["records"][:10])
assert any(r.get("player") and r["player"]["x"] <= 60
           and r["player"]["y"] == 330 and r.get("door", {}).get("x") == 36
           for r in route["records"] if r.get("door"))
assert successor["records"][-1]["progress"] == [True, True, True, True, False]
assert successor["records"][-1]["player"] == {"x": 330, "y": 366, "w": 12, "h": 30}


def image(data, state):
    return Image.open(TEMP / next(q["file"] for q in data["images"]
                                  if q["state"] == state)).convert("RGB")


solid = (17, 87, 144)
initial = image(route, "initial")
moved = image(route, "before-third-drop")
assert initial.getpixel((225, 216)) != solid
assert initial.getpixel((729, 216)) == solid
assert moved.getpixel((225, 216)) == solid
assert moved.getpixel((729, 216)) != solid
fourth = image(route, "fourth-left-gap")
assert fourth.getpixel((225, 300)) == solid
assert fourth.getpixel((729, 300)) != solid
assert any(r.get("player") and 210 <= r["player"]["x"] <= 243
           and r["player"]["y"] >= 324 and r["state"] == "fourth-left-drop"
           for r in route["records"])
entry = image(successor, "independent-entry")
assert all(entry.getpixel((x, 15)) == (0, 0, 0) for x in [435, 456, 477, 501])
assert entry.getpixel((522, 15)) != (0, 0, 0)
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
    "id": "2-7-3", "name": "换位缺口、假落口与换边出口",
    "source_url": "https://poki.com/zh/g/level-devil", "observed_at": "2026-11-25",
    "original_success_observed": True, "original_success_recording_complete": True,
    "single_capture_complete": True, "replica_rebuilt": False,
    "replica_browser_success": False, "ready_for_1_to_1": False,
    "source_captures": [TAGS[0]], "successor_capture": TAGS[1], "successor": "2-7-4",
    "method": "Ordinary held R, ordinary keyboard route, visible Canvas pixels and independent Pillow checks.",
    "capture_detector_note": "Raw route labels the exit transition lost-actor. Actor reaches left door x60,y330; distinct independent fourth-stage pixels and four filled progress boxes establish passage. Raw records remain unchanged.",
    "geometry": {
        "coordinate_system": "960x540 sampled visible pixels; native drawing and collision pending",
        "spawn_visible_after_R": [726, 42, 12, 30],
        "floor_bands": [72, 144, 216, 288, 360],
        "floor_thickness": 36,
        "initial_gaps": [[210, 72, 36], [714, 144, 36], [210, 216, 36], [714, 288, 36]],
        "third_gap_after_trigger": [714, 216, 36],
        "fourth_nonvisual_passage": [210, 288, 36],
        "fourth_false_visible_gap": [714, 288, 36],
        "door_grey_initial": [897, 330, 27, 30],
        "door_grey_final": [36, 330, 27, 30],
    },
    "observations": [
        "R restores the third-stage actor around726,42; the earlier successor capture at906,42 had inherited rightward movement and is not the spawn specification.",
        "First two drops alternate left210 and right714.",
        "Third-floor idle waiting near726 leaves its left gap unchanged.",
        "Approaching the third floor's center around483 moves its gap from210 to714 and changes the lower guns.",
        "Immediate reversal succeeds; continuing left toward the old gap dies to a reversed projectile.",
        "Waiting750ms before the third right-hand drop avoids the next corridor's crossing projectile.",
        "The fourth floor's visible right gap supports the actor even after recentering. At the left210..246 region, solid-colored floor pixels remain visible while the actor falls through.",
        "Bottom running makes the right door leave the view around actor447; it reappears at36.",
        "Reverse at the relocating door and run left to enter it before the bottom projectile catches up.",
        "Independent fourth-stage canvas has a button corridor and dashed platforms, and four filled progress boxes.",
    ],
    "original_solution": [
        "Run left into the first gap, then right into the second gap.",
        "Briefly wait on the third floor, approach center until its gap moves, then immediately reverse right.",
        "Pause before the new right gap to let the fourth-floor shot pass; drop into fourth.",
        "Run left to210..246 on the fourth floor; fall through the solid-looking floor.",
        "Run right along the bottom until the door begins relocating; reverse left and enter the new left door.",
    ],
    "limits": "Exact trigger boundaries, fake-gap collision rule, gun firing delays and projectile animation remain unisolated; replica/browser/native/phone verification pending.",
    "files": manifest,
}
(ROOT / "poki-part-two-seventh-3-source.json").write_text(
    json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
checkpoint_path = ROOT / "poki-part-two-seventh-checkpoint.json"
checkpoint = json.loads(checkpoint_path.read_text())
checkpoint.update(active="2-7-4", phase="first-three-source-passed-fourth-visible",
                  source_passed=["2-7-1", "2-7-2", "2-7-3"])
checkpoint["current_original"]["state"] = "Fourth stage independently visible: actor330,366, four filled progress boxes, upper-left door and dashed footholds. Third source pass retained; no seventh replica implementation yet."
checkpoint["quality"]["third"] = {
    "first_round": "Original snake path failed after third gap relocation.",
    "comparison": "Idle near726 does not move gap; visible-pixel turn at483 does. Recentering fourth visible gap still stands over empty pixels.",
    "revision": "Turn immediately on third gap relocation, wait for crossing shot, run left on fourth, then reverse at bottom door relocation.",
    "second_round": "Current R route reaches actor60,330 at relocated left door. Separate fourth canvas and four filled progress boxes, independent PNG gap comparisons and retained file hashes prove source passage only.",
}
checkpoint_path.write_text(json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"source_passes_added": 1, "retained_files": len(manifest),
                  "active": "2-7-4", "ready_for_1_to_1": False}))
