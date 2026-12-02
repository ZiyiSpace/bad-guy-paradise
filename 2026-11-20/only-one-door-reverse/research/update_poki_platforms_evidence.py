"""Merge frozen sixth-door observations with current replica verification."""
import json
import re
import shutil
from pathlib import Path

reverse = Path(__file__).resolve().parents[1]
replica = reverse.parent / "only-one-door-replica"
research = reverse / "research"
source_path = research / "poki-platform-observations.json"
source = json.loads(source_path.read_text())
browser = json.loads((replica / "tests/poki-platforms-browser.json").read_text())
native = json.loads((replica / "tests/poki-platforms-native.json").read_text())
assert len(browser["results"]) == 5 and all(r["end"] == "won" and r["completed"] for r in browser["results"])
assert native["result"]["status"] == "won" and not native["carried"]["wrappedStep"]
assert (replica / "tests/poki-platforms-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
assert "1-6-1..5" in (replica / "tests/poki-platforms-fidelity-final.log").read_text()
regression = json.loads((replica / "tests/poki-platforms-e2e.log").read_text())
assert all(r["ok"] for r in regression["results"]) and not regression["errors"]
(replica / "tests/poki-platforms-e2e-regression.json").write_text(json.dumps(regression, indent=2) + "\n")

obs_path = research / "poki-live-observations.json"
obs = json.loads(obs_path.read_text())
raw_path = reverse / "outputs/levels.json"
raw = json.loads(raw_path.read_text())
spec_path = reverse / "outputs/level-spec.md"
spec = spec_path.read_text()
old_errors = [
    "旧稿是自动往返的普通平台；实际需要先走上薄舌，松键后继续载人直到右台。",
    "旧稿用上下升降台代替了整列向左载人、折返向右与逐渐缩窄。",
    "旧稿只有升降台与固定小台，漏掉左右轮流横移叠台、侧面挤落与末层整塔下沉。",
    "旧稿只有三块宽台上下微移；实际五块窄台先消失、再依次重现，身后台再消失。",
    "旧稿是普通六级固定阶梯；实际倒数第二台升至门高，末台下沉，常规续跳失败。"
]
for n, d in enumerate(source["levels"]):
    ident = d["id"]
    assert d["original_success_observed"]
    evidence = ["poki-live/sixth-door-raw/" + e for e in d["evidence"]]
    for phase in ["start", "end"]:
        name = ident + "-replica-" + phase + ".png"
        shutil.copyfile("/tmp/poki-replica-platforms-" + ident + "-" + phase + ".png", research / "poki-live" / name)
        evidence.append("poki-live/" + name)
    if n == 0:
        for phase in ["carried", "door"]:
            name = ident + "-replica-native-" + phase + ".png"
            shutil.copyfile("/tmp/poki-replica-platforms-native-" + phase + ".png", research / "poki-live" / name)
            evidence.append("poki-live/" + name)
    assert all((research / e).is_file() for e in evidence)
    d["replica_rebuilt"] = True
    record = dict(d, original_failure_observed=True, replica_browser_success=True, evidence=evidence,
                  old_replica_error=old_errors[n],
                  independent_comparison="指定Poki实玩失败、平台连续位移与过门后继；第四关不据旧攻略增加未观察到的末台二次消失。",
                  conformity_status="独特机关与解法已重建并运行；精确速度、触发窗口、原作物理尚未标定，非完整1:1验收。")
    obs["levels"] = [r for r in obs["levels"] if r["id"] != ident] + [record]
    level = next(l for l in raw["levels"] if l["id"] == ident)
    level["source_version"] = "指定Poki构建" + source["build_id"] + "正常键盘与可见像素，未修改原作运行时。"
    level["spec_status"] = "poki_live_mechanic_and_solution"
    level["layout"].update(coordinate_system="960x540归一化可见画面取整，非原引擎碰撞数据。",
                           spawn=d["spawn"], door=d["door"], geometry=d["room"], relative_description=d["name"])
    level["mechanics"] = [{"description": d["mechanic"], "basis": "指定Poki实玩连续画面", "trigger": None, "timing": None}]
    level["solution_steps"] = [d["solution"]]
    level["win_condition"] = "原作实际门内动画及后继小关；第六门末关另有完成地图。"
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
    level["evidence"].append(dict(source_id="POKI-LIVE", url=source["target_url"], kind="browser_keyboard_and_pixels",
                                  retrieved_at="2026-11-24", build_id=source["build_id"],
                                  screenshots=["research/" + e for e in evidence], original_success_observed=True))
    level["unverified"] = ["精确物理、机关速度和触发范围未标定；当前值为复刻引擎调校参数",
                           "第一关前端失败边界与第四关完整重现时序仍须进一步对照",
                           "音效、死亡重开时序及秘密钥匙路线未逐项还原"]
    level["ready_for_1_to_1"] = False
    text = f"#### {ident}：{d['name']}\n\n指定基准：[Poki Level Devil]({source['target_url']})，构建`{source['build_id']}`。\n\n"
    text += "**可见布局**：" + json.dumps(d["room"], ensure_ascii=False) + "。\n\n"
    text += f"**原作机关**：{d['mechanic']}\n\n**实玩解法**：{d['solution']}\n\n**失败观察**：{d['failure']}\n\n"
    if d.get("version_correction"):
        text += "**版本对照**：" + d["version_correction"] + "\n\n"
    text += "**证据**：" + "、".join(f"[画面或记录{i+1}](../research/{e})" for i, e in enumerate(evidence)) + "。\n\n"
    text += "**修订与边界**：" + old_errors[n] + " 五关复刻可见浏览器、全量路线与反例通过；参数尚未标定，`ready_for_1_to_1=false`。\n\n"
    spec, count = re.subn(r"(?ms)^#### " + re.escape(ident) + r"：.*?(?=^#{1,4} |\Z)", lambda _: text, spec, count=1)
    assert count == 1
obs["active_audit"] = dict(id="1-7-1", original_success_observed=False, replica_rebuilt=False,
                         next="继续第七门及所有剩余主线；逐关替换近似模板，并补精确参数对照。")
obs["remaining_work"][0] = obs["active_audit"]["next"]
obs["replica_verification"].update(platforms_browser="../../only-one-door-replica/tests/poki-platforms-browser.json",
                                   platforms_native="../../only-one-door-replica/tests/poki-platforms-native.json",
                                   platforms_fidelity="../../only-one-door-replica/tests/poki-platforms-fidelity-final.log",
                                   platforms_regression="../../only-one-door-replica/tests/poki-platforms-e2e-regression.json")
source["next"] = obs["active_audit"]["next"]
note = "2026-11-24：第六门五关按指定Poki实玩重建载人、折返缩台、横移叠台挤压、逐台重现与升降阶梯；30关有原作过门和复刻浏览器证据，精确参数未标定。"
if note not in raw["meta"]["revision_notes"]:
    raw["meta"]["revision_notes"].append(note)
for path, value in [(obs_path, obs), (raw_path, raw), (source_path, source)]:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
spec_path.write_text(spec)
baseline_path = reverse / "outputs/poki-baseline.md"
baseline = baseline_path.read_text()
rows = "\n".join(f"| {d['id']} | {d['mechanic']} | {old_errors[n]} | 原作过门、复刻浏览器及反例通过；精确参数待标定 |"
                 for n, d in enumerate(source["levels"]))
if "| 1-6-1 |" not in baseline:
    baseline = baseline.replace("\n原作截图见", "\n" + rows + "\n\n原作截图见", 1)
baseline = baseline.replace("当前二十五小关已实玩过门。", "当前三十小关已实玩过门。")
baseline = baseline.replace("下一步继续第六门及剩余主线。", "下一步继续第七门及剩余主线，并持续参数标定。")
if "第六门本轮" not in baseline:
    baseline += "\n第六门本轮已重建五关并完成两轮核验。第一轮修正叠台起跳与空中越门路线；新增宽度动作命名为`platformResize`，避免覆盖既有角色`resize`。第二轮[五关可见浏览器](../../only-one-door-replica/tests/poki-platforms-browser.json)、[原生载人及过门](../../only-one-door-replica/tests/poki-platforms-native.json)、[失败分支](../../only-one-door-replica/tests/poki-platforms-fidelity-final.log)和[222条路线](../../only-one-door-replica/tests/poki-platforms-routes-final.log)通过。[20项浏览器回归](../../only-one-door-replica/tests/poki-platforms-e2e-regression.json)均`ok`且`errors=[]`；这是桌面浏览器与合成触屏通路，不是手机真机验证。循环载台速度120、折返距离468、缩窄延迟0.65、叠台速度300及地板升降仍是调校值。第一关前端失败原因和第四关完整重现时序尚待补查，不按旧攻略增加未看到的末台第二次消失。第六门末关控制器曾把门动画人物消失误报失败，保留原始日志；随后完成地图确认过门。\n"
baseline_path.write_text(baseline)
print("Merged five frozen source observations, visible replica passes, native carrier evidence and regression; 1:1 flags remain false.")
