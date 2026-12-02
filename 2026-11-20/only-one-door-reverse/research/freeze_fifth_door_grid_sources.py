"""Freeze selected visible source runs; no claims about the unchanged replica."""
import hashlib
import json
import shutil
from pathlib import Path

base = Path(__file__).resolve().parent
temporary = Path("/tmp/poki-part-two-fifth-door-raw")
raw = base / "poki-live/part-two-fifth-door-raw"
raw.mkdir(exist_ok=True)
selected = [
    "poki2-fifth1-zigzag-attempt",
    "poki2-fifth1-door-height-route",
    "poki2-fifth2-open-release-check",
    "poki2-fifth2-switchback",
    "poki2-fifth2-upper-switchback",
    "poki2-fifth2-drop-dodge-route",
    "poki2-fifth3-correct-entry-route",
    "poki2-fifth3-down-return-route",
    "poki2-fifth3-far-right-exit-route",
    "poki2-fifth3-left-door-route",
    "poki2-fifth4-reset-initial",
]
runs, files = {}, {}
for tag in selected:
    run = json.loads((temporary / (tag + ".json")).read_text())
    assert run["actionError"] is None, tag
    assert run["records"], tag
    names = [tag + ".json", tag + "-action.js"] + [x["file"] for x in run["images"]]
    for name in names:
        source = temporary / name
        assert source.is_file(), source
        shutil.copyfile(source, raw / name)
        files[name] = hashlib.sha256((raw / name).read_bytes()).hexdigest()
    runs[tag] = run

def image(tag, state):
    match = [x for x in runs[tag]["images"] if x["state"] == state]
    assert len(match) == 1, (tag, state)
    return "poki-live/part-two-fifth-door-raw/" + match[0]["file"]

main = {
    1: "poki2-fifth1-door-height-route",
    2: "poki2-fifth2-drop-dodge-route",
    3: "poki2-fifth3-left-door-route",
}
spawns = {1: [330, 402, 12, 30], 2: [510, 438, 12, 30], 3: [474, 438, 12, 30]}
observations = {
    1: [
        "Lower single block, right zigzag corridor, door at246,72.",
        "Long spiked bar starts near606,450, follows the zigzag upwards, then rushes left in the upper chamber.",
        "Arriving at y42 puts the player above the door and the pursuing bar kills the player.",
        "Arriving in the door cell at y78 passes the level; the next scene has two filled progress squares.",
    ],
    2: [
        "Initially only a short lower room at426,432..570,468 and the isolated door room at462,72..570,108 are open.",
        "Moving right expands a corridor to606..642; rising opens a long leftward passage at360..396.",
        "The connector to the288..324 passage shifts from282..318 to318..354. Trigger it, return right, then rise.",
        "The upper solid block426..534 drops from144..216 into216..288; retreat to the534..570 column, rise above it, then cross left.",
        "The final door lies in the72..108 cell row; passing it produces the three-filled-square maze scene.",
    ],
    3: [
        "Spawn at474,438 on the36x36 block462,468; a many-branch maze fills the room.",
        "Entering the central390..570 lower room seals its exits; the outermost right column also becomes a dead end.",
        "The side column750..786 rises to the180..216 room. Entering this room rewrites the upper maze.",
        "Continue right to the894..930 column, rise to108..144, then run left to390..426.",
        "The right side below the door closes. Rise through the left column and enter the door from the left.",
        "Multiple staggered circular gears move upwards from below the canvas; exact radii, rates and trigger times remain uncalibrated.",
        "ArrowDown caused no movement during the recorded test in the upper right room.",
    ],
}
for stage, tag in main.items():
    last = runs[tag]["records"][-1]
    assert last["progress"] == [i <= stage for i in range(5)], (stage, last["progress"])
    success_image = image(tag, "final" if stage == 1 else
                          "third-stage-confirmed" if stage == 2 else "fourth-stage-confirmed")
    evidence = ["poki-live/part-two-fifth-door-raw/" + tag + ".json",
                "poki-live/part-two-fifth-door-raw/" + tag + "-action.js",
                image(tag, "initial"), success_image]
    node = {
        "id": f"2-5-{stage}",
        "source_url": "https://poki.com/zh/g/level-devil",
        "observed_at": "2026-11-25",
        "method": "Ordinary keyboard input, visible canvas pixels and progress squares only.",
        "original_success_observed": True,
        "original_success_recording_complete": True,
        "replica_rebuilt": False,
        "replica_browser_success": False,
        "ready_for_1_to_1": False,
        "initial_spawn": spawns[stage],
        "initial_image": image(tag, "initial"),
        "success_image": success_image,
        "source_run": evidence[0],
        "observations": observations[stage],
        "movement": {
            "type": "committed-grid-steps",
            "cell_size_observed": 36,
            "keys_verified": ["ArrowLeft", "ArrowRight", "ArrowUp"],
            "release": "Movement completes the current cell after key release.",
            "timing": "Uncalibrated. Captures run around24..30fps and cannot establish native timing.",
            "comparison": "Continuous hover and ordinary jump physics do not reproduce the observed36-pixel stop positions and repeated cell pauses.",
        },
        "reference_colors": {"background": "#c7d98e", "solid": "#308176"},
        "evidence": evidence,
    }
    (base / f"poki-part-two-grid-{stage}-source.json").write_text(
        json.dumps(node, ensure_ascii=False, indent=2) + "\n")

release_run = runs["poki2-fifth2-open-release-check"]
release_image = [x for x in release_run["images"] if x["state"] == "open-air-release"][0]
release_record = next(r for r in release_run["records"] if r["frame"] == release_image["frame"])
assert release_record["player"]["y"] == 408
assert release_run["records"][-1]["player"]["y"] == 402
assert not release_run["records"][-1]["input"]

tag = "poki2-fifth4-reset-initial"
last = runs[tag]["records"][-1]
assert last["player"] == {"x": 438, "y": 186, "w": 12, "h": 30}
assert last["progress"] == [True, True, True, True, False]
active = {
    "id": "2-5-4", "name": "格子通道、方形符号与分离的门",
    "source_url": "https://poki.com/zh/g/level-devil", "observed_at": "2026-11-25",
    "method": "R after the independently observed third-stage passage; visible canvas pixels.",
    "original_success_observed": False, "replica_rebuilt": False,
    "replica_browser_success": False, "ready_for_1_to_1": False,
    "initial_spawn": [438, 186, 12, 30],
    "initial_door_candidate": [498, 180, 36, 36],
    "reference_colors": {"background": "#c7d98e", "solid": "#308176"},
    "stable_image": image(tag, "stable-initial"),
    "latest_source": "poki-live/part-two-fifth-door-raw/" + tag + ".json",
    "source_passed_in_this_door": ["2-5-1", "2-5-2", "2-5-3"],
    "replica_pending_in_this_door": ["2-5-1", "2-5-2", "2-5-3", "2-5-4", "2-5-5"],
    "evidence": [image(tag, "stable-initial"),
                 "poki-live/part-two-fifth-door-raw/" + tag + ".json"],
    "remaining": "实玩第五门4/5和全部后续主线；重建第五门全部格子控制关卡，浏览器通关/反例/R和独立像素对照后批量六Wiki注册；之后补Balls首关、16-1连续来源、动态精确参数、地图脸/真实总数、HUD和手机。",
}
(base / "poki-part-two-fifth-door-checkpoint.json").write_text(
    json.dumps(active, ensure_ascii=False, indent=2) + "\n")
for name, key in [("poki-part-two-fourth-door-checkpoint.json", "active_entry"),
                  ("poki-second-door-continuation-checkpoint.json", "next_source_entry"),
                  ("poki-live-observations.json", "active_audit")]:
    path = base / name
    data = json.loads(path.read_text())
    data[key] = active
    if name == "poki-second-door-continuation-checkpoint.json":
        data["remaining"][0] = active["remaining"]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
(base / "poki-part-two-grid-source-manifest.json").write_text(json.dumps({
    "runs": selected, "files": files, "source_success": ["2-5-1", "2-5-2", "2-5-3"],
    "active": "2-5-4", "replica_rebuilt": False, "ready_for_1_to_1": False,
    "movement_check": {"release_y": 408, "settled_y": 402, "settled_input": []},
}, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"source_passed": 3, "active": active["id"],
                  "verified_files": len(files), "replica_rebuilt": False}))
