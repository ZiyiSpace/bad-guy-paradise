"""Merge only the independently confirmed second door stage and current local checks."""
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

reverse = Path(__file__).resolve().parents[1]
root = reverse.parents[1]
research = reverse / "research"
replica = reverse.parent / "only-one-door-replica"
wiki = root / "code-wiki"
read = lambda p: json.loads(p.read_text())
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
source_path = research / "poki-door-observations.json"
source = read(source_path)
d = source["stages"][1]
assert d["original_solution_verified"]
successor = read(research / "poki-live/tenth-door-raw/poki10-2-successor-confirmation.json")
assert successor["state"] == "third-stage-confirmed"
assert successor["records"][-1]["progress"] == [True, True, True, False, False]
assert successor["records"][-1]["player"]["x"] == 474
assert read(research / "poki-live/tenth-door-raw/poki10-2-fast-return-win.json")["state"] == "failed"
browser = read(replica / "tests/poki-doors-second-browser.json")["result"]
first = read(replica / "tests/poki-doors-browser.json")["result"]
assert browser["end"] == "won" and browser["completed"] and browser["events"] == list(range(7))
assert first["end"] == "won" and first["events"] == list(range(4))
fidelity = read(replica / "tests/poki-doors-fidelity-second.log")
assert fidelity["status"] == "won" and "late-return-dies" in fidelity["checks"]
assert (replica / "tests/poki-doors-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
counts = json.loads(subprocess.check_output(["node", "-e",
    "const a=require('./outputs/js/levels'); console.log(JSON.stringify({count:a.length,"
    "reference:a.filter(x=>x.reference).length,spec:a.filter(x=>x.spec).length,"
    "missingChapter:a.filter(x=>!x.chapter).length,generated:a.filter(x=>x.generated).length}));"],
    cwd=replica, text=True))
assert counts == dict(count=222, reference=47, spec=189, missingChapter=33, generated=68)
evidence = list(dict.fromkeys(d["evidence"] + [
    "poki-live/tenth-door-raw/poki10-2-roof-reset-final.png",
    "../../only-one-door-replica/tests/poki-doors-second-browser.json",
    "../../only-one-door-replica/tests/1-10-2-door-end.png",
    "../../only-one-door-replica/tests/poki-doors-fidelity-second.log"]))
assert all((research / e).is_file() for e in evidence)
d["evidence"] = evidence
source["status"] = "First and second stages source wins and local reconstruction verified; third stage active."
write(source_path, source)
error = "旧稿在平地放三扇碰触即死假门，向右直接进门；没有长刺上的承载门顶、逐门显现、最左端触发出口与整排门下沉返程。"
gap = "门显现/末门精确触发范围、速度与碰撞仍需标定；本地下沉8和565/4000物理是调校值。全主线、手机真机及精确1:1未验收。"
obs_path = research / "poki-live-observations.json"
obs = read(obs_path)
record = dict(d, name=d["mechanic"], spawn=d["geometry"]["spawn_visible"],
    door=[786, 324, 36, 36], original_success_observed=True, original_failure_observed=True,
    replica_rebuilt=True, replica_browser_success=True, local_reconstruction_verified=True,
    old_replica_error=error, gap=gap, evidence=evidence,
    independent_comparison="原作完整返程与独立第三关画面；本地七事件过门、提前折返/长刺/久等分支、222条路线及当前配色截图。",
    conformity_status="机制和完整解法已重建并运行；参数与精确1:1仍未验收。")
obs["levels"] = [r for r in obs["levels"] if r["id"] != d["id"]] + [record]
next_work = "继续第十门第三至五关，再完成全部指定Poki主线；补六/八/九门缺失分支及参数、真总数与手机真机。"
obs["active_audit"] = dict(id="1-10-3", original_success_observed=False, replica_rebuilt=False, next=next_work)
obs["remaining_work"][0] = next_work
obs["replica_verification"].update(doors_second_browser="../../only-one-door-replica/tests/poki-doors-second-browser.json",
    doors_second_fidelity="../../only-one-door-replica/tests/poki-doors-fidelity-second.log")
obs["measurement"]["palette"]["limit"] = "前部关卡主色；不同门采用不同配色。第十门从当前可见画面测得粉房间/棕墙，不当作原素材常量。"
write(obs_path, obs)
raw_path = reverse / "outputs/levels.json"
raw = read(raw_path)
level = next(l for l in raw["levels"] if l["id"] == d["id"])
level.update(spec_status="poki_live_mechanic_and_solution",
    source_version="指定Poki构建" + source["build"] + "正常键盘与可见Canvas；未读取或修改原引擎。",
    objective="逐门跳到最左端触发出口，趁踏脚门下沉前折返回右侧。", ready_for_1_to_1=False)
level["layout"].update(coordinate_system="960x540可见画面测量，非原引擎碰撞边界。",
    spawn=d["geometry"]["spawn_visible"], door=[786, 324, 36, 36], geometry=d["geometry"],
    relative_description=d["mechanic"])
level["mechanics"] = [dict(description=d["mechanic"], basis="指定Poki连续实玩", trigger=None, timing=None)]
level["solution_steps"] = [d["solution"]]
level["fail_conditions"] = [d["failure"]]
level["win_condition"] = d["successor_verified"]
level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
level["evidence"].append(dict(source_id="POKI-LIVE", url=source["url"], kind="browser_keyboard_and_pixels",
    retrieved_at=source["observed_at"], build_id=source["build"], original_success_observed=True,
    screenshots=["research/" + e for e in evidence]))
level["unverified"] = d["unverified"] + [gap]
raw["meta"]["counts_by_status"] = dict(Counter(l["spec_status"] for l in raw["levels"]))
note = "2026-11-24：第十门第二关原作完整返程进门与独立第三关后继确认；本地重建七承载门顶、末门显出口及同步下沉，累计47关原作/本地过门。222条路线、失败分支、当前两关浏览器与配色核对通过；全部精确1:1保持false。"
if note not in raw["meta"]["revision_notes"]:
    raw["meta"]["revision_notes"].append(note)
write(raw_path, raw)
spec_path = reverse / "outputs/level-spec.md"
text = f"#### {d['id']}：{d['mechanic']}\n\n指定基准：[Poki]({source['url']})，构建`{source['build']}`。\n\n"
text += "**可见布局**：`" + json.dumps(d["geometry"], ensure_ascii=False) + "`。\n\n"
text += f"**原作解法**：{d['solution']}\n\n**失败**：{d['failure']}\n\n**旧稿问题**：{error}\n\n"
text += "**证据**：" + "、".join(f"[记录{i+1}](../research/{e})" for i, e in enumerate(evidence)) + "。\n\n"
text += f"**当前状态**：原作右侧开门与独立第三关后继、本地七事件过门及反例、222条路线均核对。原日志在进门动画把人物消失误标failed，保留原始记录并用后继纠正。{gap} `ready_for_1_to_1=false`。\n\n"
spec, count = re.subn(r"(?ms)^#### 1-10-2：.*?(?=^#{1,4} |\Z)", lambda _: text, spec_path.read_text(), count=1)
assert count == 1
spec_path.write_text(spec)
baseline_path = reverse / "outputs/poki-baseline.md"
baseline = baseline_path.read_text().replace("当前四十六小关已实玩过门。", "当前四十七小关已实玩过门。")
baseline = re.sub(r"(?m)^\| 1-10-2 \|.*\n", "", baseline)
baseline = baseline.replace("\n原作截图见",
    f"\n| 1-10-2 | {d['mechanic']} | {error} | 原作和本地过门；参数待标定 |\n\n原作截图见", 1)
baseline = baseline.replace("原作现第十门第一关", "该轮结束时原作位于第十门第一关")
baseline = baseline.replace("第二关已观察门顶逐个出现、最左端后右侧真门，但最后可存活解法未确认",
    "当时第二关只观察门顶逐个出现和右侧真门，存活解法随后已由完整返程与第三关后继补齐")
baseline = baseline.replace("原作仍第二关；", "当前原作已通过第二关，位于第三关；")
baseline = re.sub(r"(\|\n)\n(?=\|)", r"\1", baseline)
baseline_note = "第十门第二关更新：完整逐门去程、最左门触发右出口与整排门下沉、逐门返程及最后跃到安全地面均已实玩。原始返程日志在开门动画误标failed，独立第三关画面和三个黑进度格确认成功。本地七事件浏览器、三类失败/早折返检查及222条路线通过，已补灰色门顶及当前粉房间/棕墙配色。下沉速度8与触发/物理仍未精标，累计47关，全主线和手机未完成。"
if baseline_note not in baseline:
    baseline += "\n" + baseline_note + "\n"
baseline_path.write_text(baseline)

changes = {
    "README.md": [("第十门第一关重建：46关", "第十门前两关重建：47关"),
                  ("第二关及后续仍在实玩", "第二关已完成机制重建并过门，第三关及后续仍在实玩")],
    "02-runtime.md": [("前四十六小关", "前四十七小关")],
    "03-level-data.md": [("188个带`spec`、46个", "189个带`spec`、47个"),
                         ("第十门第一关显式", "第十门前两关显式"),
                         ("其余34个", "其余33个"), ("这34项", "这33项")],
    "05-research-and-release.md": [("原作现为第二关", "原作最新已通过第二关并进入第三关"),
        ("第二关只确认门顶踏点逐个出现及右侧真门，最后的存活路线仍未知",
         "当时第二关最后的存活路线仍未知，现已由完整返程和独立第三关后继确认"),
        ("原作仍在第二关", "原作现位于第三关")],
}
for name, pairs in changes.items():
    path = wiki / name
    value = path.read_text()
    for old, new in pairs:
        assert old in value or new in value, (name, old)
        value = value.replace(old, new)
    path.write_text(value)
notes = {
    "README.md": "第十门第二关新增七个可承载门顶；最左门打开右出口并让整排门下沉，玩家沿门顶及时折返。原作及本地均过门，累计47关；[当前来源与限制](../2026-11-20/only-one-door-reverse/research/poki-door-observations.json)。",
    "01-architecture.md": "第十门第二关的假门作为`platforms`中的`kind: 'door'`参与既有碰撞和载人逻辑；真出口仍由`door`负责。显现/下沉动作留在关卡事件中，参考渲染按门形绘制并裁掉埋入地面部分。",
    "02-runtime.md": "承载门复用平台的`solid/alive`、`groundId`、`dx/dy`和Y轴`move`。踩最左门触发同步下沉时，站立玩家随平台下降；久等会碰到地刺。没有新加假门杀人分支，本地下沉8为明确待标定值。",
    "03-level-data.md": "`1-10-2`显式使用第一章、右起点798/331、左长刺102..606、七个36宽门顶534到102，以及隐藏右出口786。逐门触发显示下一门，最左门触发`doorShow`和整排Y轴移动；完整去返路线必须经过末门事件。第十门两关补为当前粉色房间/棕色墙，灰门按房间地面裁切。",
    "04-running-and-testing.md": "第十门当前两关[第一关浏览器](../2026-11-20/only-one-door-replica/tests/poki-doors-browser.json)和[第二关浏览器](../2026-11-20/only-one-door-replica/tests/poki-doors-second-browser.json)均过门，分别核对4/7事件；第二关[分支检查](../2026-11-20/only-one-door-replica/tests/poki-doors-fidelity-second.log)覆盖早折返不显出口、长刺死亡、久等死亡和复位。[222条路线](../2026-11-20/only-one-door-replica/tests/poki-doors-routes-final.log)通过。运行`node tests/poki-doors-second-fidelity.js`与`ego-browser nodejs < tests/poki-doors-second-browser.mjs`，当前浏览器脚本复用TaskSpace11/p2并包装逻辑步观察DOM键盘；不是原生按键或手机验收。",
    "05-research-and-release.md": "第十门第二关[原作完整返程](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki10-2-fast-return-win.json)末尾原控制器误标failed，实际门内动画已打开；[独立后继](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki10-2-successor-confirmation-final.png)与无输入采样确认第三关及三个黑格。此修订保留原始失败标签，未改写日志。累计47关来源/本地过门，原作当前第三关；全部`ready_for_1_to_1=false`。"
}
for name, note in notes.items():
    path = wiki / name
    value = path.read_text()
    if note not in value:
        path.write_text(value + "\n" + note + "\n")
print(json.dumps(dict(merged=d["id"], source_and_local_wins=47, local_counts=counts,
    next="1-10-3", ready_for_1_to_1=False), ensure_ascii=False))
