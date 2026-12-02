"""Merge the controlled-door stage, source completion map, and current local checks."""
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
successor = read(raw_dir / "poki11-1-ready-confirmation.json")
assert successor["records"][-1]["progress"] == [True, False, False, False, False]
assert successor["records"][-1]["player"]["x"] == 142
route = read(raw_dir / "poki10-5-door-jump-delayed-start.json")
assert route["state"] == "door-cleared-spike"
assert all(f["player"]["x"] == 150 for f in route["records"] if f.get("player"))
assert any((f.get("doorPixels") or {}).get("y", 540) < 300 for f in route["records"])
returned = read(raw_dir / "poki10-5-door-return-route.json")
assert returned["state"] == "outcome-needs-visible-confirmation"
assert any(f["state"] == "door-meets-player" for f in returned["records"])
browser = read(replica / "tests/poki-doors-fifth-browser.json")["result"]
assert browser["end"] == "won" and browser["completed"]
assert all(f["player"]["x"] == 150 and f["player"]["y"] == 331 for f in browser["frames"])
assert "jump" in browser["images"] and "cleared" in browser["images"]
fidelity = read(replica / "tests/poki-doors-fidelity-fifth.log")
assert fidelity["status"] == "won" and len(fidelity["checks"]) == 7
comparison = read(research / "poki-doors-fifth-initial-comparison.json")
assert comparison["spike_patch_mismatch_pixels"]["steps"] < comparison["spike_patch_mismatch_pixels"]["triangles"]
assert (replica / "tests/poki-doors-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
counts = json.loads(subprocess.check_output(["node", "-e",
    "const a=require('./outputs/js/levels');console.log(JSON.stringify({count:a.length,"
    "reference:a.filter(x=>x.reference).length,spec:a.filter(x=>x.spec).length,"
    "missingChapter:a.filter(x=>!x.chapter).length,generated:a.filter(x=>x.generated).length}));"],
    cwd=replica, text=True))
assert counts == dict(count=222, reference=50, spec=192, missingChapter=30, generated=68)
source_path = research / "poki-door-observations.json"
source = read(source_path)
mechanic = "角色留在左端，左右和跳键转而控制门；让门左行跳过中央地刺，回到角色才过关。"
solution = "向左移门，在门左缘约634附近按跳，让门跨过570..606地刺；落地后继续左移到150处角色，门与角色重叠后通关并返回地图。"
failure = "右移门会掉出822右地板；不跳直接左移会撞中央地刺。两种输入都没有移动150处的角色。"
error = "旧稿让角色跑到220触发门自动靠近，并留大坑；没有控制对象转成门、门跳刺及门自身碰刺/掉落死亡。"
gap = "565跳速/4000重力、400移速、门碰撞边界仍为本地调校；恶魔脸、完成地图和下一门入口过渡、手机及精确1:1未验收。"
evidence = [
    "poki-live/tenth-door-raw/poki10-4-successor-confirmation-final.png",
    "poki-live/tenth-door-raw/poki10-5-direct-walk.json",
    "poki-live/tenth-door-raw/poki10-5-direct-walk-final.png",
    "poki-live/tenth-door-raw/poki10-5-native-left-and-follow.json",
    "poki-live/tenth-door-raw/poki10-5-door-spike-failure.json",
    "poki-live/tenth-door-raw/poki10-5-door-spike-failure-1-door-collision-explosion.png",
    "poki-live/tenth-door-raw/poki10-5-door-jump-delayed-start.json",
    "poki-live/tenth-door-raw/poki10-5-door-jump-delayed-start-1-door-cleared-spike.png",
    "poki-live/tenth-door-raw/poki10-5-door-return-route.json",
    "poki-live/tenth-door-raw/poki10-5-door-return-route-final.png",
    "poki-live/tenth-door-raw/poki10-5-after-face-confirmation.json",
    "poki-live/tenth-door-raw/poki10-5-after-face-confirmation-final.png",
    "poki-live/tenth-door-raw/poki11-1-ready-confirmation.json",
    "poki-live/tenth-door-raw/poki11-1-ready-confirmation-final.png",
    "../../only-one-door-replica/tests/poki-doors-fifth-browser.json",
    "../../only-one-door-replica/tests/1-10-5-door-start.png",
    "../../only-one-door-replica/tests/1-10-5-door-jump.png",
    "../../only-one-door-replica/tests/1-10-5-door-cleared.png",
    "../../only-one-door-replica/tests/1-10-5-door-end.png",
    "../../only-one-door-replica/tests/poki-doors-fidelity-fifth.log",
    "poki-doors-fifth-initial-comparison.json"
]
assert all((research / e).is_file() for e in evidence)
d = dict(id="1-10-5", mechanic=mechanic, geometry=dict(
    room_left=102, room_right=858, ceiling=72, spawn_visible=[150, 331],
    door_initial=[786, 324, 36, 36], floor=[138, 360, 684, 180], middle_spike=[570, 348, 36, 12]),
    solution=solution, failure=failure, original_solution_verified=True, local_reconstruction_verified=True,
    successor_verified="返回地图，旧门已着色、下一门黄色并显示0/5；正常点击/Space进入后，独立首格、142/331起点与地板上的圆锯确认下一门。",
    evidence=evidence, unverified=[gap,
        "jump-probe首两帧仍有上一轮爆炸/重绘，door-jump-failed标签无效；延迟等五黑格和窄角色后再输入的样本才用于跳刺判定。",
        "灰门右落死亡与爆炸在direct-walk原记录中仍叫walk-toward-door，标签不表示角色实际移动，原记录保留。",
        "第五关新初始图先等两帧重绘；首次直接截图保存了旧锯关画面，已拒绝该图并重新通过当前路线和对照。",
        "36x12地刺色遮罩对照中，阶梯轮廓差25像素，光滑三角差57像素；当前地形主色严格差1244像素集中于地板边缘/末行，不是整体玩法评分。",
        "地图墓碑可见182，但未作两条独立全量计数；verified_total_levels继续为null。"],
    ready_for_1_to_1=False)
source["stages"] = [s for s in source["stages"] if s["id"] != d["id"]] + [d]
source["status"] = "All five tenth-door stages source/local verified; source entered next saw door; exact fidelity remains unverified."
write(source_path, source)
obs_path = research / "poki-live-observations.json"
obs = read(obs_path)
record = dict(d, name=mechanic, spawn=[150, 331], door=[786, 324, 36, 36],
    original_success_observed=True, original_failure_observed=True,
    replica_rebuilt=True, replica_browser_success=True, old_replica_error=error, gap=gap,
    independent_comparison="原作角色坐标恒定、门跳弧、两条门死亡分支和地图/下一门；本地七分支、实际浏览器和两种轮廓与原作像素对照。",
    conformity_status="控制门的机制、跳刺回到角色的解法已重建并运行；精确参数、过渡和手机未验收。")
obs["levels"] = [r for r in obs["levels"] if r["id"] != d["id"]] + [record]
next_work = "继续第十一门锯齿各关，再完成全部指定Poki主线；补六/八/九/十门缺失分支、精确参数、恶魔脸与地图过渡、真总数及手机。"
obs["active_audit"] = dict(id="1-11-1", original_success_observed=False, replica_rebuilt=False, next=next_work)
obs["remaining_work"][0] = next_work
obs["replica_verification"].update(doors_fifth_browser="../../only-one-door-replica/tests/poki-doors-fifth-browser.json",
    doors_fifth_fidelity="../../only-one-door-replica/tests/poki-doors-fidelity-fifth.log")
write(obs_path, obs)
raw_path = reverse / "outputs/levels.json"
raw = read(raw_path)
level = next(l for l in raw["levels"] if l["id"] == d["id"])
level.update(spec_status="poki_live_mechanic_and_solution",
    source_version="指定Poki构建" + source["build"] + "正常输入与可见Canvas；未读取或修改原引擎。",
    objective="控制门跳过刺并回到静止角色身边。", ready_for_1_to_1=False)
level["layout"].update(coordinate_system="960x540可见像素测量，非原引擎碰撞边界。",
    spawn=[150, 331], door=[786, 324, 36, 36], geometry=d["geometry"], relative_description=mechanic)
level["mechanics"] = [dict(description=mechanic, basis="指定Poki连续实玩", trigger=None, timing=None)]
level["solution_steps"], level["fail_conditions"] = [solution], [failure]
level["win_condition"], level["unverified"] = d["successor_verified"], d["unverified"]
level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
level["evidence"].append(dict(source_id="POKI-LIVE", url=source["url"], kind="browser_keyboard_and_pixels",
    retrieved_at=source["observed_at"], build_id=source["build"], original_success_observed=True,
    screenshots=["research/" + e for e in evidence]))
raw["meta"]["counts_by_status"] = dict(Counter(l["spec_status"] for l in raw["levels"]))
note = "2026-11-24：第十门第五关控制对象转为门，左右移门/W跳刺后回到固定150角色；原作回地图并进下一锯门，本地七分支/浏览器通过。地刺阶梯轮廓优于三角；截图等重绘后重验，累计50关来源/本地过门。精确1:1、参数、恶魔脸/地图、全量计数与手机待验。"
if note not in raw["meta"]["revision_notes"]: raw["meta"]["revision_notes"].append(note)
write(raw_path, raw)
section = f"#### {d['id']}：{mechanic}\n\n指定基准：[Poki]({source['url']})，构建`{source['build']}`。\n\n"
section += "**可见布局**：`" + json.dumps(d["geometry"], ensure_ascii=False) + "`。\n\n"
section += f"**原作解法**：{solution}\n\n**失败**：{failure}\n\n**旧稿问题**：{error}\n\n"
section += "**证据**：" + "、".join(f"[记录{i+1}](../research/{e})" for i, e in enumerate(evidence)) + "。\n\n"
section += f"**状态与限制**：地图与下一锯门首关确认来源通关；本地角色不动、门跳刺和过门已保存。{gap} `ready_for_1_to_1=false`。\n\n"
spec_path = reverse / "outputs/level-spec.md"
value, count = re.subn(r"(?ms)^#### 1-10-5：.*?(?=^#{1,4} |\Z)", lambda _: section, spec_path.read_text(), count=1)
assert count == 1
spec_path.write_text(value)
baseline_path = reverse / "outputs/poki-baseline.md"
baseline = baseline_path.read_text().replace("当前四十九小关已实玩过门。", "当前五十小关已实玩过门。")
baseline = re.sub(r"(?m)^\| 1-10-5 \|.*\n", "", baseline)
baseline = baseline.replace("\n原作截图见", f"\n| 1-10-5 | {mechanic} | {error} | 原作/本地过门；过渡与参数待核 |\n\n原作截图见", 1)
baseline = re.sub(r"(\|\n)\n(?=\|)", r"\1", baseline)
if note not in baseline: baseline += "\n" + note + "\n"
baseline_path.write_text(baseline)
replacements = {
    "README.md": [("第十门前四关重建：49关", "第十门五关重建：50关"),
        ("第四关原作与本地均已过门，累计49关；原作当前第五关。", "第四关原作与本地均已过门；该轮结束时原作位于第五关。")],
    "03-level-data.md": [("191个带`spec`、49个", "192个带`spec`、50个"), ("第十门前四关显式", "第十门五关显式"),
        ("其余31个", "其余30个"), ("这31项", "这30项")],
    "05-research-and-release.md": [("原作最新已通过第四关并进入第五关", "原作最新已通过第十门第五关，进入下一锯门首关"),
        ("累计49关来源/本地过门；原作第五关正在采样。", "该轮累计49关来源/本地过门；随后第五关已通过并进入锯门首关。")]
}
notes = {
    "README.md": "第十门第五关已重建为控制门：角色静止，门左移跳刺再回到角色；累计50关来源/本地过门。原作已进入下一锯门，完整1:1仍未完成。",
    "01-architecture.md": "controlDoor在Runtime.step入口选择受控门实体，复用stepActor物理/碰撞/死亡；finally恢复对外player为静止角色。门坐标随受控体更新，checkDoor仍检查静止角色与门的相遇，不会让门与自身重叠而自动过关。",
    "02-runtime.md": "第五关controlledDoor有36x36碰撞体与普通输入、重力、跳跃、地板/地刺；stationaryPlayer保持150/331。重开重新建立两体，不修改普通关；门右落与碰刺触发死亡。七分支和当前第十门所有分支、222路线已回归。",
    "03-level-data.md": "1-10-5显式controlDoor、786/324门、150/331角色、138..822顶360地板及570..606地刺；route以untilEntity观察门的位置，不能用恒定的player.x。referenceSpikeSteps把地刺绘为三阶块状，仅视觉变化，碰撞边界仍待精标。",
    "04-running-and-testing.md": "第五关[七分支](../2026-11-20/only-one-door-replica/tests/poki-doors-fidelity-fifth.log)、[可见浏览器](../2026-11-20/only-one-door-replica/tests/poki-doors-fifth-browser.json)验证静止角色/门跳刺/门死亡；[当前跳刺](../2026-11-20/only-one-door-replica/tests/1-10-5-door-jump.png)已核图。[像素对照](../2026-11-20/only-one-door-reverse/research/poki-doors-fifth-initial-comparison.json)选择25差异像素的阶梯刺，三角刺57。首次截图误存旧关，已改两帧后截图并重跑第四/五关。运行node tests/poki-doors-fifth-fidelity.js、ego-browser nodejs < tests/poki-doors-fifth-browser.mjs。不是手机或完整1:1。",
    "05-research-and-release.md": "第五关[来源完成地图](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki10-5-after-face-confirmation-final.png)和[下一锯门首关](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki11-1-ready-confirmation-final.png)确认进度；原outcome-needs-visible-confirmation标签保留。jump-probe停在旧爆炸动画，不作为跳失败，延迟重绘样本成功。地图显示182仅是一条可见线索，真全量计数仍null。update_poki_doors_fifth_evidence.py核当前证据后合并，累计50关；继续第十一门。"
}
for name, note_text in notes.items():
    path = wiki / name
    value = path.read_text()
    for old, new in replacements.get(name, []):
        assert old in value or new in value, (name, old)
        value = value.replace(old, new)
    if note_text not in value: value += "\n" + note_text + "\n"
    path.write_text(value)
print(json.dumps(dict(merged=d["id"], source_and_local_wins=50, local_counts=counts,
    next="1-11-1", ready_for_1_to_1=False), ensure_ascii=False))
