"""Merge the measured maze, source fourth-stage successor, and current local checks."""
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

reverse = Path(__file__).resolve().parents[1]
root, research = reverse.parents[1], reverse / "research"
replica, wiki = reverse.parent / "only-one-door-replica", root / "code-wiki"
read = lambda p: json.loads(p.read_text())
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
raw_dir = research / "poki-live/tenth-door-raw"
successor = read(raw_dir / "poki10-3-after-face-confirmation.json")
assert successor["state"] == "fourth-stage-confirmed"
assert successor["records"][-1]["progress"] == [True, True, True, True, False]
assert successor["records"][-1]["player"]["x"] == 115
original = read(raw_dir / "poki10-3-complete-route.json")
assert original["state"] == "outcome-needs-visible-confirmation"
assert any(f["state"] == "jump-to-door" for f in original["records"])
browser = read(replica / "tests/poki-doors-third-browser.json")["result"]
assert browser["end"] == "won" and browser["completed"] and browser["events"] == [0, 1]
assert not browser["frames"][-1]["player"]["onGround"]
fidelity = read(replica / "tests/poki-doors-fidelity-third.log")
assert fidelity["status"] == "won" and len(fidelity["checks"]) == 6
assert (replica / "tests/poki-doors-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
counts = json.loads(subprocess.check_output(["node", "-e",
    "const a=require('./outputs/js/levels');console.log(JSON.stringify({count:a.length,"
    "reference:a.filter(x=>x.reference).length,spec:a.filter(x=>x.spec).length,"
    "missingChapter:a.filter(x=>!x.chapter).length,generated:a.filter(x=>x.generated).length}));"],
    cwd=replica, text=True))
assert counts == dict(count=222, reference=48, spec=190, missingChapter=32, generated=68)
evidence = [
    "poki-live/tenth-door-raw/poki10-3-resume-state.json",
    "poki-live/tenth-door-raw/poki10-3-maze-walk-a.json",
    "poki-live/tenth-door-raw/poki10-3-maze-walk-b.json",
    "poki-live/tenth-door-raw/poki10-3-maze-bottom.json",
    "poki-live/tenth-door-raw/poki10-3-maze-bottom-final.png",
    "poki-live/tenth-door-raw/poki10-3-complete-route.json",
    "poki-live/tenth-door-raw/poki10-3-complete-route-3-jump-to-door.png",
    "poki-live/tenth-door-raw/poki10-3-complete-route-final.png",
    "poki-live/tenth-door-raw/poki10-3-after-face-confirmation.json",
    "poki-live/tenth-door-raw/poki10-3-after-face-confirmation-final.png",
    "../../only-one-door-replica/tests/poki-doors-third-browser.json",
    "../../only-one-door-replica/tests/1-10-3-door-end.png",
    "../../only-one-door-replica/tests/poki-doors-fidelity-third.log"
]
assert all((research / e).is_file() for e in evidence)
mechanic = "上层连续四次蛇形折返，门从底部偏左缓慢移到右侧长刺上；下到最后一层后，追门路线中间另冒短刺。"
solution = "沿上层通道右、左、右、左折返下到底层，向右跨过462..498的突现短刺，再从长刺前起跳进入678处的门；独立后继确认第四关。"
failure = "底层不跳直接向右追门，会在462..498的突现短刺处死亡。"
error = "旧稿只有两段高低平地和底部附近逃门，没有四次蛇形折返、全程缓慢右移的门、底层突现短刺和长刺上的空中进门。"
gap = "门启动条件/速度40、短刺触发、碰撞/物理仍为本地调校；过门恶魔脸仅单次观察，尚未核实固定还是随机及持续时间。本地未重建该过渡。精确1:1和手机仍未验收。"
d = dict(id="1-10-3", mechanic=mechanic, geometry=dict(
    spawn_visible=[474, 43], ceiling=36, room_left=102, room_right=858,
    dividers=[[102, 72, 720, 36], [138, 144, 720, 36],
              [102, 216, 720, 36], [138, 288, 720, 36]],
    floor_top=432, door_initial=[354, 396, 36, 36], door_final=[678, 396, 36, 36],
    middle_spike=[462, 420, 36, 12], exit_spike_strip=[678, 420, 180, 12]),
    solution=solution, failure=failure, original_solution_verified=True,
    successor_verified="进门后一度出现恶魔脸；独立无输入采样确认四个黑进度格、新关左侧高台和起点115/115。",
    evidence=evidence, unverified=[gap,
        "第二跳采样在x647发出跳键，下一帧可见玩家666/403后消失；未观测完整腾空过程，不能用它精标跳跃参数。",
        "本地不跳踏入右长刺会死，原作本轮未单独重测这一分支。",
        "旧窄灰像素条件漏掉门的浅色填充；后续已扩大阈值并用实际门画面核对。"],
    ready_for_1_to_1=False)
source_path = research / "poki-door-observations.json"
source = read(source_path)
source["stages"] = [s for s in source["stages"] if s["id"] != d["id"]] + [d]
source["status"] = "First three stages source wins and local reconstruction verified; fourth stage active."
write(source_path, source)
obs_path = research / "poki-live-observations.json"
obs = read(obs_path)
record = dict(d, name=mechanic, spawn=[474,43], door=[354,396,36,36],
    original_success_observed=True, original_failure_observed=True,
    replica_rebuilt=True, replica_browser_success=True, local_reconstruction_verified=True,
    old_replica_error=error, gap=gap,
    independent_comparison="原作直走短刺死亡、两次跳输入与独立第四关后继；本地六分支、实际浏览器及当前画面对照。",
    conformity_status="机制与存活解法已重建并运行；过门过渡、参数、手机和精确1:1未验收。")
obs["levels"] = [r for r in obs["levels"] if r["id"] != d["id"]] + [record]
next_work = "继续第十门第四、五关，再完成全部指定Poki主线；补六/八/九门缺失分支及参数、第三关恶魔脸过渡、真总数与手机。"
obs["active_audit"] = dict(id="1-10-4", original_success_observed=False, replica_rebuilt=False, next=next_work)
obs["remaining_work"][0] = next_work
obs["replica_verification"].update(doors_third_browser="../../only-one-door-replica/tests/poki-doors-third-browser.json",
    doors_third_fidelity="../../only-one-door-replica/tests/poki-doors-fidelity-third.log")
write(obs_path, obs)
raw_path = reverse / "outputs/levels.json"
raw = read(raw_path)
level = next(l for l in raw["levels"] if l["id"] == d["id"])
level.update(spec_status="poki_live_mechanic_and_solution",
    source_version="指定Poki构建"+source["build"]+"正常输入与可见Canvas；未读取或修改原引擎。",
    objective="走完蛇形通道，跨过突现短刺，再进入右侧长刺上的门。", ready_for_1_to_1=False)
level["layout"].update(coordinate_system="960x540可见像素测量，非原引擎碰撞边界。",
    spawn=[474,43], door=[354,396,36,36], geometry=d["geometry"], relative_description=mechanic)
level["mechanics"] = [dict(description=mechanic, basis="指定Poki连续实玩", trigger=None, timing=None)]
level["solution_steps"], level["fail_conditions"] = [solution], [failure]
level["win_condition"], level["unverified"] = d["successor_verified"], d["unverified"]
level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
level["evidence"].append(dict(source_id="POKI-LIVE", url=source["url"], kind="browser_keyboard_and_pixels",
    retrieved_at=source["observed_at"], build_id=source["build"], original_success_observed=True,
    screenshots=["research/"+e for e in evidence]))
raw["meta"]["counts_by_status"] = dict(Counter(l["spec_status"] for l in raw["levels"]))
note = "2026-11-24：第十门第三关原作蛇形通道、底层突现短刺与右长刺上进门，经独立第四关后继确认；本地重建并通过六分支和浏览器，累计48关来源/本地过门。恶魔脸过渡仅观察未复刻，参数/手机/精确1:1保持未验收。"
if note not in raw["meta"]["revision_notes"]: raw["meta"]["revision_notes"].append(note)
write(raw_path, raw)
spec_path = reverse / "outputs/level-spec.md"
section = f"#### {d['id']}：{mechanic}\n\n指定基准：[Poki]({source['url']})，构建`{source['build']}`。\n\n"
section += "**可见布局**：`"+json.dumps(d["geometry"],ensure_ascii=False)+"`。\n\n"
section += f"**原作解法**：{solution}\n\n**失败**：{failure}\n\n**旧稿问题**：{error}\n\n"
section += "**证据**："+"、".join(f"[记录{i+1}](../research/{e})" for i,e in enumerate(evidence))+"。\n\n"
section += f"**状态与限制**：原日志在恶魔脸过渡停止，独立后继确认第四关；本地六分支与当前浏览器过门。{gap} `ready_for_1_to_1=false`。\n\n"
value, count = re.subn(r"(?ms)^#### 1-10-3：.*?(?=^#{1,4} |\Z)",lambda _:section,spec_path.read_text(),count=1)
assert count == 1
spec_path.write_text(value)
baseline_path = reverse / "outputs/poki-baseline.md"
baseline = baseline_path.read_text().replace("当前四十七小关已实玩过门。","当前四十八小关已实玩过门。")
baseline = re.sub(r"(?m)^\| 1-10-3 \|.*\n","",baseline)
baseline = baseline.replace("\n原作截图见",f"\n| 1-10-3 | {mechanic} | {error} | 原作/本地过门；过渡和参数待核 |\n\n原作截图见",1)
baseline = re.sub(r"(\|\n)\n(?=\|)",r"\1",baseline)
baseline = baseline.replace("当前原作已通过第二关，位于第三关；","该轮结束原作已通过第二关，位于第三关；")
if note not in baseline: baseline += "\n"+note+"\n"
baseline_path.write_text(baseline)
changes = {
    "README.md":[("第十门前两关重建：47关","第十门前三关重建：48关")],
    "02-runtime.md":[("前四十七小关","前四十八小关")],
    "03-level-data.md":[("189个带`spec`、47个","190个带`spec`、48个"),
        ("第十门前两关显式","第十门前三关显式"),("其余33个","其余32个"),("这33项","这32项")],
    "05-research-and-release.md":[("原作最新已通过第二关并进入第三关","原作最新已通过第三关并进入第四关"),
        ("原作当前第三关；","该轮结束原作位于第三关；")]
}
for name,pairs in changes.items():
    path=wiki/name
    value=path.read_text()
    for old,new in pairs:
        assert old in value or new in value,(name,old)
        value=value.replace(old,new)
    path.write_text(value)
notes = {
    "README.md":"第十门第三关新增完整蛇形通道、缓慢右移门、底层短刺与长刺上进门。累计48关来源/本地过门；原作当前第四关。第三关过门脸部过渡未重建，精确1:1未完成。",
    "01-architecture.md":"第十门第三关把四次折返分隔墙、底层短刺与右移门留在关卡数据中，复用既有碰撞、事件与门运动接口。第三关允许空中进门；第十门前两关的落地要求不变。",
    "02-runtime.md":"第三关首次输入启用门右移；底层Y范围和X条件共同触发短刺，避免玩家在上层经过同一X提前触发。短刺用既有`spikeUp`，无需新增杀人逻辑。起跳进入长刺上的门复用空中门碰撞；40的移速和触发边界仍为调校值。",
    "03-level-data.md":"`1-10-3`使用474/43起点、四个交替36高分隔墙、432底层、354到678的门、462..498隐藏短刺和678..858长刺。完整路线按承载平台条件折返，然后两次跳输入进门。第一章与考据字段已补齐；累计48个`reference`。",
    "04-running-and-testing.md":"第三关[六分支记录](../2026-11-20/only-one-door-replica/tests/poki-doors-fidelity-third.log)与[可见浏览器](../2026-11-20/only-one-door-replica/tests/poki-doors-third-browser.json)通过，两事件触发，空中进门已保存完成状态；[当前画面](../2026-11-20/only-one-door-replica/tests/1-10-3-door-end.png)与原作几何对照。运行`node tests/poki-doors-third-fidelity.js`和`ego-browser nodejs < tests/poki-doors-third-browser.mjs`。222条当前路线通过；浏览器为DOM键盘/包装步骤观察，未冒充原生或手机验收。",
    "05-research-and-release.md":"第三关[连续原作记录](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki10-3-complete-route.json)在过门恶魔脸中断为outcome-needs-visible-confirmation；[独立后继](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki10-3-after-face-confirmation-final.png)及四黑格确认第四关。原标签保留；该脸部过渡固定/随机及长度尚未复核，本地尚未重建。累计48关，原作当前第四关；全部精确1:1仍为false。"
}
for name,note in notes.items():
    path=wiki/name
    value=path.read_text()
    if note not in value:path.write_text(value+"\n"+note+"\n")
print(json.dumps(dict(merged=d["id"],source_and_local_wins=48,local_counts=counts,next="1-10-4",
    ready_for_1_to_1=False),ensure_ascii=False))
