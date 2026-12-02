"""Freeze visible fifth passage, map continuation and independent eighth entry."""
import hashlib
import json
import shutil
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
TEMP = Path("/tmp/poki-seventh-raw")
DEST = ROOT / "poki-live/part-two-seventh-door-raw"
TAGS = [
    "poki2-seventh5-three-button-door",
    "poki2-seventh5-door-align",
    "poki2-eighth1-visible-entry",
]
data = [json.loads((TEMP / f"{tag}.json").read_text()) for tag in TAGS]
assert all(not q["actionError"] for q in data)
route, continuation, entry = data
assert route["state"] == "door-watch"
assert route["records"][-1]["player"] == {"x": 495, "y": 78, "w": 9, "h": 30}
assert continuation["records"][0]["player"] == route["records"][-1]["player"]
assert continuation["records"][-1]["progress"] == [False] * 5
assert entry["records"][-1]["progress"] == [True, False, False, False, False]
assert entry["records"][-1]["door"] == {"x": 861, "y": 330, "w": 27, "h": 30}

def image(capture, state):
    name = next(q["file"] for q in capture["images"] if q["state"] == state)
    return Image.open(TEMP / name).convert("RGB")

solid, background = (17, 87, 144), (219, 195, 108)
initial, first, second, third = [
    image(route, state)
    for state in ["initial", "frame-96", "frame-216", "frame-336"]
]
assert all(initial.getpixel((456, y)) == solid for y in [90, 120, 150])
assert first.getpixel((456, 150)) == background
assert first.getpixel((456, 120)) == solid
assert second.getpixel((456, 120)) == background
assert second.getpixel((456, 90)) == solid
assert third.getpixel((456, 90)) == background
assert all(q.getpixel((480, 120)) == solid for q in [initial, first, second, third])
next_image = image(entry, "independent-entry")
assert next_image.getpixel((228, 100)) == (40, 75, 140)
assert next_image.getpixel((480, 480)) == (40, 75, 140)
assert next_image.getpixel((480, 120)) == (228, 171, 72)
manifest = []
DEST.mkdir(parents=True, exist_ok=True)
for tag, capture in zip(TAGS, data):
    files = [TEMP / f"{tag}.json", TEMP / f"{tag}-action.js"]
    files += [TEMP / q["file"] for q in capture["images"]]
    for source in files:
        target = DEST / source.name
        assert not target.exists(), f"Refuse to replace retained evidence: {target}"
        shutil.copy2(source, target)
        manifest.append({
            "file": str(target.relative_to(ROOT)),
            "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
        })
for source in [
    Path("/tmp/seventh5-source-map.png"),
    Path("/tmp/seventh5-next-map.png"),
]:
    target = DEST / source.name
    assert not target.exists()
    shutil.copy2(source, target)
    manifest.append({
        "file": str(target.relative_to(ROOT)),
        "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
    })
evidence = {
    "id": "2-7-5",
    "name": "左右左三次按钮、低位折返与中央高门",
    "source_url": "https://poki.com/zh/g/level-devil",
    "observed_at": "2026-11-25",
    "original_success_observed": True,
    "original_success_recording_complete": True,
    "single_capture_complete": False,
    "replica_rebuilt": False,
    "replica_browser_success": False,
    "ready_for_1_to_1": False,
    "source_captures": TAGS[:2],
    "successor_capture": TAGS[2],
    "successor": "2-8-1",
    "method": "Ordinary R, arrows and short jump; visible sampled canvas only. Separate map and eighth entry, independent Pillow geometry checks.",
    "capture_note": "The full three-button capture ends at495,78 with9px visible actor width. The next capture starts at the same visible position, records disappearance and map. This is a split passage; no single-capture or exact-native claim.",
    "geometry": {
        "coordinate_system": "960x540 sampled pixels; exact native masks pending",
        "spawn_after_R": [366, 402, 12, 30],
        "floor": [30, 432, 900, 72],
        "door_grey": [468, 78, 24, 30],
        "side_walls": [[453, 0, 12, 180], [495, 0, 12, 180]],
        "center_block": [462, 108, 36, 36],
        "wall_bottom_sequence": [180, 144, 108, 0],
        "button_sequence": [[180, 420, 24, 12], [756, 420, 24, 12], [180, 420, 24, 12]],
        "launch_pads": [[66, 426, 36], [246, 426, 36], [462, 426, 36], [678, 426, 36], [858, 426, 36],
                        [174, 354, 36], [750, 354, 36], [354, 318, 36], [570, 318, 36],
                        [66, 246, 36], [246, 246, 36], [678, 246, 36], [858, 246, 36],
                        [390, 174, 36], [534, 174, 36]],
    },
    "original_solution": [
        "Left toward225; steer222 until ground402, then left onto192 button and immediately right.",
        "Right toward804; steer810 until ground402, then left onto765 button.",
        "Left toward633; steer630 until ground402 to skip the upper middle pad.",
        "Left toward519, short-jump while continuing left to avoid the central462 bottom launch pad and projectile interception.",
        "Left toward225; steer222 until ground, touch left button again and immediately right.",
        "Ride246 bottom and354 intermediate launch pads while moving toward477; land at the central door.",
    ],
    "observations": [
        "Ground contacts are necessary; upper crossings skip the buttons.",
        "Wall bottoms become144 after first contact and108 after second, then both walls disappear after third. The108..144 center block remains.",
        "An upper return is blocked by the second-state wall and is intercepted by the homing projectile.",
        "The first lower return still dies because the462 bottom launch pad sends the actor into the projectile.",
        "A short jump over the462 bottom pad avoids that interception and reaches the third button.",
        "The next settled group has orange background, four hanging columns, a360 floor, right door861,330 and one filled progress box.",
    ],
    "limits": "Original passage confirmed across two captures. Exact homing steering, native collision masks, timing, full-group continuous original recording, local replica and phone checks remain.",
    "files": manifest,
}
(ROOT / "poki-part-two-seventh-5-source.json").write_text(
    json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
checkpoint_path = ROOT / "poki-part-two-seventh-checkpoint.json"
checkpoint = json.loads(checkpoint_path.read_text())
checkpoint.update(active="2-8-1", phase="all-five-source-passed-replica-pending",
                  source_passed=[f"2-7-{i}" for i in range(1, 6)])
checkpoint["current_original"]["state"] = "Eighth group independently visible: orange room, four hanging columns,360 floor and one filled box. All seventh source passages retained; replica pending."
checkpoint["remaining"] = "Reconstruct seventh from five retained sources, run local main and failure routes, R and continuous chain, independent PNG comparison and existing regressions. Continue eighth. Exact native and phone checks remain."
checkpoint["quality"]["fifth"] = {
    "first_round": "Both uninterrupted upper return and lower return died after two contacts.",
    "comparison": "Visible projectile position isolates central462 launch as the lower interception; short jump over it is tested against the failed route.",
    "revision": "Drop at630, short jump at519, touch the left button a third time and ride left launch pads to the door.",
    "second_round": "Independent PNGs show180→144→108→0 sidewalls, unchanged lower block, retained map and distinct eighth geometry. Passage is split across two captures; local and exact1:1 remain false.",
}
checkpoint_path.write_text(json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"source_passes_added": 1, "retained_files": len(manifest),
                  "active": "2-8-1", "single_capture_complete": False,
                  "ready_for_1_to_1": False}))
