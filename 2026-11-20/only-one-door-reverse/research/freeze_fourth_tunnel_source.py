"""Preserve normal source play before rebuilding the fourth tunnel."""
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
raw = research / "poki-live/part-two-tunnels-raw"
temporary = Path("/tmp/poki-part-two-third-raw")
tags = [
    "poki4-tunnels-stage4-jumps", "poki4-tunnels-stage4-door-walk",
    "poki4-tunnels-stage4-center-jump", "poki4-tunnels-stage5-entry",
]
files = []
for tag in tags:
    data = json.loads((temporary / (tag + ".json")).read_text())
    assert not data["actionError"]
    for name in [tag + ".json", tag + "-action.js"] + [x["file"] for x in data["images"]]:
        shutil.copyfile(temporary / name, raw / name)
        files.append("poki-live/part-two-tunnels-raw/" + name)
last = json.loads((raw / "poki4-tunnels-stage5-entry.json").read_text())["records"][-1]
assert last["progress"] == [True] * 5
assert last["player"]["x"] == 114 and last["player"]["y"] == 402
source = {
    "id": "2-3-4", "original_success_observed": True,
    "original_success_recording_complete": True,
    "replica_rebuilt": False, "replica_browser_success": False, "ready_for_1_to_1": False,
    "geometry": {
        "spawn": [78, 114, 12, 30], "door": [858, 288, 36, 36],
        "ceiling_bottom": 72, "hallway": [30, 72, 900, 72],
        "left_wall": [0, 72, 30, 468], "right_wall": [930, 72, 30, 468],
        "floor_columns": [[30, 144, 144, 288], [210, 144, 108, 288],
                          [354, 144, 108, 288], [498, 144, 108, 288],
                          [642, 144, 108, 288], [786, 144, 72, 288]],
        "well_x_positions": [174, 318, 462, 606, 750], "well_width": 36,
        "bottom_floor": [0, 432, 960, 108],
        "door_shaft": [858, 144, 36, 180],
        "door_shaft_right_wall": [894, 144, 36, 288],
        "door_base": [858, 324, 36, 108],
        "side_spike_band_y": [144, 180],
        "side_spike_left_base_x": 858, "side_spike_right_base_x": 894,
        "side_spike_depth": 12, "slot_tip_clearance": [870, 12],
        "well_spike_pixels": {
            "at_y_420_426": "each well +9..+27", "at_y_429": "each well +6..+30",
            "tip_top_pending": True,
        },
        "measurement_resolution": 3,
    },
    "solution": "向右跑，从每井前约18像素起跳，越过174/318/462/606/750五个深井。在门前约840处跳起，继续右行到可见角色约855处松开方向和跳键；横向惯性带到槽中，垂直穿过两侧尖刺落入门。第五房间稳定五格HUD确认。",
    "wrong_route": "在门前846处直接向右走到可见867才松开，惯性继续右移至873附近，在y126处撞槽口侧刺死亡。",
    "motion_pending": "当前本地旧2-3-4模板未替换。来源只普通输入与像素；加速、摩擦、碰撞体和精确时窗未读取引擎，需本地重建并实跑。",
    "evidence": files,
    "successor": {"id": "2-3-5", "spawn": [114, 402, 12, 30],
                  "visible_door": [861, 402, 27, 30], "success_observed": False,
                  "source": "poki4-tunnels-stage5-entry.json"},
    "label_correction": "center-jump保持descend标签到下一房间，不表示失败；以stage5-entry稳定五格及新布局确认通过。",
}
path = research / "poki-part-two-fourth-tunnel-source.json"
path.write_text(json.dumps(source, ensure_ascii=False, indent=2) + "\n")
checkpoint_path = research / "poki-part-two-tunnels-checkpoint.json"
checkpoint = json.loads(checkpoint_path.read_text())
checkpoint["pending_source_room"] = {
    "id": "2-3-4", "original_success_observed": True, "replica_rebuilt": False,
    "evidence": path.name, "next": "先重建2-3-4并做浏览器主路、错路、R与必要回归，再继续已进入的2-3-5。",
}
checkpoint["active_source_entry"] = source["successor"]
checkpoint["source_files"] = list(dict.fromkeys(checkpoint["source_files"] + files))
checkpoint_path.write_text(json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"source_passed": "2-3-4", "active_source": "2-3-5", "local_pending": "2-3-4"}, ensure_ascii=False))
