"""Synchronize measured source, current browser evidence and the six code Wiki pages."""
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
source = read(research / "poki-gravity-live-observations.json")
browser = read(replica / "tests/poki-gravity-browser.json")
assert len(browser["results"]) == 5 and all(r["end"] == "won" and r["completed"] for r in browser["results"])
assert read(replica / "tests/poki-gravity-fidelity-final.log")["count"] == 12
assert (replica / "tests/poki-gravity-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
counts = json.loads(subprocess.check_output(["node", "-e",
    "const a=require('./outputs/js/levels');console.log(JSON.stringify({count:a.length,"
    "reference:a.filter(x=>x.reference).length,spec:a.filter(x=>x.spec).length,"
    "missingChapter:a.filter(x=>!x.chapter).length,generated:a.filter(x=>x.generated).length}));"],
    cwd=replica, text=True))
assert counts == dict(count=222, reference=65, spec=207, missingChapter=15, generated=68)
fit = read(research / "poki-gravity-physics-comparison.json")
assert fit["selected"]["gravity"] == 8000 and fit["edge"]["selected"]["jumpSpeed"] == 800
terrain = read(research / "poki-gravity-terrain-comparison.json")
assert len(terrain["results"]) == 5
source["stages"][1]["geometry"]["left_inset"] = [30, 288, 36, 36]
source["stages"][1]["mechanic"].append(
    "Final-edge visible descent rises briefly before dropping. Comparing ordinary local input "
    "with no impulse and 565/800/880/1120 selects 800; the source collision/grace remains provisional."
) if not any("Final-edge visible" in s for s in source["stages"][1]["mechanic"]) else None
source["stages"][3]["geometry"]["hidden_left_ceiling_initially_visible"] = False
obs = read(research / "poki-live-observations.json")
raw = read(reverse / "outputs/levels.json")
spec_path, baseline_path = reverse / "outputs/level-spec.md", reverse / "outputs/poki-baseline.md"
spec, baseline = spec_path.read_text(), baseline_path.read_text()
names = ["翻转落脚后地面沉下，末顶块横推", "天花板收窄，末柱前开坑",
         "载顶台下降，向右重力追上升门", "左墙开新顶台，落回绕开下伸齿块",
         "六轮穿廊，右顶开洞后返程逃追锯"]
solutions = [
    "落地松按跳切重力，交替落脚215/280/420/490/630/700；跨过末顶横推块，再从右顶翻下进门。",
    "交替落脚145/220/296/400/505/580/第四顶台；沿顶台右跑到边缘再翻下，先落末柱再走进门。",
    "交替落脚125/230/338/448/555/660；搭末顶台在796下降到角色顶约228，松开方向并跳，向右重力撞入上升门。",
    "中央下出生处翻上绕左到166，下125，上左墙34；再下125回上196，经中央400/顶479/中央560/顶730，最后下右875进门。",
    "下廊交替翻转绕六个半埋锯，先移409/621再翻上；到875后回834上顶避开新洞。连续左跑交替翻转，最后约145翻下抢进门前坑左侧的门。",
]
failures = [
    "直走离开首台会坠落；只长按第一次翻转会从顶面缺口掉出；回踩中台会遇到其下降，末顶块会向左推。",
    "第二顶台变窄；最后不跑到边缘便翻下会落入新坑或落在柱前，无法沿原路线进门。",
    "末台刚到即向右发射会从门上方错过；等角色约287再发射又从门下方错过。",
    "落上左顶台靠齿块一侧会死；左墙触发后从最左顶直接往右跨缺口会向上坠死，需要下去再返回原左顶。",
    "下廊翻转位置错误会撞半埋锯；右侧891冲顶会穿过新洞坠死；上廊停顿会被追锯抓到，过早在门前翻下会落入坑内。",
]
errors = [
    "旧稿一整块地面和顶面，只在x360自动翻重力，缺多段翻转、沉台和末块横推。",
    "旧稿是三段地面和顶面刺，缺四个下伸顶台、五柱、缩顶和门前坑。",
    "旧稿固定位置上下自动翻转，缺悬空交错台、承载下降、门升高和横向重力。",
    "旧稿是平地顶面两组刺，缺中央双层出生、左墙触发、新顶台和下降齿块。",
    "旧稿只右走再左返且有一个锯，缺双廊六轮、右顶开洞、上廊追锯与门前坑。",
]
gap = ("精确1:1仍未完成：原碰撞盒、跑动/翻转动画、输入缓冲/离台宽限、"
       "机关触发顺序与边界、沉台/缩顶/升降/追锯速度与端点仍有重建参数；"
       "地形残余像素边缘与所有可选支路待验。前门缺失支路、恶魔脸/地图过渡、"
       "其余主线、真实总数及手机验证仍未完成。")
for i, stage in enumerate(source["stages"]):
    id_ = stage["id"]
    result = next(r for r in browser["results"] if r["id"] == id_)
    evidence = ["poki-live/thirteenth-door-raw/" + n for group in stage["evidence"].values() for n in group]
    evidence += ["../../only-one-door-replica/tests/" + n for n in result["images"].values()]
    evidence += ["../../only-one-door-replica/tests/" + n for n in [
        "poki-gravity-browser.json", "poki-gravity-fidelity-final.log", "poki-gravity-routes-final.log"]]
    evidence += ["poki-gravity-physics-comparison.json", "poki-gravity-terrain-comparison.json"]
    assert all((research / n).is_file() for n in evidence), id_
    stage["pending"] = [p.replace("; local rebuild not started.", ".") for p in stage["pending"]]
    stage.update(local_reconstruction_verified=True, ready_for_1_to_1=False,
        status="original-main-route-and-current-local-browser-verified; exact-fidelity-pending",
        local_evidence=evidence,
        local_validation_scope="当前浏览器主路线、12组错路/重开检查、源轨迹和五幅初始地形对照；非全支路精确1:1。")
    record = dict(id=id_, name=names[i], geometry=stage["geometry"], mechanic="；".join(stage["mechanic"]),
        solution=solutions[i], failure=failures[i], original_success_observed=True,
        original_failure_observed=True, replica_rebuilt=True, replica_browser_success=True,
        old_replica_error=errors[i], evidence=evidence, gap=gap,
        conformity_status="原作/当前本地主要路线通过；精确参数与支路待验。", ready_for_1_to_1=False)
    obs["levels"] = [o for o in obs["levels"] if o["id"] != id_] + [record]
    level = next(l for l in raw["levels"] if l["id"] == id_)
    level.update(spec_status="poki_live_mechanic_and_solution", objective=solutions[i], ready_for_1_to_1=False,
        source_version="指定Poki构建" + source["reference_build"] + "正常输入与可见Canvas；原引擎未读取。")
    g = stage["geometry"]
    level["layout"].update(coordinate_system="960x540可见像素测量，非原引擎碰撞边界。", geometry=g,
        relative_description=record["mechanic"],
        spawn=[g["idle_black_player"]["x"], g["idle_black_player"]["y"]],
        door=[g["door_outer"][k] for k in ("x", "y", "w", "h")])
    level["mechanics"] = [dict(description=m, basis="指定Poki正常实玩", trigger=None, timing=None) for m in stage["mechanic"]]
    level["solution_steps"], level["fail_conditions"] = [solutions[i]], [failures[i]]
    level["win_condition"] = "原作后继关独立确认。" if i < 4 else "原作已完成地图独立确认。"
    level["unverified"] = [gap] + stage["pending"]
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"] + [
        dict(source_id="POKI-LIVE", url=source["reference_url"], kind="browser_keyboard_and_pixels",
            retrieved_at=source["observed_at"], build_id=source["reference_build"],
            original_success_observed=True, screenshots=["research/" + n for n in evidence])]
    section = f"#### {id_}：{names[i]}\n\n指定[Poki]({source['reference_url']})构建`{source['reference_build']}`。\n\n"
    section += "**可见布局**：`" + json.dumps(g, ensure_ascii=False) + "`。\n\n"
    section += f"**主要解法**：{solutions[i]}\n\n**失败/阻挡**：{failures[i]}\n\n**旧稿问题**：{errors[i]}\n\n"
    section += "**证据**：" + "、".join(f"[记录{j+1}](../research/{e})" for j, e in enumerate(evidence)) + "。\n\n"
    section += f"**当前范围**：{gap} `ready_for_1_to_1=false`。\n\n"
    spec, changed = re.subn(r"(?ms)^#### " + re.escape(id_) + r"：.*?(?=^#{1,4} |\Z)", lambda _: section, spec, count=1)
    assert changed == 1
    baseline = re.sub(r"(?m)^\| " + re.escape(id_) + r" \|.*\n", "", baseline)
    baseline = baseline.replace("\n原作截图见",
        f"\n| {id_} | {record['mechanic']} | {errors[i]} | 原作/本地主要路线通过；精确参数与支路待验 |\n\n原作截图见", 1)
raw["meta"]["counts_by_status"] = dict(Counter(l["spec_status"] for l in raw["levels"]))
assert raw["meta"]["counts_by_status"]["poki_live_mechanic_and_solution"] == 65
next_work = "继续第十四门及指定Poki全部主线；补前门支路/参数、恶魔脸/地图过渡、真实全量计数和手机。"
obs["active_audit"] = dict(id="1-14-1", original_success_observed=False, replica_rebuilt=False, next=next_work)
obs["remaining_work"][0] = next_work
obs["replica_verification"].update(gravity_browser="../../only-one-door-replica/tests/poki-gravity-browser.json",
    gravity_fidelity="../../only-one-door-replica/tests/poki-gravity-fidelity-final.log",
    gravity_terrain="poki-gravity-terrain-comparison.json", gravity_physics="poki-gravity-physics-comparison.json")
source.update(status="original-five-main-routes-and-current-local-browser-verified; exact-fidelity-and-branches-pending",
    local_reconstruction_verified=True, ready_for_1_to_1=False,
    quality=dict(first_round="五关执行路线、浏览器主路线和错路检查。",
        comparison="普通翻转4000/8000/12000与边缘0/565/800/880/1120冲量对照，五幅地形RGB mask。",
        revisions="源图纠正左凸台高度/隐藏左顶台；移动承载浮点侧撞与坑底被拉回坑口修复；追锯同时左移下降。",
        second_round="当前五关浏览器过门、12组主路线/错路/重开、222路线与旧飞鸟/载锯回归。"))
note = "2026-11-24：第十三门五关原作/当前本地主要路线通过，累计65关；重建落地翻重力、沉台/缩顶、横向发射升门、左墙新顶台/下降齿块和六轮双廊追锯。精确1:1与全部主线未完成。"
if note not in raw["meta"]["revision_notes"]: raw["meta"]["revision_notes"].append(note)
baseline = baseline.replace("当前六十小关主要路线已实玩过门。", "当前六十五小关主要路线已实玩过门。")
baseline = re.sub(r"(\|\n)\n(?=\|)", r"\1", baseline)
if note not in baseline: baseline += "\n" + note + "\n"
write(research / "poki-gravity-live-observations.json", source)
write(research / "poki-live-observations.json", obs)
write(reverse / "outputs/levels.json", raw)
spec_path.write_text(spec); baseline_path.write_text(baseline)
notes = {
    "README.md": "第十三门五关原作/当前本地主要路线通过，累计65关；继续第十四门。仍未精确1:1。[重力证据](../2026-11-20/only-one-door-reverse/research/poki-gravity-live-observations.json)。",
    "01-architecture.md": "第十三门五套独立reference地图，按原作可见色#ea7851/#4a3b34；上下翻转渲染身体倒置，横向重力显示24x20跑动轮廓。初始隐藏齿块与左墙触发的新顶台分别建模，保留原始像素边缘差异。",
    "02-runtime.md": "gravityFlip仅对应关启用，普通松按跳按落地/候选离台宽限翻转；jumpImpulse朝新重力反向初速度，边缘可先抬起，支撑面会挡住冲量。gravityAxis支持横向重力和转碰撞盒，横向出界失败；moving平台只在实际移动时贴面，避免坑底按原平台id被拉回坑口。crusher.alive控制隐藏机关；move parallel支持追锯同时左移/下降。",
    "03-level-data.md": "pokiGravity声明第十三门五套屏幕测量数据。人11x29、横重力候选碰撞29x11，视觉24x20；run360/gravity8000/maxFall1120/jump800是当前重建，非已确认原常量。第二关左凸台30/288/36/36；第三关末台下降与门延迟上升；第四关左墙亮新台、齿块延迟下降；第五关六轮、顶洞、追锯和坑。",
    "04-running-and-testing.md": "重力[五关当前浏览器](../2026-11-20/only-one-door-replica/tests/poki-gravity-browser.json)、[12组错路/重开](../2026-11-20/only-one-door-replica/tests/poki-gravity-fidelity-final.log)、[222路线](../2026-11-20/only-one-door-replica/tests/poki-gravity-routes-final.log)；node tests/poki-gravity-fidelity.js、tests/poki-gravity-comparison.js；ego-browser nodejs -e加载tests/poki-gravity-browser.mjs。另有[轨迹对照](../2026-11-20/only-one-door-reverse/research/poki-gravity-physics-comparison.json)和[地形对照](../2026-11-20/only-one-door-reverse/research/poki-gravity-terrain-comparison.json)，不是全量精确1:1或手机实测。",
    "05-research-and-release.md": "第十三门原作五关只用正常输入/可见Canvas，后继关与完成地图独立确认；当前本地五关浏览器主路线与错路通过。输入未接收、HUD误排除角色等假阴性已纠正。canonical65项poki_live_mechanic_and_solution、ready全false、真实总数null，继续第十四门/全主线及未验参数/支路/手机。",
}
for name, text in notes.items():
    path = wiki / name; value = path.read_text()
    if name == "README.md": value = value.replace("第十二门五关重建：60关", "第十三门五关重建：65关")
    if name == "03-level-data.md":
        value = value.replace("202个带`spec`、60个", "207个带`spec`、65个")
        value = value.replace("第一章前十二道门显式设置", "第一章前十三道门显式设置")
        value = value.replace("其余20个对象", "其余15个对象").replace("不会补这20项", "不会补这15项")
    if text not in value: value += "\n" + text + "\n"
    path.write_text(value)
print(json.dumps(dict(merged=[s["id"] for s in source["stages"]], observed_main_wins=65,
    local_counts=counts, next="1-14-1", ready_for_1_to_1=False), ensure_ascii=False))
