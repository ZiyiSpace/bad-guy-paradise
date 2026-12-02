"""Retain the fourth source route and its independently visible fifth stage."""
import hashlib
import json
import shutil
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
TEMP = Path("/tmp/poki-seventh-raw")
DEST = ROOT / "poki-live/part-two-seventh-door-raw"
TAGS = ["poki2-seventh4-stair-route2", "poki2-seventh5-independent-entry"]
route, successor = [json.loads((TEMP / (tag + ".json")).read_text()) for tag in TAGS]
assert not route["actionError"] and not successor["actionError"]
assert any(r.get("player") and r["player"]["x"] == 138
           and r["player"]["y"] == 78 for r in route["records"])
assert successor["records"][-1]["progress"] == [True] * 5
assert successor["records"][-1]["player"] == {"x": 366, "y": 402, "w": 12, "h": 30}

def image(data, state):
    return Image.open(TEMP / next(q["file"] for q in data["images"]
                                  if q["state"] == state)).convert("RGB")

solid = (17, 87, 144)
initial = image(route, "initial")
entry = image(successor, "independent-entry")
assert initial.getpixel((500, 420)) == solid
assert initial.getpixel((500, 480)) != solid
assert entry.getpixel((500, 480)) == solid
assert all(entry.getpixel((x, 15)) == (0, 0, 0)
           for x in [435, 456, 477, 501, 522])
assert entry.getpixel((456, 90)) == solid
assert entry.getpixel((480, 90)) != solid
manifest = []
DEST.mkdir(parents=True, exist_ok=True)
for tag, data in zip(TAGS, [route, successor]):
    files = [TEMP / (tag + ".json"), TEMP / (tag + "-action.js")]
    files += [TEMP / q["file"] for q in data["images"]]
    for source in files:
        target = DEST / source.name
        assert not target.exists(), f"Refuse to replace retained evidence: {target}"
        shutil.copy2(source, target)
        manifest.append({"file": str(target.relative_to(ROOT)),
                         "sha256": hashlib.sha256(target.read_bytes()).hexdigest()})
module = DEST / "seventh-upper-visible-capture-v3.mjs"
assert not module.exists()
shutil.copy2("/tmp/poki2-seventh-upper-capture.mjs", module)
manifest.append({"file": str(module.relative_to(ROOT)),
                 "sha256": hashlib.sha256(module.read_bytes()).hexdigest()})
evidence = {
    "id": "2-7-4", "name": "追踪弹丸、右侧弹板与上行短跳",
    "source_url": "https://poki.com/zh/g/level-devil", "observed_at": "2026-11-25",
    "original_success_observed": True, "original_success_recording_complete": True,
    "single_capture_complete": True, "replica_rebuilt": False,
    "replica_browser_success": False, "ready_for_1_to_1": False,
    "source_captures": [TAGS[0]], "successor_capture": TAGS[1], "successor": "2-7-5",
    "method": "Ordinary held R and visible keyboard route, independent successor and Pillow PNG checks.",
    "capture_detector_note": "Raw exit record says lost-actor: its HUD exclusion hides actors left of135 above90. Last unmasked actor is138,78, followed by distinct fifth-stage geometry and five filled boxes. Retained raw records remain unchanged.",
    "geometry": {
        "coordinate_system": "960x540 sampled visible pixels; exact native masks pending",
        "spawn_visible_after_R": [330, 366, 12, 30],
        "bottom_floor": [0, 396, 960, 36],
        "upper_main_platform": [66, 324, 684, 36],
        "initial_right_lower_visual_wall": [714, 360, 36, 36],
        "door_grey": [108, 78, 27, 30],
        "one_way_pad_bands": [72, 108, 144, 180, 216, 252],
        "right_launch_pads": [[786, 390, 36], [858, 282, 36]],
    },
    "observations": [
        "Touching the lower button early launches a rightward blue projectile; waiting, retreating left or running right after that early touch dies.",
        "The large blue column at death is a projectile impact effect, not a rising lift.",
        "From R, running directly right passes the lower visual wall and reaches the right launch pads before the projectile.",
        "The right pads launch the actor much higher than the ordinary short jumps used on upper one-way footholds.",
        "A continuous leftward sweep walks off the upper footholds and falls; the successful route uses distinct jump presses.",
        "From the right144 pad, jump to the108 band near660; approach618, jump left and land on the252 pad near477.",
        "Move near405, then jump separately onto216,180 and144 bands; jump right near435 onto108, then left to the72 band.",
        "Move to the left edge near327, jump to225 on144; move to183 and jump left into the upper-left door.",
        "Independent fifth-stage pixels contain a raised central door enclosure, isolated launch pads, a432 floor and five filled progress boxes.",
    ],
    "original_solution": [
        "Run directly right to the launch pads, turn left when the far-right launch reaches about171 or higher.",
        "Jump from750 toward660 on the high-right platform; approach618 and jump left toward477, landing on the252 pad.",
        "Move to405 and use separate short jumps up216,180,144; jump right to435 on108 and left to360 on72.",
        "Approach327, jump left to225 on144; approach183 and jump left into the door.",
    ],
    "limits": "Exact automatic-shot trigger, wall removal timing, projectile steering, launch impulses and native collision remain unisolated. Fifth entry366,402 may retain exit input and is not yet a spawn specification. Local replica and phone verification pending.",
    "files": manifest,
}
(ROOT / "poki-part-two-seventh-4-source.json").write_text(
    json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
checkpoint_path = ROOT / "poki-part-two-seventh-checkpoint.json"
checkpoint = json.loads(checkpoint_path.read_text())
checkpoint.update(active="2-7-5", phase="first-four-source-passed-fifth-visible",
                  source_passed=[f"2-7-{i}" for i in range(1, 5)])
checkpoint["current_original"]["state"] = "Fifth stage independently visible with five filled progress boxes and raised center door. Fourth source route retained; seventh replica remains pending."
checkpoint["quality"]["fourth"] = {
    "first_round": "Early button touch and uninterrupted upper-left sweep both failed in ordinary play.",
    "comparison": "Direct right passage reaches launch pads; upper footholds require short separate jumps and central stairs.",
    "revision": "Use a deliberate fall to the252 pad, then distinct jump presses up the central stairs and leftward exit pads.",
    "second_round": "Current route reaches138,78 at exit; independent fifth geometry, all five black progress pixels and separately verified SHA256 records establish original passage only.",
}
checkpoint_path.write_text(json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"source_passes_added": 1, "retained_files": len(manifest),
                  "active": "2-7-5", "ready_for_1_to_1": False}))
