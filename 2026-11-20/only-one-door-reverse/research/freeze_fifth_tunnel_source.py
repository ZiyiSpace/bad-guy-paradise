"""Freeze ordinary-input fifth-room source play and stable completion map."""
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
raw = research / "poki-live/part-two-tunnels-raw"
temporary = Path("/tmp/poki-part-two-fifth-raw")
tags = ["full-wait", "center-ride", "edge-center-reassert", "door-trial",
        "recess-return", "recess-jump", "successor"]
files = []
for suffix in tags:
    tag = "poki4-tunnels-stage5-" + suffix
    data = json.loads((temporary / (tag + ".json")).read_text())
    assert not data["actionError"]
    for name in [tag + ".json", tag + "-action.js"] + [x["file"] for x in data["images"]]:
        shutil.copyfile(temporary / name, raw / name)
        files.append("poki-live/part-two-tunnels-raw/" + name)
success = json.loads((raw / "poki4-tunnels-stage5-recess-jump.json").read_text())
assert success["state"] == "settle"
assert any(i["state"] == "recess-arrival" for i in success["images"])
assert any(i["state"] == "door-approach" for i in success["images"])
successor = json.loads((raw / "poki4-tunnels-stage5-successor.json").read_text())
assert successor["records"][-1]["player"] is None
assert successor["records"][-1]["door"] is None
assert successor["records"][-1]["progress"] == [False] * 5
stage = {
    "id": "2-3-5", "name": "升台先避中洞再穿刺，跳入凹室躲升球",
    "original_success_observed": True, "original_success_recording_complete": True,
    "replica_rebuilt": True, "replica_browser_success": False, "ready_for_1_to_1": False,
    "geometry": {
        "spawn": [114, 402, 12, 30], "door": [858, 396, 36, 36],
        "left_wall": [0, 0, 282, 396], "left_floor": [0, 432, 282, 108],
        "rising_lift": [282, 432, 108, 108], "rising_lift_destination_y": 72,
        "center_gap": [318, 36], "center_gap_lift_y_window": [366, 330],
        "central_wall": [390, 72, 144, 468],
        "descending_lift": [534, 72, 108, 108],
        "descending_lift_continues_below_exit": True,
        "right_wall": [642, 0, 318, 396], "right_floor": [642, 432, 288, 108],
        "right_exit_wall": [930, 396, 30, 144],
        "first_side_spikes": [[282, 144, 12, 36], [378, 144, 12, 36]],
        "recess": [642, 144, 36, 72], "recess_floor_y": 216,
        "rising_ball": {"center_x": 588, "radius": 54,
                        "appearance": "emerges from the descending platform near y240..252, rises up out of the room"},
        "measurement_resolution": 3,
    },
    "solution": "向右贴升台右边，避开318..354中洞；洞闭合后在可见y240附近移到x330，穿过144..180侧刺带并随台到顶。走上右下降台，降到y144后贴右壁；可见y213附近起跳，进入642..678凹室躲开从下方升起的大球。球离开房间后左走离开凹室，落回下降台，贴右壁随台落到下廊并走进右门。稳定完成地图确认。",
    "fail_conditions": [
        "过早站中间，升台中洞打开后掉出房间",
        "一直贴右壁上升，突然出现的侧刺致死",
        "下降时站中间或不跳进右凹室，被升球撞死",
        "一直留在下降台，平台继续降出房间；该段只观察到后续角色消失，未记录完整落底动画",
    ],
    "motion_pending": "升降约30px/s、球上升约180px/s为可见采样后的本地拟合。中洞宽度过渡、侧刺时窗、凹室开启/关闭、球像素轮廓、碰撞和输入窗口未完成精确标定。",
    "successor": "poki-live/part-two-tunnels-raw/poki4-tunnels-stage5-successor-7-stable-successor.png",
    "successor_confirmation": "Visually inspected stable Part II map with three preceding green doors and the next door highlighted.",
    "evidence": files,
}
path = research / "poki-part-two-fifth-tunnel-source.json"
path.write_text(json.dumps(stage, ensure_ascii=False, indent=2) + "\n")
checkpoint_path = research / "poki-part-two-tunnels-checkpoint.json"
checkpoint = json.loads(checkpoint_path.read_text())
checkpoint["pending_source_room"] = stage
checkpoint["source_files"] = list(dict.fromkeys(checkpoint["source_files"] + files))
checkpoint_path.write_text(json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"id": stage["id"], "source_files": len(files),
                  "original_success_observed": True, "browser_pending": True}, ensure_ascii=False))
