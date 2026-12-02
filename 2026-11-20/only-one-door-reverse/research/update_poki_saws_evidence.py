"""Merge source gameplay, current local checks, and six Wiki pages for the saw door."""
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

reverse = Path(__file__).resolve().parents[1]
research = reverse / "research"
replica = reverse.parent / "only-one-door-replica"
wiki = reverse.parents[1] / "code-wiki"
read = lambda path: json.loads(path.read_text())
write = lambda path, value: path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
source_path = research / "poki-saws-live-observations.json"
source = read(source_path)
browser = read(replica / "tests/poki-saws-browser.json")
assert len(browser["results"]) == 5
assert all(r["end"] == "won" and r["completed"] for r in browser["results"])
branches = read(replica / "tests/poki-saws-fidelity-second.log")
assert len(branches["checks"]) == 8
assert (replica / "tests/poki-saws-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
counts = json.loads(subprocess.check_output(["node", "-e",
    "const a=require('./outputs/js/levels');console.log(JSON.stringify({count:a.length,"
    "reference:a.filter(x=>x.reference).length,spec:a.filter(x=>x.spec).length,"
    "missingChapter:a.filter(x=>!x.chapter).length,generated:a.filter(x=>x.generated).length}));"],
    cwd=replica, text=True))
assert counts == dict(count=222, reference=55, spec=197, missingChapter=25, generated=68)
comparison = read(research / "poki-saws-jump-comparison.json")
assert comparison["selected"] == "fit-with-discrete-step"
assert comparison["candidates"][-1]["rmse_visible_y_without_sprite"] < comparison["candidates"][0]["rmse_visible_y_without_sprite"]
terrain = read(research / "poki-saws-terrain-comparison.json")
assert len(terrain["results"]) == 5
names = ["越过停锯后大锯追来", "停锯再从背后高速冲刺", "靠近缩锯稍后暴长左移",
         "下井换边爬梯躲伏击", "上层折返落到下层载轮"]
solutions = [
    "随往返锯接近，距约90时跳越；锯停顿、变大后从身后追来，继续向右进入门。",
    "在锯左侧等它向右接近折返点，再跑到约310起跳；锯停住，越过约564释放高速后追，约636再次跳过后追锯，向右进门。",
    "108附近跨首个36宽缝，330附近等锯缩到18；427附近跨锯，757附近跨末缝，到右门。等待会暴长并向左冲。",
    "下井时先靠右，204附近换到左侧；底廊向右，逐次跳爬四层横条，顶端立即左转；爬左梯后向右落井，落地后立即跳过714地锯，再进门。",
    "到左平台边缘约190停住，等上轮接近约116后原地跳上，松键随轮右行及折返；下轮位于身后约百像素时短促右走离开上轮，松键落到下轮，随下轮到约795再右行进门。"
]
failures = [
    "地面直接冲锯会死；越锯后停留会被变大后追击赶上。",
    "过早跳、迎着左折返锯跳都可能落在锯上；只跳第一下会被高速背后冲刺撞死。",
    "接近后只等不跨，会被重新暴长和左移的锯撞死。",
    "下井不换边撞下锯；右梯顶停留会被上移锯追到；落到出口房间不跳会撞714地锯。",
    "直接向右跑落空；左边界不能穿越；只坐上轮往返不能到下层出口。"
]
old_errors = [
    "旧稿是两个固定圆锯，位置、数量与越过后的停顿变大追击均不符。",
    "旧稿是三个固定圆锯，缺窄往返、第一次越过停住和高速背后冲刺。",
    "旧稿是两个大坑加末锯，缺中部近身缩小、暴长与左移。",
    "旧稿是宽台阶，缺三层蛇形窄廊、换边下井、横条爬梯及三处伏击。",
    "旧稿用一块往返矩形台，缺上下三排独立圆轮与上轮折返时换乘下轮。"
]
gap = ("精确1:1仍未完成：圆锯齿形与碰撞比例、原始速度常量、触发边界和重开相位未精标；"
       "第三关右下横条/底座只核外观，弹跳支路未实测；第五关轮侧接触和第二次原作换乘未确认；"
       "恶魔脸/地图过渡、全部主线、真实总数及手机待验。")
flatten = lambda value: [item for child in value.values() for item in
    (child if isinstance(child, list) else [child])]
obs_path = research / "poki-live-observations.json"
obs = read(obs_path)
raw_path = reverse / "outputs/levels.json"
raw = read(raw_path)
spec = (reverse / "outputs/level-spec.md").read_text()
baseline = (reverse / "outputs/poki-baseline.md").read_text()
for index, stage in enumerate(source["stages"]):
    id_ = stage["id"]
    assert stage["original_solution_verified"]
    result = next(r for r in browser["results"] if r["id"] == id_)
    evidence = ["poki-live/eleventh-door-raw/" + file for file in flatten(stage["evidence"])]
    evidence += ["../../only-one-door-replica/tests/" + file for file in result["images"].values()]
    evidence += ["../../only-one-door-replica/tests/poki-saws-browser.json",
                 "../../only-one-door-replica/tests/poki-saws-fidelity-second.log",
                 "poki-saws-jump-comparison.json", "poki-saws-terrain-comparison.json"]
    assert all((research / file).is_file() for file in evidence), id_
    stage["local_reconstruction_verified"] = True
    stage["local_validation_scope"] = "主要解法、对应死亡反例、浏览器过门和截图；未包括所有支路和精确参数。"
    stage["local_evidence"] = evidence
    stage["local_physics_comparison"] = {
        "jump": "旧565/3200弧横移140，当前893.41684546/8569.11870782弧横移约83；y(x)误差18.17→1.15像素，未包含精确动画碰撞。",
        "fall": "可见连续落速15像素/样本，跑速约6像素/样本，对应本地400跑速下1000落速上限。",
        "source_constants_verified": False
    }
    if index == 2:
        stage["geometry"]["lower_right_unverified_spring_glyph"] = {
            "bar": [786, 389, 36, 2], "base": [800, 391, 8, 5]}
    if index == 3:
        additional = "右梯伏击锯在y342露出后向上逼近；失败图中圆心约y296，立即左转可逃。上层落井后的左墙锯圆心约606/180。"
        if additional not in stage["mechanic"]: stage["mechanic"].append(additional)
    record = dict(id=id_, name=names[index], geometry=stage["geometry"], mechanic="；".join(stage["mechanic"]),
        solution=solutions[index], failure=failures[index], original_success_observed=True,
        original_failure_observed=True, replica_rebuilt=True, replica_browser_success=True,
        old_replica_error=old_errors[index], evidence=evidence, gap=gap,
        conformity_status="主要机关与解法已实玩重建；支路与精确参数仍有缺口。",
        ready_for_1_to_1=False)
    obs["levels"] = [o for o in obs["levels"] if o["id"] != id_] + [record]
    level = next(l for l in raw["levels"] if l["id"] == id_)
    level.update(spec_status="poki_live_mechanic_and_solution",
        source_version="指定Poki构建" + source["reference_build"] + "正常输入与可见Canvas；原引擎未读取。",
        objective=solutions[index], ready_for_1_to_1=False)
    level["layout"].update(coordinate_system="960x540可见像素测量，非原引擎碰撞边界。",
        geometry=stage["geometry"], relative_description=record["mechanic"])
    idle_player = stage["geometry"].get("idle_black_player", stage["geometry"].get("physical_spawn_inferred"))
    level["layout"]["spawn"] = [idle_player["x"], idle_player["y"]]
    exit_ = stage["geometry"]["door_outer"]
    level["layout"]["door"] = [exit_["x"], exit_["y"], exit_["w"], exit_["h"]]
    level["mechanics"] = [dict(description=m, basis="指定Poki连续实玩", trigger=None, timing=None) for m in stage["mechanic"]]
    level["solution_steps"], level["fail_conditions"] = [solutions[index]], [failures[index]]
    level["win_condition"] = "原作后继关独立确认。" if index < 4 else "原作换乘后到右下门，回到地图并选中下一门。"
    level["unverified"] = [gap] + stage["pending"]
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
    level["evidence"].append(dict(source_id="POKI-LIVE", url=source["reference_url"],
        kind="browser_keyboard_and_pixels", retrieved_at=source["observed_at"], build_id=source["reference_build"],
        original_success_observed=True, screenshots=["research/" + file for file in evidence]))
    section = f"#### {id_}：{names[index]}\n\n指定基准：[Poki]({source['reference_url']})，构建`{source['reference_build']}`。\n\n"
    section += "**可见布局**：`" + json.dumps(stage["geometry"], ensure_ascii=False) + "`。\n\n"
    section += f"**原作主要解法**：{solutions[index]}\n\n**失败**：{failures[index]}\n\n**旧稿问题**：{old_errors[index]}\n\n"
    section += "**证据**：" + "、".join(f"[记录{i+1}](../research/{e})" for i, e in enumerate(evidence)) + "。\n\n"
    section += f"**当前范围**：原作主要路线与本地浏览器过门、死亡反例及像素/跳弧对照。{gap} `ready_for_1_to_1=false`。\n\n"
    spec, changed = re.subn(r"(?ms)^#### " + re.escape(id_) + r"：.*?(?=^#{1,4} |\Z)", lambda _: section, spec, count=1)
    assert changed == 1
    baseline = re.sub(r"(?m)^\| " + re.escape(id_) + r" \|.*\n", "", baseline)
    baseline = baseline.replace("\n原作截图见", f"\n| {id_} | {record['mechanic']} | {old_errors[index]} | 原作/本地主要路线通过；精确参数与支路待验 |\n\n原作截图见", 1)

# Earlier source/build screenshot entries already prove the first twenty wins;
# align their stale status labels with the same evidence criterion used by later doors.
for level in raw["levels"]:
    observation = next((o for o in obs["levels"] if o["id"] == level["id"]), None)
    if observation and observation.get("original_success_observed") and observation.get("replica_browser_success"):
        assert any(e.get("source_id") == "POKI-LIVE" and e.get("original_success_observed")
                   for e in level["evidence"])
        level["spec_status"] = "poki_live_mechanic_and_solution"
raw["meta"]["counts_by_status"] = dict(Counter(l["spec_status"] for l in raw["levels"]))
assert raw["meta"]["counts_by_status"]["poki_live_mechanic_and_solution"] == 55
next_work = "继续第十二门及全部指定Poki主线；补第六/八/九/十/十一门缺失支路与参数、恶魔脸/地图、真实全量计数和手机。"
obs["active_audit"] = dict(id="1-12-1", original_success_observed=False, replica_rebuilt=False, next=next_work)
obs["remaining_work"][0] = next_work
obs["replica_verification"].update(saws_browser="../../only-one-door-replica/tests/poki-saws-browser.json",
    saws_fidelity="../../only-one-door-replica/tests/poki-saws-fidelity-second.log",
    saws_terrain="poki-saws-terrain-comparison.json", saws_jump="poki-saws-jump-comparison.json")
source["status"] = "original-five-stage-main-routes-and-local-browser-verified; exact-fidelity-and-branches-pending"
source["quality"]["local_verification"] = "五关可见浏览器过门、八组错误分支、222路线；比较旧/拟合/离散补偿跳弧，当前地形像素对照。仍有明确支路缺口。"
local_second = "；当前本地修订后五关浏览器通过，左右换边、停锯后追、缩锯久等、爬梯上移锯及上下换乘分支通过。"
if local_second not in source["quality"]["second_round"]: source["quality"]["second_round"] += local_second
note = "2026-11-24：第十一门五关按指定Poki正常实玩重建，累计55关来源/本地主要路线通过；修正越过停锯、变大后追、高速二次追击、近身缩锯再暴长、蛇廊爬梯伏击和上下轮换乘。y(x)对照选择离散补偿跳弧，落速用可见位移比重建。第三关右下弹板支路与轮侧接触等仍待实测，完整1:1未完成。"
if note not in raw["meta"]["revision_notes"]: raw["meta"]["revision_notes"].append(note)
baseline = baseline.replace("当前五十小关已实玩过门。", "当前五十五小关主要路线已实玩过门。")
baseline = re.sub(r"(\|\n)\n(?=\|)", r"\1", baseline)
if note not in baseline: baseline += "\n" + note + "\n"
write(source_path, source); write(obs_path, obs); write(raw_path, raw)
(reverse / "outputs/level-spec.md").write_text(spec)
(reverse / "outputs/poki-baseline.md").write_text(baseline)
wiki_notes = {
    "README.md": "第十一门五关主要路线重建后，累计55关有原作与本地浏览器过门。仍有支路、参数和全主线缺口；继续第十二门。[锯门证据](../2026-11-20/only-one-door-reverse/research/poki-saws-live-observations.json)。",
    "01-architecture.md": "圆锯与载轮同在saws：support只托住下落的角色，dx/dy随轮承载；普通锯继续走圆形危险判定。参考渲染先画同色锯再画墙地遮挡，横条用分段外观；referenceDecorations只画第三关未测弹板横条，不赋予未核实的弹力。",
    "02-runtime.md": "新增stop/position动作和overEntity触发；motion.from分开指定初始相位与往返左界。oneWay平台不拦水平/上升，只接住从上方落下的角色。support轮按顶面和窄横跨度承载；侧接触仍待来源实测，不能把当前无伤侧碰当已还原。",
    "03-level-data.md": "pokiSaw统一第十一门基准，五关数据独立；第一关480相位是轨迹重建，282..678为可见折返区。当前拟合893.41684546跳速/8569.11870782重力、400跑速、1000落速上限均为本地参数，不是读出的原常量。第三关右下弹板只补786/389横条和800/391底座外观。",
    "04-running-and-testing.md": "锯门[五关当前浏览器](../2026-11-20/only-one-door-replica/tests/poki-saws-browser.json)、[八组分支](../2026-11-20/only-one-door-replica/tests/poki-saws-fidelity-second.log)、[222路线](../2026-11-20/only-one-door-replica/tests/poki-saws-routes-final.log)通过。运行node tests/poki-saws-fidelity.js、ego-browser nodejs < tests/poki-saws-browser.mjs。[跳弧对照](../2026-11-20/only-one-door-reverse/research/poki-saws-jump-comparison.json)横移140→约83、y(x)误差18.17→1.15；[地形像素](../2026-11-20/only-one-door-reverse/research/poki-saws-terrain-comparison.json)只检查固定区域，不是全游戏得分。不是手机实测。",
    "05-research-and-release.md": "指定Poki第十一门五关原作主要路线均通过，第五关上下轮换乘回地图。独立高度带追轮否定了把上轮当作会转向下层的解释。canonical已有来源/构建/截图的前20关旧video_partial标签按同一证据口径对齐，当前55个poki_live_mechanic_and_solution；ready仍全false，地图墓碑197是死亡计数，真实总数仍null。"
}
for name, text in wiki_notes.items():
    path = wiki / name
    value = path.read_text()
    if name == "README.md":
        value = value.replace("第十门五关重建：50关", "第十一门五关重建：55关")
    if name == "03-level-data.md":
        value = value.replace("192个带`spec`、50个", "197个带`spec`、55个")
        value = value.replace("第一章前九道门和第十门五关显式设置", "第一章前十一道门显式设置")
        value = value.replace("其余30个对象", "其余25个对象").replace("不会补这30项", "不会补这25项")
    if text not in value: value += "\n" + text + "\n"
    path.write_text(value)
print(json.dumps(dict(merged=[s["id"] for s in source["stages"]], observed_main_wins=55,
    local_counts=counts, canonical_statuses=raw["meta"]["counts_by_status"],
    next="1-12-1", ready_for_1_to_1=False), ensure_ascii=False))
