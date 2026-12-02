"""Persist the observed native door entry and the reconstructed wave validation."""
import json
import re
import shutil
from pathlib import Path

root = Path(__file__).resolve().parents[3]
reverse = root / "2026-11-20/only-one-door-reverse"
replica = root / "2026-11-20/only-one-door-replica"
shots = reverse / "research/poki-live"
browser = json.loads((replica / "tests/poki-wave-browser.json").read_text())
assert browser["result"]["end"] == "won" and browser["result"]["completed"]
assert (replica / "tests/poki-wave-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
assert "fidelity checks passed" in (replica / "tests/poki-wave-fidelity-final.log").read_text()
prefix = Path("/tmp/poki5-adaptive-1795508480870")
frames = json.loads(prefix.with_suffix(".json").read_text())
recording = shots / "1-4-5-success-recording"
recording.mkdir(exist_ok=True)
for i, frame in enumerate(frames):
    source = Path(frame["file"])
    dest = f"{i:03d}.png"
    shutil.copyfile(source, recording / dest)
    frame["file"] = dest
(recording / "frames.json").write_text(json.dumps(frames, indent=2) + "\n")
evidence = []
for name, source in [
    ("1-4-5-native-door-entry.png", str(prefix) + "-end.png"),
    ("1-4-5-completed-map.png", "/tmp/poki4-5-completed-map.png"),
    ("1-4-5-failed-descent.png", "/tmp/poki5-after-final-ascent.png"),
    ("1-4-5-replica.png", "/tmp/poki-replica-wave-exit.png"),
    ("1-5-1-original-spawn.png", "/tmp/poki5-1-current-spawn.png"),
]:
    shutil.copyfile(source, shots / name)
    evidence.append("poki-live/" + name)
obs_path = reverse / "research/poki-live-observations.json"
obs = json.loads(obs_path.read_text())
geometry = "整宽地面顶324。阶梯从138、318、498起，各三级，宽36，顶面288/252/216；末组从678起，共五级，顶面288/252/216/180/144。门894，顶288。"
mechanic = "初始六颗圆点接触死亡；三颗中心156/336/516，高198，三颗48/444/660，高306。推进第三组后圆点整体向右移动并变快，后方出现中心高度90..306、每36一颗的七点竖列。"
solution = [
    "逐级跳过阶梯，避开空中圆点。第二组右侧的地面点需要从高台跳过后在空隙落地。",
    "末组第二级台阶低于高处圆点，可暂等前方圆点经过，再跳上更高的台阶；不能一直等，竖列会追来。",
    "在最高级上观察圆点间隔，向右落到门底；落地后角色进入门，随后返回地图并选中第五门。",
]
record = {
    "id": "1-4-5", "original_success_observed": True, "original_failure_observed": True,
    "geometry_observation": geometry, "mechanic": mechanic, "solution_observation": solution,
    "room": {"floor": 324, "step_width": 36, "step_groups": [3, 3, 3, 5]},
    "spawn": {"x": 66, "y": 295}, "door": {"x": 894, "y": 288, "w": 36, "h": 36},
    "old_replica_error": "旧稿是五个40高宽台，没有致死圆点、加速追击和后方竖列。",
    "replica_browser_success": True, "evidence": evidence,
    "native_input_recording": "poki-live/1-4-5-success-recording/frames.json",
    "capture_correction": "采样器把过门动画中角色消失视为异常退出；实际门内角色动画与后续完成地图证实过门。没有把无角色直接当作成功。",
    "independent_comparison": "初始与逐帧画面、原生输入中的错误下落和过门地图，以及既有177..195秒辅助录像。低台等待与门前落地按指定Poki实玩记录。",
    "conformity_status": "地形、圆点含义、整组移动、竖列和原作过门已观察；重建的连续加速度、速度上限、触发中心576、碰撞圆与玩家物理尚未标定。",
}
obs["levels"] = [o for o in obs["levels"] if o["id"] != record["id"]] + [record]
obs["active_audit"] = {
    "id": "1-5-1", "original_success_observed": False, "replica_rebuilt": False,
    "next": "连续核对第五门及剩余主线，继续逐个替换旧近似与模板。",
}
obs["remaining_work"][0] = obs["active_audit"]["next"]
obs["replica_verification"]["wave_browser"] = "../../only-one-door-replica/tests/poki-wave-browser.json"
obs["replica_verification"]["wave_fidelity"] = "../../only-one-door-replica/tests/poki-wave-fidelity-final.log"
obs_path.write_text(json.dumps(obs, ensure_ascii=False, indent=2) + "\n")
raw_path = reverse / "outputs/levels.json"
raw = json.loads(raw_path.read_text())
level = next(l for l in raw["levels"] if l["id"] == "1-4-5")
level["source_version"] = "指定Poki构建" + obs["build_id"] + "原生按键与画面；旧录像仅作辅助对照。"
level["layout"].update({
    "coordinate_system": "960x540归一化画面取整，非原作碰撞数据。",
    "spawn": record["spawn"], "door": record["door"], "geometry": record["room"],
    "relative_description": geometry,
})
level["mechanics"] = [{"description": mechanic, "basis": "指定Poki正常按键实玩与连续截图", "trigger": None, "timing": None}]
level["solution_steps"] = solution
level["win_condition"] = "原作门内角色动画、随后完成地图和进入第五门已观察；普通过门无需碰圆点。"
level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
level["evidence"].append({
    "source_id": "POKI-LIVE", "url": obs["target_url"], "kind": "native_keyboard_play_and_screenshots",
    "retrieved_at": "2026-11-24", "build_id": obs["build_id"],
    "screenshots": ["research/" + e for e in evidence], "original_success_observed": True,
    "original_failure_observed": True,
})
level["unverified"] = ["运动速度曲线与具体触发区域尚未标定", "出生点由重开后的短移回推；精确碰撞和玩家物理未标定", "原作音效、重开时间和秘密钥匙流程未逐项还原"]
level["ready_for_1_to_1"] = False
note = "2026-11-24：第四门第五关已在指定Poki正常输入过门并返回完成地图；重建四组阶梯、致死圆点、加速移动和七点追击竖列，当前二十关有实玩过门记录，仍不称完整1:1。"
if note not in raw["meta"]["revision_notes"]:
    raw["meta"]["revision_notes"].append(note)
raw_path.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n")
spec_path = reverse / "outputs/level-spec.md"
text = f"#### 1-4-5：圆点追着玩家翻过阶梯\n\n指定基准：[Poki Level Devil]({obs['target_url']})，构建`{obs['build_id']}`。\n\n**可见布局**：{geometry}\n\n**原作机关**：{mechanic}\n\n**实玩路线**：\n"
text += "\n".join(f"{i + 1}. {s}" for i, s in enumerate(solution))
text += "\n\n**原作过门与失败证据**：" + "、".join(f"[截图{i}](../research/{e})" for i, e in enumerate(evidence)) + "；[连续成功画面](../research/poki-live/1-4-5-success-recording/frames.json)。\n\n"
text += "**修正与边界**：删除旧宽台近似，恢复四组36格阶梯与致死圆点波。复刻路线、错误分支与可见浏览器过门通过。运动参数、触发中心与玩家物理仍是重建值，`ready_for_1_to_1=false`。\n\n"
spec, count = re.subn(r"(?ms)^#### 1-4-5：.*?(?=^#{1,4} |\Z)", lambda _: text, spec_path.read_text(), count=1)
assert count == 1
spec_path.write_text(spec)
pending = shots / "1-4-5-audit-pending.md"
pending.write_text("本条审计已在2026-11-24完成原作过门观察并重建复刻。当前记录见`1-4-5-success-recording/frames.json`、`1-4-5-native-door-entry.png`和`1-4-5-completed-map.png`。精确物理与速度仍未标定，完整1:1未验收。\n")
print("Saved native stage-five entry, completed map, 73 input frames and current browser validation.")
