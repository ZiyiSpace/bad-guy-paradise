"""Merge the first observed door stage without reverting a later verified stage."""
import json
import re
from collections import Counter
from pathlib import Path

reverse = Path(__file__).resolve().parents[1]
research = reverse / "research"
replica = reverse.parent / "only-one-door-replica"
wiki = reverse.parents[1] / "code-wiki"
source = json.loads((research / "poki-door-observations.json").read_text())
if any(s.get("original_solution_verified") for s in source["stages"][1:]):
    print("First-stage merge skipped: a later door stage is already verified.")
    raise SystemExit(0)
d = source["stages"][0]
browser = json.loads((replica / "tests/poki-doors-browser.json").read_text())["result"]
fidelity = json.loads((replica / "tests/poki-doors-fidelity-first.log").read_text())
assert d["original_solution_verified"]
assert browser["end"] == "won" and browser["completed"] and browser["events"] == [0, 1, 2, 3]
assert fidelity["sourceFailures"] == ["straight-chase", "only-first-jump"]
assert (replica / "tests/poki-doors-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
evidence = d["evidence"] + [
    "../../only-one-door-replica/tests/poki-doors-browser.json",
    "../../only-one-door-replica/tests/1-10-1-door-end.png",
    "../../only-one-door-replica/tests/poki-doors-fidelity-first.log",
]
assert all((research / e).is_file() for e in evidence)
error = "旧稿右起点追左移门、整屏地面和三组常驻刺；漏掉两次向右逃门、旧门口出刺、短暂消失后回左及回程追刺。"
gap = "第二次逃门终点678、触发402/510/606/420、移动速度与消失0.25秒及565/4000物理均是调校值，需原作补测；手机真机未验收。"
obs_path = research / "poki-live-observations.json"
obs = json.loads(obs_path.read_text())
record = dict(d, name=d["mechanic"], spawn=d["geometry"]["spawn_visible"], door=d["geometry"]["door"],
    solution=d["solution"], original_success_observed=True, original_failure_observed=True,
    replica_rebuilt=True, replica_browser_success=True, evidence=evidence,
    old_replica_error=error, gap=gap, local_reconstruction_verified=True,
    independent_comparison="指定原作连续成功与两条失败、本地四事件路径、当前可见浏览器与222条路线。",
    conformity_status="机制和解法已重建并运行；参数与精确1:1仍未验收。")
obs["levels"] = [r for r in obs["levels"] if r["id"] != d["id"]] + [record]
obs["active_audit"] = dict(id="1-10-2", original_success_observed=False, replica_rebuilt=False,
    next="完成第二关最后一扇门与真门回程的实玩，再继续第十门其余小关和全部指定Poki主线。保留六/八/九门缺失分支及参数、手机验收。")
obs["remaining_work"][0] = obs["active_audit"]["next"]
obs["replica_verification"].update(
    doors_first_browser="../../only-one-door-replica/tests/poki-doors-browser.json",
    doors_first_fidelity="../../only-one-door-replica/tests/poki-doors-fidelity-first.log",
    doors_routes="../../only-one-door-replica/tests/poki-doors-routes-final.log")
raw_path = reverse / "outputs/levels.json"
raw = json.loads(raw_path.read_text())
level = next(l for l in raw["levels"] if l["id"] == d["id"])
level.update(spec_status="poki_live_mechanic_and_solution",
    source_version="指定Poki构建" + source["build"] + "正常键盘与可见Canvas；未读取或修改原引擎。",
    ready_for_1_to_1=False)
level["layout"].update(coordinate_system="960x540可见画面测量，非原引擎碰撞边界。",
    spawn=d["geometry"]["spawn_visible"], door=d["geometry"]["door"],
    geometry=d["geometry"], relative_description=d["mechanic"])
level["mechanics"] = [dict(description=d["mechanic"], basis="指定Poki连续实玩", trigger=None, timing=None)]
level["solution_steps"] = [d["solution"]]
level["fail_conditions"] = [d["failure"]]
level["win_condition"] = d["successor_verified"]
level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
level["evidence"].append(dict(source_id="POKI-LIVE", url=source["url"], kind="browser_keyboard_and_pixels",
    retrieved_at=source["observed_at"], build_id=source["build"], original_success_observed=True,
    screenshots=["research/" + e for e in evidence]))
level["unverified"] = d["unverified"] + [gap]
note = "2026-11-24：第十门第一关重建两次逃门、旧门口出刺、回左和回程追刺；累计46关原作及本地过门。第二关最后一扇门与回程仍未确认，全部精确1:1标记保持false。"
if note not in raw["meta"]["revision_notes"]:
    raw["meta"]["revision_notes"].append(note)
raw["meta"]["counts_by_status"] = dict(Counter(l["spec_status"] for l in raw["levels"]))
spec_path = reverse / "outputs/level-spec.md"
text = f"#### {d['id']}：{d['mechanic']}\n\n指定基准：[Poki]({source['url']})，构建`{source['build']}`。\n\n"
text += "**可见布局**：`" + json.dumps(d["geometry"], ensure_ascii=False) + "`。\n\n"
text += f"**原作解法**：{d['solution']}\n\n**失败**：{d['failure']}\n\n**旧稿问题**：{error}\n\n"
text += "**证据**：" + "、".join(f"[记录{i+1}](../research/{e})" for i, e in enumerate(evidence)) + "。\n\n"
text += f"**当前状态**：原作进门与第二关后继、本地可见浏览器四个事件、两条错误路线、222条路线均核对。{gap} `ready_for_1_to_1=false`。\n\n"
spec, count = re.subn(r"(?ms)^#### 1-10-1：.*?(?=^#{1,4} |\Z)", lambda _: text, spec_path.read_text(), count=1)
assert count == 1
for path, value in [(obs_path, obs), (raw_path, raw)]:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
spec_path.write_text(spec)
baseline_path = reverse / "outputs/poki-baseline.md"
baseline = baseline_path.read_text().replace("当前四十五小关已实玩过门。", "当前四十六小关已实玩过门。")
baseline = re.sub(r"(?m)^\| 1-10-1 \|.*\n", "", baseline)
row = f"| 1-10-1 | {d['mechanic']} | {error} | 原作及复刻过门；参数仍需标定 |\n"
baseline = baseline.replace("\n原作截图见", "\n" + row + "\n原作截图见", 1)
if "第十门第一关更新：" not in baseline:
    baseline += "\n第十门第一关更新：两次逃门、旧门口出刺、消失后回左与回程追刺已重建。原作后继确认第二关，本地四事件可见浏览器、两条失败和222条路线通过。第二关已观察门顶逐个出现、最左端后右侧真门，但最后可存活解法未确认；死亡后假门消失不能当作机关独立消失。首帧跳键未生效与长采样残键等无效尝试保留，未用其否定玩法。原作仍第二关；全主线和精确1:1未完成。\n"
baseline_path.write_text(baseline)

def change(name, old, new):
    path = wiki / name
    value = path.read_text()
    assert old in value or new in value, (name, old)
    path.write_text(value.replace(old, new))

change("README.md", "已更新到2026-11-24第九门重建：45关带指定Poki构建的`reference`。",
    "已更新到2026-11-24第十门第一关重建：46关带指定Poki构建的`reference`。")
change("02-runtime.md", "当前Poki前四十五小关的参数为调校值",
    "当前Poki前四十六小关的参数为调校值")
change("03-level-data.md", "45个带指定Poki构建的`reference`。第一章前九道门显式设置`chapter: 1`；其余35个对象未设置`chapter`",
    "46个带指定Poki构建的`reference`。第一章前九道门和第十门第一关显式设置`chapter: 1`；其余34个对象未设置`chapter`")
change("03-level-data.md", "187个带`spec`", "188个带`spec`")
change("03-level-data.md", "其余34个对象未设置`chapter`，末尾不会自动补`spec`",
    "其余34个对象未设置`chapter`；末尾只为有`chapter`的对象补缺失`spec`，不会补这34项")
change("05-research-and-release.md", "原作现位于第十门第一关。",
    "该轮结束时原作位于第十门第一关；最新第一关已过门，原作现为第二关。")
paragraphs = {
    "README.md": "第十门第一关另已替换两次逃门、旧门口地刺、回左与回程追刺，来源与本地四事件运行见[门关观察](../2026-11-20/only-one-door-reverse/research/poki-door-observations.json)。第二关及后续仍在实玩，未完成全主线。",
    "01-architecture.md": "第十门第一关沿用事件队列和门的运动/显隐接口，浏览器壳不含具体逃门逻辑。关卡内的两次逃门、延迟回左和回程追刺均在`levels.js`配置；[当前浏览器记录](../2026-11-20/only-one-door-replica/tests/poki-doors-browser.json)验证四事件及进门。",
    "02-runtime.md": "第十门第一关复用`doorMove/doorHide/doorShow`与`move`，回程事件用`afterEvent`避免开局向左误触发追刺；移动和显隐进入延迟队列。本地565跳速、4000重力和触发位置为调校值，未作为原作物理常量。",
    "03-level-data.md": "第十门第一关`1-10-1`替换旧三刺左跑模板，初始门462、首移570、随后消失并回210，两刺位于462/570，回程首刺追至246。第二次逃门终点678缺少原作停留画面，属于明确未验证字段；[来源观察](../2026-11-20/only-one-door-reverse/research/poki-door-observations.json)保留该限制。",
    "04-running-and-testing.md": "第十门第一关[可见浏览器](../2026-11-20/only-one-door-replica/tests/poki-doors-browser.json)记录四事件并过门；[两条来源失败与复位检查](../2026-11-20/only-one-door-replica/tests/poki-doors-fidelity-first.log)通过，[当前222条路线](../2026-11-20/only-one-door-replica/tests/poki-doors-routes-final.log)通过。运行`node tests/poki-doors-fidelity.js`和`ego-browser nodejs < tests/poki-doors-browser.mjs`复查。此轮没有新增手机或原生键盘过门结论。",
    "05-research-and-release.md": "第十门第一关已核对原作进门及第二关后继，累计46关；[门关观察](../2026-11-20/only-one-door-reverse/research/poki-door-observations.json)和`update_poki_doors_first_evidence.py`合并对应规范与清单。第二关只确认门顶踏点逐个出现及右侧真门，最后的存活路线仍未知；首帧起跳未生效和原生采样全黑已作为无效证据明确记录。原作仍在第二关，全部精确1:1标记为false。"
}
for name, paragraph in paragraphs.items():
    path = wiki / name
    value = path.read_text()
    if paragraph not in value:
        value += "\n" + paragraph + "\n"
    path.write_text(value)
print("Merged first door stage, 46 source/local wins; second stage remains incomplete.")
