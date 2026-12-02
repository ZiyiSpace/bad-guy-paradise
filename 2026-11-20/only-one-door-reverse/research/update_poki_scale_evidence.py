"""Merge actual scale checks while preserving original parameter uncertainties."""
import json
import re
from collections import Counter
from pathlib import Path

reverse = Path(__file__).resolve().parents[1]
research = reverse / "research"
replica = reverse.parent / "only-one-door-replica"
source = json.loads((research / "poki-scale-observations.json").read_text())
browser = json.loads((replica / "tests/poki-scale-browser.json").read_text())
native = json.loads((replica / "tests/poki-scale-native.json").read_text())
fidelity = json.loads((replica / "tests/poki-scale-fidelity-final.log").read_text())
regression = json.loads((replica / "tests/poki-scale-e2e.log").read_text())
comparison = json.loads((research / "poki-scale-initial-comparison.json").read_text())
assert len(browser["results"]) == 5 and all(r["end"] == "won" and r["completed"] for r in browser["results"])
assert native["result"]["status"] == "won" and not native["result"]["wrappedStep"]
assert len(fidelity["sourceFailures"]) == 7 and len(fidelity["results"]) == 5
assert fidelity["results"][1]["buttons"] == ["grow-left","tiny-ceiling","grow-right","restore-middle"]
assert all(b["seen"] == f["buttons"] for b,f in zip(browser["results"],fidelity["results"]))
assert len(regression["results"]) == 20 and all(r["ok"] for r in regression["results"]) and not regression["errors"]
assert (replica / "tests/poki-scale-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
assert len(comparison["results"]) == 5
(replica / "tests/poki-scale-e2e-regression.json").write_text(json.dumps(regression,indent=2)+"\n")
obs_path,raw_path,spec_path = research / "poki-live-observations.json", reverse / "outputs/levels.json", reverse / "outputs/level-spec.md"
obs,raw,spec = json.loads(obs_path.read_text()),json.loads(raw_path.read_text()),spec_path.read_text()
errors = [
    "旧稿仅踩板变矮向右走，漏掉两次抢时间拉长、碰顶缩矮及真实低顶/悬柱。",
    "旧稿只有矮洞和普通坑，漏掉整体放大、顶按钮、极小尺寸、地面改写与右放大后回踩。",
    "旧稿普通矮洞踏点，漏掉侧刺窄井、回程开坑、加宽与三根需跳输入的弹跳横线。",
    "旧稿直线向右，门和阶梯方向错误，漏掉两次加宽、向左跳回长台及身后长刺。",
    "旧稿移门和两块地板，漏掉小井、中左右三个顶按钮、侧刺与上井弹回。"
]
gaps = [
    "精确碰撞宽高、首次/末次拉长持续时间及锚点、刺判定边缘未标定。",
    "正确前缀后右放大失败尚无完整实玩；缩放上限、极小角色碰撞和按键跳过按钮分支未标定。",
    "右墙未使用按钮效果未观测；本地末横线多一次校正跳、右脚收缩锚点仍是假设，需要与原作连续输入对齐。",
    "315/566可见宽度来自原画面，本地跑动脚部支撑1.8倍是假设；精确碰撞、宽度变化和铺刺时序未标定。",
    "中/左按钮的目标宽高、下井/上井接触边界、收缩锚点及最终弹跳参数未标定。"
]
for n,d in enumerate(source["stages"]):
    ident = d["id"]
    assert d["original_solution_verified"]
    evidence = list(d["evidence"])
    if n == 4: evidence.append("poki-live/tenth-door-raw/poki10-1-entry-final.png")
    evidence += [f"../../only-one-door-replica/tests/{ident}-scale-{p}.png" for p in ("start","end")]
    assert all((research/e).is_file() for e in evidence)
    d.update(local_reconstruction_verified=True, ready_for_1_to_1=False)
    record = dict(d, name=d["mechanic"], spawn=d["geometry"]["spawn_visible"], door=d["geometry"]["door"],
        solution=d["solution"], original_success_observed=True,
        original_failure_observed=True, replica_rebuilt=True, replica_browser_success=True,
        evidence=evidence, old_replica_error=errors[n], gap=gaps[n],
        independent_comparison="冻结原作成功/失败连续画面、Pillow初始实体色遮罩、当前五关可见浏览器与第四关未包装运行时原生键盘。",
        conformity_status="独特机制和解法重建并运行；碰撞/时序等未精标，第三关输入路线仍有差异，不能称1:1。")
    obs["levels"] = [r for r in obs["levels"] if r["id"] != ident] + [record]
    level = next(l for l in raw["levels"] if l["id"] == ident)
    level.update(spec_status="poki_live_mechanic_and_solution",
        source_version="指定Poki构建"+source["build"]+"正常键盘与可见Canvas；未读取或修改原引擎。",
        ready_for_1_to_1=False)
    level["layout"].update(coordinate_system="960x540可见画面测量，非原引擎碰撞边界。",
        spawn=d["geometry"]["spawn_visible"],door=d["geometry"]["door"],geometry=d["geometry"],
        relative_description=d["mechanic"])
    level["mechanics"] = [dict(description=d["mechanic"],basis="指定Poki连续实玩和冻结可见画面",trigger=None,timing=None)]
    level["solution_steps"] = [d["solution"]]
    level["fail_conditions"] = [d["failure"]]
    level["win_condition"] = "原作过门及后继关画面；第九门末关后已见第十门第一关。"
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
    level["evidence"].append(dict(source_id="POKI-LIVE",url=source["url"],kind="browser_keyboard_and_pixels",
        retrieved_at=source["observed_at"],build_id=source["build"],original_success_observed=True,
        screenshots=["research/"+e for e in evidence]))
    level["unverified"] = [gaps[n],"精确物理、动画、音效、按钮碰撞与手机真机尚未逐项核对。"]
    text = f"#### {ident}：{d['mechanic']}\n\n指定基准：[Poki Level Devil]({source['url']})，构建`{source['build']}`。\n\n"
    text += "**可见布局**：`"+json.dumps(d["geometry"],ensure_ascii=False)+"`。\n\n"
    text += f"**原作解法**：{d['solution']}\n\n**失败/边界**：{d['failure']}\n\n**旧稿问题**：{errors[n]}\n\n"
    text += "**证据**："+"、".join(f"[记录{i+1}](../research/{e})" for i,e in enumerate(evidence))+"。\n\n"
    text += f"**当前状态**：五关可见浏览器过门且按钮顺序核对、第四关原生键盘过门、七条来源失败/输入检查通过；{gaps[n]} 手机真机未验收，`ready_for_1_to_1=false`。\n\n"
    spec,count = re.subn(r"(?ms)^#### "+re.escape(ident)+r"：.*?(?=^#{1,4} |\Z)",lambda _:text,spec,count=1)
    assert count == 1
source["status"] = "Five local scale stages rebuilt and visibly played with every source solution button; native fourth-stage sample and seven failure/input checks passed; exact parity remains unverified."
source["remaining"][0] = "Calibrate size targets/durations/anchors, collision margins, wide foot support, spring inputs and spike timing against original traces."
source["current_browser_state"] = "Original taskSpace6 p1 tenth-door stage one; local p5 ninth-door stage five."
source["raw_label_corrections"].append("Pillow initial comparison found the second-stage upper-left wall30..66 y72..180 missing from the first measured layout; added after rechecking frozen pixels.")
obs["active_audit"] = dict(id="1-10-1",original_success_observed=False,replica_rebuilt=False,
    next="继续第十门与全部指定Poki主线，清点真实总数；补第六/八/九门未观测边界、精确参数和手机实测。")
obs["remaining_work"][0] = obs["active_audit"]["next"]
obs["replica_verification"].update(
    scale_browser="../../only-one-door-replica/tests/poki-scale-browser.json",
    scale_native="../../only-one-door-replica/tests/poki-scale-native.json",
    scale_fidelity="../../only-one-door-replica/tests/poki-scale-fidelity-final.log",
    scale_regression="../../only-one-door-replica/tests/poki-scale-e2e-regression.json")
note = "2026-11-24：第九门五关重做独立宽高渐变、方向按钮、窄井回坑、需跳横线、宽体回桥与中左右顶按钮；45关有原作和复刻浏览器过门，精确1:1仍未验收。"
if note not in raw["meta"]["revision_notes"]: raw["meta"]["revision_notes"].append(note)
raw["meta"]["counts_by_status"] = dict(Counter(l["spec_status"] for l in raw["levels"]))
for path,value in [(research/"poki-scale-observations.json",source),(obs_path,obs),(raw_path,raw)]:
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n")
spec_path.write_text(spec)
baseline_path = reverse / "outputs/poki-baseline.md"
baseline = baseline_path.read_text().replace("当前四十小关已实玩过门。","当前四十五小关已实玩过门。")
baseline = re.sub(r"(?m)^\| 1-9-[1-5] \|.*\n","",baseline)
rows = "\n".join(f"| {d['id']} | {d['mechanic']} | {errors[n]} | 原作与复刻过门；精确参数仍待标定 |" for n,d in enumerate(source["stages"]))
baseline = baseline.replace("\n原作截图见","\n"+rows+"\n\n原作截图见",1)
if "第九门两轮核验：" not in baseline:
    baseline += "\n第九门两轮核验：首轮连续尺寸/来源失败检查与222条路线对照，拒绝第二关跳过右放大和回踩的通关。改为完整按钮顺序后，第二轮五关可见浏览器、第四关未包装运行时原生键盘、七条失败/输入检查通过。Pillow初始实体色遮罩发现并修正第二关左上缺墙；不是碰撞或1:1评分。第三关多一次校正跳及右脚收缩锚点、第四关1.8倍跑动支撑仍为未标定实现假设。原作现第十门第一关，全主线、总数和手机真机尚未验收。\n"
baseline_path.write_text(baseline)
print("Merged five scale stages; 45 source/local wins; all exact parity flags remain false.")
