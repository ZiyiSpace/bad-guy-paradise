"""Merge seventh-door source evidence and actual current replica checks."""
import json
import re
import shutil
from pathlib import Path

reverse = Path(__file__).resolve().parents[1]
replica = reverse.parent / "only-one-door-replica"
research = reverse / "research"
source_path = research / "poki-spring-observations.json"
source = json.loads(source_path.read_text())
browser = json.loads((replica / "tests/poki-springs-browser.json").read_text())
native = json.loads((replica / "tests/poki-springs-native.json").read_text())
fidelity = json.loads((replica / "tests/poki-springs-fidelity-final.log").read_text())
regression = json.loads((replica / "tests/poki-springs-e2e.log").read_text())
assert len(browser["results"]) == 5 and all(r["end"] == "won" for r in browser["results"])
assert native["result"]["status"] == "won" and not native["result"]["wrappedStep"]
assert native["result"]["bounces"][-1]["count"] == 0
assert len(fidelity["results"]) == 5 and len(fidelity["failures"]) == 9
assert all(r["status"] == "won" for r in fidelity["results"])
assert (replica / "tests/poki-springs-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
assert len(regression["results"]) == 20 and all(r["ok"] for r in regression["results"]) and not regression["errors"]
(replica / "tests/poki-springs-e2e-regression.json").write_text(json.dumps(regression, indent=2) + "\n")
obs_path = research / "poki-live-observations.json"
raw_path = reverse / "outputs/levels.json"
spec_path = reverse / "outputs/level-spec.md"
obs, raw = json.loads(obs_path.read_text()), json.loads(raw_path.read_text())
spec = spec_path.read_text()
old_errors = [
    "旧稿只有宽弹板跨坑，漏掉两层出生区、踩弹簧后冒刺与末弹簧顶刺陷阱。",
    "旧稿三个槽都有普通弹板，漏掉第二槽空、第三槽扩刺和回弹到升高弹簧。",
    "旧稿用三块固定踏点代替单块移动弹簧，且未实现横线继续右行、基座中途左退。",
    "旧稿只有一次高跳到门，漏掉出生弹簧左退、三阶上升及最高阶新弹簧和顶刺。",
    "旧稿是两块宽板接门台，漏掉四块窄弹簧整组右、左、右、右错位和稳定后换落点。",
]
source["levels"][0]["room"].update(
    revealed_floor_spikes=[[282, 420, 72, 12], [498, 420, 72, 12]],
    revealed_ceiling_spikes=[678, 252, 108, 12])
source["levels"][2]["room"]["bar_base_separation"] = {
    "basis": "poki-spring-separation-measurements.json",
    "observed_bar_final_left": 705, "observed_base_final_visible_span": [211, 230],
    "runtime_detach_x_480_and_base_target_194": "reconstructed, exact trigger uncalibrated"}
for n, d in enumerate(source["levels"]):
    ident = d["id"]
    assert d["original_success_observed"]
    evidence = ["poki-live/seventh-door-raw/" + e for e in d["evidence"]]
    for phase in ["start", "end"]:
        name = ident + "-replica-" + phase + ".png"
        shutil.copyfile("/tmp/poki-replica-springs-" + ident + "-" + phase + ".png", research / "poki-live" / name)
        evidence.append("poki-live/" + name)
    if n == 0:
        for phase in ["before-last", "door"]:
            name = ident + "-replica-native-" + phase + ".png"
            shutil.copyfile("/tmp/poki-replica-springs-native-" + phase + ".png", research / "poki-live" / name)
            evidence.append("poki-live/" + name)
    assert all((research / e).is_file() for e in evidence)
    d.update(replica_rebuilt=True,
             parameter_status="relative airborne curvature compared to source; absolute physics, compression, trigger windows and collision not calibrated")
    record = dict(d, evidence=evidence, original_failure_observed=True, replica_browser_success=True,
                  old_replica_error=old_errors[n],
                  independent_comparison="原作可见像素和错误/正确路线；Pillow扫描横线与基座分离；两次弹簧腾空用X/Y曲线对照。",
                  conformity_status="独特机关、解法及失败分支重建并运行；精确参数与原作整套物理仍未验收，非完整1:1。")
    obs["levels"] = [r for r in obs["levels"] if r["id"] != ident] + [record]
    level = next(l for l in raw["levels"] if l["id"] == ident)
    level["source_version"] = "指定Poki构建" + source["build_id"] + "正常键盘和可见画面，未读取或修改原作引擎状态。"
    level["spec_status"] = "poki_live_mechanic_and_solution"
    level["layout"].update(coordinate_system="960x540归一化可见画面取整，非原引擎碰撞数据。",
                           spawn=d["spawn"], door=d["door"], geometry=d["room"], relative_description=d["name"])
    level["mechanics"] = [{"description": d["mechanic"], "basis": "指定Poki实玩连续画面",
                          "trigger": None, "timing": None}]
    level["solution_steps"] = [d["solution"]]
    level["win_condition"] = "原作门内动画及后继小关；第七门末关另有完成地图。"
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
    level["evidence"].append(dict(source_id="POKI-LIVE", url=source["target_url"],
        kind="browser_keyboard_and_pixels", retrieved_at="2026-11-24", build_id=source["build_id"],
        screenshots=["research/" + e for e in evidence], original_success_observed=True))
    level["unverified"] = ["绝对物理、弹簧压缩/弹起公式、触发范围与碰撞边界仍未标定",
                           "第三关基座脱离的精确时机、第五关整组位移触发仍是调校值",
                           "音效、过门死亡重开时序、隐藏钥匙路线及手机真机尚未逐项对照"]
    level["ready_for_1_to_1"] = False
    text = f"#### {ident}：{d['name']}\n\n指定基准：[Poki Level Devil]({source['target_url']})，构建`{source['build_id']}`。\n\n"
    text += "**可见布局**：" + json.dumps(d["room"], ensure_ascii=False) + "。\n\n"
    text += f"**原作机关**：{d['mechanic']}\n\n**实玩解法**：{d['solution']}\n\n**失败观察**：{d['failure']}\n\n"
    text += "**证据**：" + "、".join(f"[记录{i+1}](../research/{e})" for i, e in enumerate(evidence)) + "。\n\n"
    text += "**重建与边界**：" + old_errors[n] + " 五关可见浏览器、原生键盘抽查和九条失败路线通过；参数未完成标定，`ready_for_1_to_1=false`。\n\n"
    spec, count = re.subn(r"(?ms)^#### " + re.escape(ident) + r"：.*?(?=^#{1,4} |\Z)", lambda _: text, spec, count=1)
    assert count == 1
obs["active_audit"] = dict(id="1-8-1", original_success_observed=False, replica_rebuilt=False,
    next="继续第八门传送及所有剩余主线；逐关替换近似模板，补精确参数、第六门失败边界与手机实测。")
obs["remaining_work"][0] = obs["active_audit"]["next"]
obs["replica_verification"].update(
    springs_browser="../../only-one-door-replica/tests/poki-springs-browser.json",
    springs_native="../../only-one-door-replica/tests/poki-springs-native.json",
    springs_fidelity="../../only-one-door-replica/tests/poki-springs-fidelity-final.log",
    springs_regression="../../only-one-door-replica/tests/poki-springs-e2e-regression.json")
source["next"] = obs["active_audit"]["next"]
note = "2026-11-24：第七门五关重建冒刺弹簧、空槽/回弹、横线与基座分离、左退出生弹簧、末顶刺及整组错位；35关具原作过门和复刻浏览器证据，精确1:1仍未验收。"
if note not in raw["meta"]["revision_notes"]:
    raw["meta"]["revision_notes"].append(note)
for path, value in [(source_path, source), (obs_path, obs), (raw_path, raw)]:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
spec_path.write_text(spec)
baseline_path = reverse / "outputs/poki-baseline.md"
baseline = baseline_path.read_text()
rows = "\n".join(f"| {d['id']} | {d['mechanic']} | {old_errors[n]} | 原作及复刻过门，失败分支通过；精确参数待标定 |"
                 for n, d in enumerate(source["levels"]))
if "| 1-7-1 |" not in baseline:
    baseline = baseline.replace("\n原作截图见", "\n" + rows + "\n\n原作截图见", 1)
baseline = baseline.replace("当前三十小关已实玩过门。", "当前三十五小关已实玩过门。")
baseline = baseline.replace("下一步继续第七门及剩余主线", "下一步继续第八门及剩余主线")
if "第七门本轮" not in baseline:
    baseline += "\n第七门本轮五关完成两轮核验。第一轮的通关检查未捕获弹簧腾空过慢和整组位移过慢，错误路线检查发现盲走也能躲过顶刺、踩到第一块错位弹簧；按[两段原作腾空轨迹](../research/poki-spring-flight-comparison.json)与[基座/横线像素分离](../research/poki-spring-separation-measurements.json)修正。最终[五关可见浏览器](../../only-one-door-replica/tests/poki-springs-browser.json)、[原生键盘过门](../../only-one-door-replica/tests/poki-springs-native.json)、[九条错误路线](../../only-one-door-replica/tests/poki-springs-fidelity-final.log)、[222条路线](../../only-one-door-replica/tests/poki-springs-routes-final.log)与[20项浏览器回归](../../only-one-door-replica/tests/poki-springs-e2e-regression.json)通过。原生检查记录浏览器失焦清键，并仅在观察到丢键后重新发原生键；运行时`step`未包装。第七门速度360、重力7000、起跳800、弹起1440、压缩0.04、基座脱离480和整组位移速度360仍是重建值，不能当作原引擎公式。当前是桌面浏览器实跑，手机真机、声音、秘密钥匙和精确死亡时序仍未完成。\n"
baseline_path.write_text(baseline)
# The selected post-completion door was the eighth door, not a replay of Springs.
next_dir = research / "poki-live/eighth-door-raw"
next_dir.mkdir(exist_ok=True)
shutil.copyfile("/tmp/poki7-calibration-final.png", next_dir / "poki8-1-spawn.png")
shutil.copyfile(research / "poki-spring-calibration-first.json", next_dir / "poki8-1-entry-frames.json")
(next_dir / "entry-note.json").write_text(json.dumps({
    "correction": "The calibration attempt pressed Space from the completed map and entered door eight; it was not a spring trajectory experiment.",
    "original_success_observed": False,
    "spawn": {"x": 43, "y": 223}, "next": "Observe the first portal and verify success/failure through normal keyboard and visible pixels."
}, ensure_ascii=False, indent=2) + "\n")
print("Merged five spring levels; 35 source exits matched; 1:1 flags remain false; next original page is eighth door stage one.")
