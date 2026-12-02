"""Preserve the new original-door entry without promoting an unpassed stage."""
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
base = research / "poki-live/part-two-tunnels-raw"
base.mkdir(parents=True, exist_ok=True)
tag = "poki4-tunnels-stage1-walk"
src = Path("/tmp/poki-part-two-third-raw")
data = json.loads((src / (tag + ".json")).read_text())
assert not data["actionError"]
names = [tag + ".json", tag + "-action.js"] + [x["file"] for x in data["images"]]
for name in names:
    shutil.copyfile(src / name, base / name)
checkpoint = {
    "date": "2026-11-25", "id": "2-3-1",
    "original_success_observed": False, "replica_rebuilt": False,
    "reference": "https://poki.com/zh/g/level-devil",
    "method": "Selected the visible third door, pressed Space, then ordinary R and left input; visible canvas pixels only.",
    "entry": {"map_door_css": [348, 237], "canvas_css": [207, 16, 836, 470]},
    "geometry": {
        "spawn": [798, 150, 12, 30], "door": [750, 360, 36, 36],
        "left_wall": [0, 0, 138, 540], "ceiling_bottom": 72,
        "upper_left_floor": [210, 180, 216, 144],
        "upper_right_floor": [534, 180, 426, 144],
        "upper_pit": [426, 252, 108, 72],
        "lower_left_floor": [138, 396, 468, 144],
        "lower_pit": [606, 468, 108, 72],
        "lower_right_floor": [714, 396, 246, 144],
        "right_wall": [822, 324, 138, 72],
        "measurement_resolution": 3,
    },
    "observed_wrong_route": "直走左侧时，上坑108宽块从坑中升到108高度，角色在537/150被挡。块随后向右滑走，盲左继续会落到上坑刺，出现扩散死亡动画，没有过门或后继。",
    "next_probe": "先R重开，在上坑块升起过程中跳登它并向左通过；从138..210左端井落下折返右行，再检查底坑和门前反应。完整主路仍未发现，不能先按旧模板实现。",
    "evidence": ["poki-live/part-two-tunnels-raw/" + x for x in names],
    "exact_1_to_1_verified": False,
}
path = research / "poki-part-two-tunnels-entry-checkpoint.json"
path.write_text(json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n")
continuation = research / "poki-second-door-continuation-checkpoint.json"
current = json.loads(continuation.read_text())
current["next_source_entry"].update(
    evidence=path.name, latest_source=tag + ".json",
    remaining=checkpoint["next_probe"],
)
continuation.write_text(json.dumps(current, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"id": checkpoint["id"], "files": len(names),
                  "original_success_observed": False}, ensure_ascii=False))
