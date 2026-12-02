"""Freeze selected visible play; keep source, replica, and exact-match claims separate."""
import hashlib
import json
import shutil
from pathlib import Path

base = Path(__file__).resolve().parent
temporary = Path("/tmp/poki-part-two-fifth-door-raw")
raw = base / "poki-live/part-two-fifth-door-raw"
manifest_path = base / "poki-part-two-grid-source-manifest.json"
manifest = json.loads(manifest_path.read_text())
selected = [
    "poki2-fifth4-left-symbol",
    "poki2-fifth4-top-symbol",
    "poki2-fifth4-left-room-symbol",
    "poki2-fifth4-middle-right-symbol",
    "poki2-fifth4-middle-left-symbol",
    "poki2-fifth4-lower-right-symbol",
    "poki2-fifth4-door-approach",
    "poki2-fifth4-teeth-test",
    "poki2-fifth4-lower-left-route",
    "poki2-fifth4-lower-left-continuation",
    "poki2-fifth4-second-middle-left",
    "poki2-fifth4-continuous-door-route",
    "poki2-fifth5-reset-initial",
    "poki2-fifth5-right-down",
    "poki2-fifth5-up-test",
    "poki2-fifth5-wasd-test",
    "poki2-fifth5-space-test",
    "poki2-fifth5-block-right-down",
    "poki2-fifth5-lift-right",
]
runs = {}
for tag in selected:
    run = json.loads((temporary / (tag + ".json")).read_text())
    assert run["actionError"] is None and run["records"], tag
    runs[tag] = run
    names = [tag + ".json", tag + "-action.js"] + [i["file"] for i in run["images"]]
    for name in names:
        shutil.copyfile(temporary / name, raw / name)
        manifest["files"][name] = hashlib.sha256((raw / name).read_bytes()).hexdigest()
    if tag not in manifest["runs"]:
        manifest["runs"].append(tag)

def image(tag, state):
    images = [i for i in runs[tag]["images"] if i["state"] == state]
    assert len(images) == 1, (tag, state)
    return "poki-live/part-two-fifth-door-raw/" + images[0]["file"]

success = "poki2-fifth4-continuous-door-route"
run = runs[success]
assert run["state"] == "passed"
assert run["records"][-1]["progress"] == [True] * 5
initial_frame = next(i["frame"] for i in run["images"] if i["state"] == "initial")
initial = next(r for r in run["records"] if r["frame"] == initial_frame)
assert initial["player"] == {"x": 438, "y": 186, "w": 12, "h": 30}
assert any(r["progress"] == [True, True, True, True, False] for r in run["records"])
assert runs["poki2-fifth4-teeth-test"]["records"][-1]["player"] is None
source_four = {
    "id": "2-5-4",
    "source_url": "https://poki.com/zh/g/level-devil",
    "observed_at": "2026-11-25",
    "method": "Ordinary keyboard inputs and visible canvas pixels; uninterrupted reset-to-passage run.",
    "original_success_observed": True,
    "original_success_recording_complete": True,
    "replica_rebuilt": False, "replica_browser_success": False, "ready_for_1_to_1": False,
    "initial_spawn": [438, 186, 12, 30],
    "initial_door": [498, 180, 36, 36],
    "initial_image": image(success, "initial"),
    "success_image": image(success, "fifth-stage-confirmed"),
    "source_run": "poki-live/part-two-fifth-door-raw/" + success + ".json",
    "movement": {
        "type": "committed-grid-steps", "cell_size_observed": 36,
        "keys_verified": ["ArrowLeft", "ArrowRight", "ArrowUp"],
        "release": "Completes the current grid step.",
        "timing": "Not calibrated against native timing; visible capture cadence varies.",
    },
    "observations": [
        "Start room210..462,y180..216. Moving left to330 and rising opens the318..354 connector to the108..144 top row.",
        "Start-room left square sends the player to294,294 in an isolated chamber that becomes spiked; this route kills the player.",
        "The top-right square sends the player to114,366 in the left L room.",
        "Move right to186, rise to294, then left to the120,306 square. It sends the player to618,366 in the middle T room.",
        "In the successful run the middle right square returns to618,366; the subsequent middle left square sends the player to618,438 in the lower bent passage.",
        "A separate run used middle left twice: the first returned to618,366, the second sent to618,438. Arrival depends on prior use; per-symbol fixed destinations are insufficient.",
        "From the lower passage move right690, up366, right798, then up to the804,270 square. Arrival is510,186 in the door room.",
        "Lower-left approach is cut by a large circular obstacle and killed the player before a portal arrival could be observed.",
        "The door begins moving right around the top-square approach and eventually stops inside the spiked786..894 region.",
        "An uninterrupted route catches the door before it reaches the spiked region. Waiting across separate tool calls let it reach the spikes, where running right killed the player.",
        "The successful run produces the fifth-stage open vertical room and five filled progress squares.",
    ],
    "reference_colors": {"background": "#c7d98e", "solid": "#308176"},
    "evidence": [
        "poki-live/part-two-fifth-door-raw/" + success + ".json",
        "poki-live/part-two-fifth-door-raw/" + success + "-action.js",
        image(success, "initial"), image(success, "door-room-arrival"),
        image(success, "fifth-stage-confirmed"),
        "poki-live/part-two-fifth-door-raw/poki2-fifth4-second-middle-left.json",
        "poki-live/part-two-fifth-door-raw/poki2-fifth4-teeth-test.json",
    ],
}
(base / "poki-part-two-grid-4-source.json").write_text(
    json.dumps(source_four, ensure_ascii=False, indent=2) + "\n")

tag = "poki2-fifth5-reset-initial"
last = runs[tag]["records"][-1]
assert last["player"] == {"x": 438, "y": 294, "w": 12, "h": 30}
right_run = runs["poki2-fifth5-right-down"]
right_live = [r for r in right_run["records"] if r["state"] == "right-to-door" and
              r["player"] and r["player"]["h"] >= 18 and r["player"]["w"] <= 18]
assert any(r["player"]["y"] > 390 for r in right_live)
assert all(r["player"]["x"] in [435, 438] for r in right_live)
up_last = runs["poki2-fifth5-up-test"]["records"][-1]
assert up_last["player"]["y"] == 114
assert any(o["x"] == 426 and o["y"] == 144 and o["w"] == o["h"] == 36
           for o in up_last["coloredObjects"])
active = {
    "id": "2-5-5", "name": "控制脚下方块，横移不携带角色",
    "source_url": "https://poki.com/zh/g/level-devil", "observed_at": "2026-11-25",
    "method": "Keyboard inputs with visible player and36px block measurements.",
    "original_success_observed": False, "replica_rebuilt": False,
    "replica_browser_success": False, "ready_for_1_to_1": False,
    "initial_spawn": [438, 294, 12, 30],
    "initial_door": [606, 360, 36, 36],
    "initial_controlled_block": [426, 324, 36, 36],
    "door_base": [606, 396, 36, 36],
    "room": [282, 72, 396, 468],
    "stable_image": image(tag, "stable-initial"),
    "latest_source": "poki-live/part-two-fifth-door-raw/poki2-fifth5-lift-right.json",
    "observations": [
        "ArrowRight moves the36px block right while the player's x stays435..438 and the player falls.",
        "ArrowUp moves the block up and pushes the standing player upwards; the recorded released positions are block426,144 and player438,114.",
        "Space also moved the block upwards; D+W did not move the falling character horizontally.",
        "ArrowDown at the door column left the block at606,324; no downward motion or passage was observed.",
        "Raising the block to216, waiting, and then holding right also caused the player to fall; horizontal carriage is not restored by the lift.",
        "The top444,72 and left282,306 nubs and exact falling/collision rules remain under investigation.",
        "No successful source route yet; do not substitute a normal jumping template.",
    ],
    "source_passed_in_this_door": [f"2-5-{i}" for i in range(1, 5)],
    "replica_pending_in_this_door": [f"2-5-{i}" for i in range(1, 6)],
    "reference_colors": {"background": "#c7d98e", "solid": "#308176"},
    "evidence": [
        image(tag, "stable-initial"),
        "poki-live/part-two-fifth-door-raw/poki2-fifth5-right-down.json",
        "poki-live/part-two-fifth-door-raw/poki2-fifth5-up-test.json",
        "poki-live/part-two-fifth-door-raw/poki2-fifth5-wasd-test.json",
        "poki-live/part-two-fifth-door-raw/poki2-fifth5-space-test.json",
        "poki-live/part-two-fifth-door-raw/poki2-fifth5-block-right-down.json",
        "poki-live/part-two-fifth-door-raw/poki2-fifth5-lift-right.json",
    ],
    "remaining": "实玩2-5-5；以格子步进和方块控制重建2-5，浏览器通关/反例/R及独立图像对照后批量六Wiki注册；继续全部后续主线，再补Balls首关、16-1连续来源、精确动态、地图脸/总数、HUD和手机。",
}
for name in ["poki-part-two-grid-5-source.json", "poki-part-two-fifth-door-checkpoint.json"]:
    (base / name).write_text(json.dumps(active, ensure_ascii=False, indent=2) + "\n")
for name, key in [("poki-part-two-fourth-door-checkpoint.json", "active_entry"),
                  ("poki-second-door-continuation-checkpoint.json", "next_source_entry"),
                  ("poki-live-observations.json", "active_audit")]:
    path = base / name
    data = json.loads(path.read_text())
    data[key] = active
    if name == "poki-second-door-continuation-checkpoint.json":
        data["remaining"][0] = active["remaining"]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
manifest["source_success"] = active["source_passed_in_this_door"]
manifest["active"] = active["id"]
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
for name, expected in manifest["files"].items():
    assert hashlib.sha256((raw / name).read_bytes()).hexdigest() == expected, name
print(json.dumps({"source_passed": 4, "active": "2-5-5",
                  "verified_files": len(manifest["files"]), "replica_rebuilt": False}))
