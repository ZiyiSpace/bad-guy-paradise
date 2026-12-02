"""Merge the observed original routes with the current chapter-15 browser build."""
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

research = Path(__file__).resolve().parent
reverse = research.parent
replica = reverse.parent / "only-one-door-replica"
wiki = reverse.parents[1] / "code-wiki"
read = lambda p: json.loads(p.read_text())
write = lambda p, v: p.write_text(json.dumps(v, ensure_ascii=False, indent=2) + "\n")
source = read(research / "poki-loop-live-observations.json")
browser = read(replica / "tests/poki-loop-browser.json")
assert len(browser["results"]) == 5 and all(r["end"] == "won" and r["completed"] for r in browser["results"])
assert read(replica / "tests/poki-loop-fidelity-final.log")["count"] == 15
assert (replica / "tests/poki-loop-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
for name in ["changing", "portals", "gravity"]:
    result = read(replica / f"tests/poki-loop-{name}-regression.log")
    if name == "portals":
        assert len(result["results"]) == 5 and all(r["status"] == "won" for r in result["results"])
    else:
        assert result["count"] > 0
counts = json.loads(subprocess.check_output(["node", "-e",
    "const a=require('./outputs/js/levels');console.log(JSON.stringify({count:a.length,"
    "reference:a.filter(x=>x.reference).length,spec:a.filter(x=>x.spec).length,"
    "missingChapter:a.filter(x=>!x.chapter).length,generated:a.filter(x=>x.generated).length}));"],
    cwd=replica, text=True))
assert counts == dict(count=222, reference=75, spec=217, missingChapter=5, generated=68)
terrain = read(research / "poki-loop-terrain-comparison.json")
fit = read(research / "poki-loop-physics-comparison.json")
assert len(terrain["results"]) == 5 and len(fit["extra"]) == 2
source["stages"][0]["geometry"]["raster_column_color_bounds"] = [461, 0, 38, 540]
source["stages"][1]["geometry"]["saws"].update(
    initial_visible_centers_x=[12, 120, 228, 336, 444],
    entry="Rise vertically from below the bottom; after the player approaches the left third, slide right.")
source["stages"][1].setdefault("observation_corrections", []).append(
    "Fresh inspection of frames40/60/80/100 and the gap screenshot disproved an immediate left-to-right entry. "
    "Five centers stay12/120/228/336/444 while rising to450; then the row moves right.")
source["stages"][4]["geometry"]["dashed_pixel_profile"] = dict(tile_width=36, starts=[3,14,25], width=8, height=4)
source["physics_pending"] = [
    "The earlier180-air-speed guess was not established. Equal-x path fitting prefers400/8000/980 for15-1, "
    "380/8000/900 for15-2 and380/8000/1060 for15-3; these fit visible paths, not exact time or original constants.",
    "Horizontal and vertical wrapping preserve periodic overshoot locally. Exact original thresholds, collider dimensions, "
    "jump input buffering/friction and all alternative routes remain uncalibrated.",
]
solutions = [
    "离开右台往右绕到左侧，接近418诱门换右并冒左刺；立即左退绕回右侧，约510停稳并落右门台。",
    "左退出生笼，避开从底部升起的五锯；约134停在锯缝中，等待竖向绕屏，再左移约42落门台。",
    "从左窗口绕到右侧，经过平台区和竖向循环到318安全台；笼隔板打开且其他台出刺，向右返回并绕入左窗，经开笼进门。",
    "首台右下再左对准43，经竖向循环按第一按钮；从柱下324..432洞进下一室。后二、四室上台右下到中台、左按按钮再左下到低台；第三室中台左下到低台、右按按钮。连续过四柱后约922对门并落台。",
    "出生凹槽跳上396层，左绕屏到694；上四个跳口各跳下沿、松开、再跳上沿。第二层左到402诱锯右撤绕到264；第三层右到480；第四层左到216，后锯刚露左边就右跑到730双跳。顶层左到590诱巨锯立即右撤，绕回左边右走进210门。",
]
failures = [
    "门换位后继续进原左台会撞新刺。",
    "持续左跑撞横锯；必须留在锯缝中等待竖向循环。",
    "起手往右被出生笼挡住；继续从门下左穿会撞174..354的宽暗刺。",
    "未按按钮柱洞不开；在下层通道长停会被底锯追上。顶部安全台暂停不是一律致死。",
    "第二层直接向左撞锯；等后锯到70才返右会失败。顶层682过早折返或直接左返门均失败，必须先诱巨锯并右绕回来。",
]
old = [
    "旧稿连续地板、一根柱、横绕屏和单次冒刺，缺无地板双轴循环及门换位。",
    "旧稿连续地板中央柱与门前刺，缺右笼、升锯、横移五锯和左门落台。",
    "旧稿连续地板和中央柱，缺出生笼、四平台、回安全台开笼与下方宽刺。",
    "旧稿连续地板和一柱，缺四按钮柱洞、交错横台和底锯。",
    "旧稿连续地板和一柱，缺五层两段单向跳口、前后锯夹行与诱巨锯绕屏。",
]
gap = ("精确1:1仍未完成：按钮/门/锯触发域、锯升入与横移端点时序、巨锯成长、碰撞盒、缓冲、摩擦与全部支路仍待标定。"
    "三个等x轨迹片段约6..14像素误差，仅拟合可见路径；地形IoU仅覆盖静态起始形状。"
    "原作第三关去程有三次跳输入，本地简化左行也可到安全台，替代路线是否一致尚未核实。"
    "主路线通过不等于精确1:1；剩余主线、前门支路、恶魔脸/地图、真实全量计数和手机未验收。")
obs = read(research / "poki-live-observations.json")
catalog = read(reverse / "outputs/levels.json")
spec_path, baseline_path = reverse / "outputs/level-spec.md", reverse / "outputs/poki-baseline.md"
spec, baseline = spec_path.read_text(), baseline_path.read_text()
def files(v):
    if isinstance(v, str): return [v]
    if isinstance(v, list): return [s for item in v for s in files(item)]
    return []
for i, stage in enumerate(source["stages"]):
    id_ = stage["id"]
    result = next(r for r in browser["results"] if r["id"] == id_)
    evidence = ["poki-live/fifteenth-door-raw/" + f for key in
        ["success", "independent_successor", "failures"] for f in files(stage.get(key, []))]
    evidence += ["../../only-one-door-replica/tests/" + f for f in result["images"].values()]
    evidence += ["../../only-one-door-replica/tests/" + f for f in [
        "poki-loop-browser.json", "poki-loop-fidelity-final.log", "poki-loop-routes-final.log"]]
    evidence += ["poki-loop-physics-comparison.json", "poki-loop-terrain-comparison.json"]
    assert all((research / f).is_file() for f in evidence), id_
    stage.update(local_reconstruction_verified=True, ready_for_1_to_1=False,
        status="original-main-route-and-current-local-browser-verified; exact-fidelity-pending",
        local_evidence=evidence, local_validation_scope="当前五关浏览器主路线、15组机关/错路/重开、222路线与必要回归；非精确1:1。",
        pending=[gap])
    record = dict(id=id_, name=stage["name"], geometry=stage["geometry"], mechanic="；".join(stage["mechanic"]),
        solution=solutions[i], failure=failures[i], old_replica_error=old[i],
        original_success_observed=True, original_failure_observed=True,
        replica_rebuilt=True, replica_browser_success=True, evidence=evidence, gap=gap,
        conformity_status="原作/本地主要路线通过；精确参数与支路待验。", ready_for_1_to_1=False)
    obs["levels"] = [o for o in obs["levels"] if o["id"] != id_] + [record]
    level = next(l for l in catalog["levels"] if l["id"] == id_)
    level.update(spec_status="poki_live_mechanic_and_solution", objective=solutions[i], ready_for_1_to_1=False,
        source_version="指定Poki构建" + source["reference_build"] + "正常输入与可见像素；原引擎未读取。")
    level["layout"].update(coordinate_system="960x540可见像素测量，非原引擎碰撞边界。",
        geometry=stage["geometry"], relative_description=record["mechanic"],
        spawn=stage["geometry"].get("idle_black_player", stage["geometry"].get("idle_black_player_approximately"))[:2],
        door=stage["geometry"].get("door_outer"))
    level["mechanics"] = [dict(description=m, basis="指定Poki正常实玩", trigger=None, timing=None) for m in stage["mechanic"]]
    level["solution_steps"], level["fail_conditions"], level["unverified"] = [solutions[i]], [failures[i]], [gap]
    level["win_condition"] = "原作后继/完成地图独立确认；本地当前浏览器过门和存档确认。"
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"] + [
        dict(source_id="POKI-LIVE", url=source["reference_url"], kind="browser_keyboard_and_pixels",
            retrieved_at=source["observed_at"], build_id=source["reference_build"],
            original_success_observed=True, screenshots=["research/" + n for n in evidence])]
    section = f"#### {id_}：{stage['name']}\n\n指定[Poki]({source['reference_url']})构建`{source['reference_build']}`。\n\n"
    section += "**可见布局**：`" + json.dumps(stage["geometry"], ensure_ascii=False) + "`。\n\n"
    section += f"**主要解法**：{solutions[i]}\n\n**失败/阻挡**：{failures[i]}\n\n**旧稿问题**：{old[i]}\n\n"
    section += "**证据**：" + "、".join(f"[记录{j+1}](../research/{e})" for j,e in enumerate(evidence)) + "。\n\n"
    section += f"**当前范围**：{gap} `ready_for_1_to_1=false`。\n\n"
    spec, changed = re.subn(r"(?ms)^#### " + re.escape(id_) + r"：.*?(?=^#{1,4} |\Z)", lambda _: section, spec, count=1)
    assert changed == 1
    baseline = re.sub(r"(?m)^\| " + re.escape(id_) + r" \|.*\n", "", baseline)
    baseline = baseline.replace("\n原作截图见",
        f"\n| {id_} | {record['mechanic']} | {old[i]} | 原作/本地主要路线通过；精确参数与支路待验 |\n\n原作截图见", 1)
catalog["meta"]["counts_by_status"] = dict(Counter(l["spec_status"] for l in catalog["levels"]))
assert catalog["meta"]["counts_by_status"]["poki_live_mechanic_and_solution"] == 75
next_work = "继续第十六门及指定Poki全部主线；补前门支路/参数、恶魔脸/地图、真实全量计数和手机。"
obs["active_audit"] = dict(id="1-16-1", original_success_observed=False, replica_rebuilt=False, next=next_work)
obs["remaining_work"][0] = next_work
obs["replica_verification"].update(loop_browser="../../only-one-door-replica/tests/poki-loop-browser.json",
    loop_fidelity="../../only-one-door-replica/tests/poki-loop-fidelity-final.log",
    loop_terrain="poki-loop-terrain-comparison.json", loop_physics="poki-loop-physics-comparison.json")
source.update(status="original-five-main-routes-and-current-local-browser-verified; exact-fidelity-and-branches-pending",
    local_reconstruction_verified=True, ready_for_1_to_1=False, next=next_work,
    quality=dict(first_round="替换五套旧模板并跑主线，发现锯入场、水平绕回误撞和追锯时序缺口。",
        comparison="三个等x源轨迹片段、五幅独立RGB地形与原作错路对照；推翻180空中跑速和立即横入五锯。",
        revisions="周期绕屏保留余量/落脚，分关拟合落速，五锯先升后移，两段跳口和虚线像素，巨锯去除早折返捷径。",
        second_round="当前五关浏览器/存档、15组机关与错路重开、222路线及平台变化/传送/重力回归通过。"))
note = "2026-11-24：第十五门五关原作/当前本地主要路线通过，累计75关；重建双轴绕屏换门、升起横移五锯、回安全台开笼、四按钮柱洞及五层两段跳口/前后追锯/诱巨锯。精确1:1与全部主线未完成。"
if note not in catalog["meta"]["revision_notes"]: catalog["meta"]["revision_notes"].append(note)
baseline = baseline.replace("当前七十小关主要路线已实玩过门。", "当前七十五小关主要路线已实玩过门。")
baseline = re.sub(r"(\|\n)\n(?=\|)", r"\1", baseline)
if note not in baseline: baseline += "\n" + note + "\n"
write(research / "poki-loop-live-observations.json", source)
write(research / "poki-live-observations.json", obs)
write(reverse / "outputs/levels.json", catalog)
spec_path.write_text(spec); baseline_path.write_text(baseline)
notes = {
    "README.md": "第十五门原作/当前本地五关主路线通过，累计75；继续第十六门。精确1:1未完成。[循环门证据](../2026-11-20/only-one-door-reverse/research/poki-loop-live-observations.json)。",
    "01-architecture.md": "第十五门五套独立reference数据，配色#ab7050/#3d1e0f；无连续地板。覆盖双轴绕屏换门、右笼升五锯、回安全台开笼、四按钮柱洞和五层两段跳口/夹锯/诱巨锯。",
    "02-runtime.md": "wrap.periodic保留越界余量，水平绕回后补当帧落脚；可选airSpeed/airFriction维持旧关默认值。pitMorph可向上扩张topTarget开有底柱洞；sawResize只改半径。hatch为单向顶线，实体实心行仍挡跳，虚线按36像素三段8×4绘制。",
    "03-level-data.md": "pokiLoop五关分别定义机关；第四关四个324..432柱洞及四按钮，第二关五锯先竖升再横移；第五关上四洞各两次跳，后锯露左即返右，顶层590诱巨锯再右绕。180空中跑速猜测被路径对照推翻；第二/三关380仅当前拟合值，精确常量待验。",
    "04-running-and-testing.md": "[五关当前浏览器](../2026-11-20/only-one-door-replica/tests/poki-loop-browser.json)、[15组机关/错路/重开](../2026-11-20/only-one-door-replica/tests/poki-loop-fidelity-final.log)、[222路线](../2026-11-20/only-one-door-replica/tests/poki-loop-routes-final.log)。node tests/poki-loop-fidelity.js；ego-browser载tests/poki-loop-browser.mjs（TaskSpace11/p4）。[三段轨迹](../2026-11-20/only-one-door-reverse/research/poki-loop-physics-comparison.json)、[五幅地形](../2026-11-20/only-one-door-reverse/research/poki-loop-terrain-comparison.json)。不代表手机/精确1:1。",
    "05-research-and-release.md": "第十五门原作成功后继和当前本地浏览器确认五关主线；canonical75个poki_live_mechanic_and_solution，ready仍全false、真实总数仍null。第十六门原作已进入，未通关未重建。原作第三关去程跳输入与本地简化左行的分支一致性待验；继续主线及参数/前门支路/过门脸地图/手机。",
}
for name, text in notes.items():
    p = wiki / name
    value = p.read_text()
    if name == "README.md": value = value.replace("第十四门五关重建：70关", "第十五门五关重建：75关")
    if name == "03-level-data.md":
        value = value.replace("212个带`spec`、70个", "217个带`spec`、75个")
        value = value.replace("第一章前十四道门显式设置", "第一章前十五道门显式设置")
        value = value.replace("其余10个对象", "其余5个对象").replace("不会补这10项", "不会补这5项")
    if text not in value: value += "\n" + text + "\n"
    p.write_text(value)
print(json.dumps(dict(merged=[s["id"] for s in source["stages"]], observed_main_wins=75,
    local_counts=counts, next="1-16-1", ready_for_1_to_1=False), ensure_ascii=False))
