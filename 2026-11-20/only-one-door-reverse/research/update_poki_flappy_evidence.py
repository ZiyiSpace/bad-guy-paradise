"""Merge source/main-route and current local evidence; preserve exact-fidelity gaps."""
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

reverse = Path(__file__).resolve().parents[1]
research = reverse / "research"
replica = reverse.parent / "only-one-door-replica"
wiki = reverse.parents[1] / "code-wiki"
read = lambda p: json.loads(p.read_text())
write = lambda p, v: p.write_text(json.dumps(v, ensure_ascii=False, indent=2) + "\n")
source = read(research / "poki-flappy-live-observations.json")
browser = read(replica / "tests/poki-flappy-browser.json")
assert len(browser["results"]) == 5 and all(r["end"] == "won" and r["completed"] for r in browser["results"])
assert len(read(replica / "tests/poki-flappy-fidelity-final.log")["checks"]) == 12
assert (replica / "tests/poki-flappy-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
counts = json.loads(subprocess.check_output(["node", "-e",
    "const a=require('./outputs/js/levels');console.log(JSON.stringify({count:a.length,"
    "reference:a.filter(x=>x.reference).length,spec:a.filter(x=>x.spec).length,"
    "missingChapter:a.filter(x=>!x.chapter).length,generated:a.filter(x=>x.generated).length}));"], cwd=replica, text=True))
assert counts == dict(count=222, reference=60, spec=202, missingChapter=20, generated=68)
fit = read(research / "poki-flappy-jump-comparison.json")
assert fit["selected"] == "fit-observed-transform-offset" and fit["candidates"][-1]["rmse_visible_y"] < 2
terrain = read(research / "poki-flappy-terrain-comparison.json")
assert len(terrain["results"]) == 5
names = ["飞向门台时出口抬高", "三次碰壁转向后回左门", "返程变慢夹刺且门再右移",
         "门换到左边再穿七管", "交替升高末按钮迎面左移"]
solutions = [
    "跳跃变鸟，反复松开再按拍翅飞过全空区；右门台上抬108，提前升高进入新门。",
    "碰右中按钮左转，从出生柱下绕回碰左下按钮；柱收回，飞往右上按钮再左转，返回左门。",
    "起飞自动向左，出生台缩成门底；碰左按钮折返，持续拍翅穿过渐慢且内收的上下刺，追到右移一格的门。",
    "从左穿过七组高低交替的72高缺口；右出口换到左边，碰右端按钮折返，按反序再穿七管回左门。",
    "先右下，再左中、右中、左上、右上逐次碰按钮升高；左中块升高，末右上块升高并迎面左移，碰它左转后飞入左上墙色区域内的门。"
]
failures = [
    "只长按跳只拍一次会掉下去；一直维持初始门高度会从抬高门台下方飞过。",
    "第一按钮飞行高度错误会掠过按钮；返程不从柱下穿过会被出生柱阻挡。",
    "折返后停拍翅会撞下刺；停在旧门位置会错过向右移动的门。",
    "固定高度飞行会卡在不同高度的管壁；只单程飞往右端不能进入已换到左边的门。",
    "按旧固定高度找最后一个右墙按钮，会错过升高并左移的按钮；左上墙色区域若被误建为整块实心墙会堵住正确过门路线。"
]
errors = [
    "旧稿是三块上升台和两次空中跳，缺全空飞行和门台抬高。",
    "旧稿只有左右大平台，缺三按钮转向和出生柱回缩。",
    "旧稿是地面三段刺，缺起飞向左、返程渐慢、上下内收刺和移门。",
    "旧稿是上升台阶，缺七管去返程和门换到左边。",
    "旧稿是从右下向左上走台阶，缺自动飞行、五按钮折返、升块和迎面移动按钮。"
]
gap = ("精确1:1仍未完成：按钮碰撞/缓转、飞鸟碰撞盒和动画、触发边界、末块运动、"
       "收刺与减速的精确常量/端点和门内墙色区域的非主线碰撞仍待验；"
       "先前门的缺失支路、恶魔脸/地图过渡、其余主线、真实总数和手机仍未验收。")
source["stages"][2]["geometry"]["left_button_block"] = dict(x=0, y=252, w=30, h=36)
source["stages"][3]["geometry"]["right_exit_base"] = dict(x=894, y=288, w=66, h=36)
source["stages"][3]["geometry"].pop("right_exit_backing", None)
source["stages"][4]["mechanic"].append(
    "Visible final-return records 906-915 show bird x65/y97 through x22/y78 inside the upper wall-colored area; treating the full colored rectangle as solid blocks the verified route."
) if not any("records 906-915" in s for s in source["stages"][4]["mechanic"]) else None
obs = read(research / "poki-live-observations.json")
raw = read(reverse / "outputs/levels.json")
spec = (reverse / "outputs/level-spec.md").read_text()
baseline = (reverse / "outputs/poki-baseline.md").read_text()
for i, stage in enumerate(source["stages"]):
    id_ = stage["id"]
    result = next(r for r in browser["results"] if r["id"] == id_)
    evidence = ["poki-live/twelfth-door-raw/" + name for group in stage["evidence"].values() for name in group]
    evidence += ["../../only-one-door-replica/tests/" + name for name in result["images"].values()]
    evidence += ["../../only-one-door-replica/tests/poki-flappy-browser.json",
                 "../../only-one-door-replica/tests/poki-flappy-fidelity-final.log",
                 "poki-flappy-jump-comparison.json", "poki-flappy-squeeze-comparison.json",
                 "poki-flappy-terrain-comparison.json"]
    assert all((research / name).is_file() for name in evidence), id_
    stage.update(local_reconstruction_verified=True, local_evidence=evidence,
        local_validation_scope="主要路线浏览器过门、12组分支、当前地形/拍翅/收刺对照；非所有支路与精确1:1。")
    record = dict(id=id_, name=names[i], geometry=stage["geometry"], mechanic="；".join(stage["mechanic"]),
        solution=solutions[i], failure=failures[i], original_success_observed=True,
        original_failure_observed=True, replica_rebuilt=True, replica_browser_success=True,
        old_replica_error=errors[i], evidence=evidence, gap=gap,
        conformity_status="原作/本地主要路线通过；精确参数与支路待验。", ready_for_1_to_1=False)
    obs["levels"] = [o for o in obs["levels"] if o["id"] != id_] + [record]
    level = next(l for l in raw["levels"] if l["id"] == id_)
    level.update(spec_status="poki_live_mechanic_and_solution", objective=solutions[i], ready_for_1_to_1=False,
        source_version="指定Poki构建" + source["reference_build"] + "正常输入与可见Canvas；原引擎未读取。")
    g = stage["geometry"]
    level["layout"].update(coordinate_system="960x540可见像素测量，非原引擎碰撞边界。",
        geometry=g, relative_description=record["mechanic"],
        spawn=[g["idle_black_player"]["x"], g["idle_black_player"]["y"]],
        door=[g["door_outer"][k] for k in ("x", "y", "w", "h")])
    level["mechanics"] = [dict(description=m, basis="指定Poki正常实玩", trigger=None, timing=None) for m in stage["mechanic"]]
    level["solution_steps"], level["fail_conditions"] = [solutions[i]], [failures[i]]
    level["win_condition"] = "原作后继关独立确认。" if i < 4 else "回地图，再正常输入进入第十三门首关。"
    level["unverified"] = [gap] + stage["pending"]
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"] + [
        dict(source_id="POKI-LIVE", url=source["reference_url"], kind="browser_keyboard_and_pixels",
            retrieved_at=source["observed_at"], build_id=source["reference_build"],
            original_success_observed=True, screenshots=["research/" + name for name in evidence])]
    section = f"#### {id_}：{names[i]}\n\n指定[Poki]({source['reference_url']})构建`{source['reference_build']}`。\n\n"
    section += "**可见布局**：`" + json.dumps(g, ensure_ascii=False) + "`。\n\n"
    section += f"**主要解法**：{solutions[i]}\n\n**失败/阻挡**：{failures[i]}\n\n**旧稿问题**：{errors[i]}\n\n"
    section += "**证据**：" + "、".join(f"[记录{j+1}](../research/{e})" for j, e in enumerate(evidence)) + "。\n\n"
    section += f"**当前范围**：{gap} `ready_for_1_to_1=false`。\n\n"
    spec, changed = re.subn(r"(?ms)^#### " + re.escape(id_) + r"：.*?(?=^#{1,4} |\Z)", lambda _: section, spec, count=1)
    assert changed == 1
    baseline = re.sub(r"(?m)^\| " + re.escape(id_) + r" \|.*\n", "", baseline)
    baseline = baseline.replace("\n原作截图见", f"\n| {id_} | {record['mechanic']} | {errors[i]} | 原作/本地主要路线通过；精确参数与支路待验 |\n\n原作截图见", 1)
raw["meta"]["counts_by_status"] = dict(Counter(l["spec_status"] for l in raw["levels"]))
assert raw["meta"]["counts_by_status"]["poki_live_mechanic_and_solution"] == 60
next_work = "继续第十三门及指定Poki全部主线；补前面门缺失支路与参数、恶魔脸/地图、真实全量计数和手机。"
obs["active_audit"] = dict(id="1-13-1", original_success_observed=False, replica_rebuilt=False, next=next_work)
obs["remaining_work"][0] = next_work
obs["replica_verification"].update(flappy_browser="../../only-one-door-replica/tests/poki-flappy-browser.json",
    flappy_fidelity="../../only-one-door-replica/tests/poki-flappy-fidelity-final.log",
    flappy_terrain="poki-flappy-terrain-comparison.json", flappy_jump="poki-flappy-jump-comparison.json")
source["status"] = "original-five-stage-main-routes-and-local-browser-verified; exact-fidelity-and-branches-pending"
source["quality"].update(local_verification="五关可见浏览器过门、12组分支、222路线；拍翅/收刺与初始地形对照。",
    local_comparison="变鸟偏移5→10，拍翅拟合误差18.12→1.63；收刺16→32与延迟渐慢使可见带边误差38.83→0.37。原常量未确认。",
    local_second_round="修正按钮像素轮廓、阶梯刺、右端门台宽度和第五关门内墙色区域后，当前浏览器过门；旧机关回归通过。")
note = "2026-11-24：第十二门五关主要机关与路线按指定Poki实玩重建，累计60关来源/本地主要路线通过。新增自动飞鸟、无限松按拍翅、按钮折返、抬高出口、渐慢内收刺、七管去返、交替升块及末按钮迎面移动；精确1:1和全主线仍未完成。"
if note not in raw["meta"]["revision_notes"]: raw["meta"]["revision_notes"].append(note)
baseline = baseline.replace("当前五十五小关主要路线已实玩过门。", "当前六十小关主要路线已实玩过门。")
baseline = re.sub(r"(\|\n)\n(?=\|)", r"\1", baseline)
if note not in baseline: baseline += "\n" + note + "\n"
write(research / "poki-flappy-live-observations.json", source)
write(research / "poki-live-observations.json", obs)
write(reverse / "outputs/levels.json", raw)
(reverse / "outputs/level-spec.md").write_text(spec)
(reverse / "outputs/poki-baseline.md").write_text(baseline)
jump_fit = read(research / "poki-flappy-jump-fit.json")
jump_fit["local_validation_pending"] = False
jump_fit["local_comparison"] = "poki-flappy-jump-comparison.json"
write(research / "poki-flappy-jump-fit.json", jump_fit)
notes = {
    "README.md": "第十二门五关原作与当前本地主要路线通过，累计60关；继续第十三门。精确1:1仍有参数、支路和全主线缺口。[飞鸟证据](../2026-11-20/only-one-door-reverse/research/poki-flappy-live-observations.json)。",
    "01-architecture.md": "第十二门reference渲染用像素鸟、阶梯按钮和可见刺带横截面；拍翅没有旧空中跳灰尘。第五关左上墙色区域可供原作末返程飞入，使用referenceDecorations表达其可见色块，非主线碰撞尚待核实。",
    "02-runtime.md": "flight仅在对应关启用：初次跳变鸟、自动横飞、每次松按无限flap；flightbutton按圆与角色矩形接触触发flightTurn，attachTo跟随末块。flightSlow逐渐缩放位移，原规则未精标；platformResize可指定w或h。重开恢复鸟状态、按钮、列和门。",
    "03-level-data.md": "pokiFlappy配置第十二门五套独立地图。出生人11x29、鸟20x24；跑速333.333、重力11835.697与拍翅1043.152来自可见y(x)重建，每步补半隐式积分偏差。第三关收刺32、减速延迟0.4及端点，第四关右门台894/288/66/36，第五关末块x714均保留重建而非原常量标记。",
    "04-running-and-testing.md": "飞鸟[当前五关浏览器](../2026-11-20/only-one-door-replica/tests/poki-flappy-browser.json)、[12组分支](../2026-11-20/only-one-door-replica/tests/poki-flappy-fidelity-final.log)、[222路线](../2026-11-20/only-one-door-replica/tests/poki-flappy-routes-final.log)通过；node tests/poki-flappy-fidelity.js，ego-browser nodejs < tests/poki-flappy-browser.mjs。[拍翅对照](../2026-11-20/only-one-door-reverse/research/poki-flappy-jump-comparison.json)、[收刺对照](../2026-11-20/only-one-door-reverse/research/poki-flappy-squeeze-comparison.json)、[地形像素](../2026-11-20/only-one-door-reverse/research/poki-flappy-terrain-comparison.json)不等于全游戏评分。不是手机实测。",
    "05-research-and-release.md": "第十二门原作五关以正常按键与可见Canvas证明主要路线，后继图及地图后进入第十三门独立确认成功；修正检测器的假失败、变鸟偏移假反转及末块移动导致的状态标签滞后。canonical当前60个poki_live_mechanic_and_solution；ready全false、真实总数仍null，墓碑210是死亡计数。"
}
for name, text in notes.items():
    path = wiki / name
    value = path.read_text()
    if name == "README.md": value = value.replace("第十一门五关重建：55关", "第十二门五关重建：60关")
    if name == "03-level-data.md":
        value = value.replace("197个带`spec`、55个", "202个带`spec`、60个")
        value = value.replace("第一章前十一道门显式设置", "第一章前十二道门显式设置")
        value = value.replace("其余25个对象", "其余20个对象").replace("不会补这25项", "不会补这20项")
    if text not in value: value += "\n" + text + "\n"
    path.write_text(value)
print(json.dumps(dict(merged=[s["id"] for s in source["stages"]], observed_main_wins=60,
    local_counts=counts, next="1-13-1", ready_for_1_to_1=False), ensure_ascii=False))
