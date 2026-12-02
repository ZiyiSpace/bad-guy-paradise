"""Merge chapter fourteen's observed routes and current local verification."""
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
source = read(research / "poki-platform-changes-live-observations.json")
browser = read(replica / "tests/poki-changing-browser.json")
assert len(browser["results"]) == 5 and all(r["end"] == "won" and r["completed"] for r in browser["results"])
assert read(replica / "tests/poki-changing-fidelity-final.log")["count"] == 13
assert (replica / "tests/poki-changing-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
counts = json.loads(subprocess.check_output(["node", "-e",
    "const a=require('./outputs/js/levels');console.log(JSON.stringify({count:a.length,"
    "reference:a.filter(x=>x.reference).length,spec:a.filter(x=>x.spec).length,"
    "missingChapter:a.filter(x=>!x.chapter).length,generated:a.filter(x=>x.generated).length}));"],
    cwd=replica, text=True))
assert counts == dict(count=222, reference=70, spec=212, missingChapter=10, generated=68)
terrain = read(research / "poki-changing-terrain-comparison.json")
fit = read(research / "poki-changing-physics-comparison.json")
assert len(terrain["results"]) == 5 and len(fit["results"]) == 4
assert fit["results"][1]["selected"]["gravity"] == 1350
assert fit["results"][2]["selected"]["runSpeed"] == 800
source["stages"][2]["geometry"].update(
    ceiling=[30, 0, 900, 72], left_inset=[30, 144, 38, 288],
    lower_left_inset=[30, 432, 36, 108], lower_right_inset=[894, 432, 36, 108],
    upper_saw=dict(initial_center_approximately=[984, 162], radius_approximately=36))
source["stages"][3]["geometry"].update(ceiling=[30, 0, 900, 36],
    door_outer=[462, 468, 36, 36], door_initially_visible_inside_saw=True)
correction = ("The frozen initial 14-4 screenshot visibly contains the grey door in the giant saw's center. "
    "An assumed initially hidden door was disproved and removed locally; the saw and missing support still block entry.")
source["stages"][3].setdefault("observation_corrections", [])
if correction not in source["stages"][3]["observation_corrections"]:
    source["stages"][3]["observation_corrections"].append(correction)
source["stages"][3]["mechanic"] = [
    s.replace("and ultimately the door", "around the already visible center door")
    for s in source["stages"][3]["mechanic"]]
obs = read(research / "poki-live-observations.json")
raw = read(reverse / "outputs/levels.json")
spec_path, baseline_path = reverse / "outputs/level-spec.md", reverse / "outputs/poki-baseline.md"
spec, baseline = spec_path.read_text(), baseline_path.read_text()
names = ["弹上右侧后折返，连跳三刺和暗洞", "侧柱沉下，避升降锯再跳消失台",
    "按钮减速追锯，右端按钮才开回程洞", "慢落中按右左右右，缩锯露出底门",
    "五跳下阶，再换乘五块独立平台回门"]
solutions = [
    "下层右跑约428跳暗刺；右条自动弹起，升段早左转落上层。约605跳上刺，约491跳暗洞，约170再跳门前刺。",
    "跳隐藏左柱，落地再跳右到414折回约203，搭新升台。角色顶约200时右跳离开三锯、再回左236；跳第二右升台，等顶约200先原地跳到顶小于75，再向右落门台。",
    "上层中央按钮立即左返，从左洞落中层；中层跑动变快，跳642刺，按右端按钮再返回左洞；落下层往右跨下层按钮与追锯进门。",
    "从顶块右走接右墙第一按钮，左到第二、右到第三，在右墙继续下降按第四；再左回中央慢落到底门。",
    "五次左短跳下阶，等待台阶下沉落A；B升起穿过A换乘。B顶约125时右跳到244落C，C将出左墙时保持164落D；D升停72，等E露出210以右的悬出部分再右跳，搭E到762后右走离台落门。",
]
failures = [
    "直跑撞下层暗刺；弹起太晚左转上不去；漏最后一次跳会撞门前暗刺。",
    "直接落中央撞刺；一直搭左台会被三锯杀；末升台消失，过早横跳撞门台底面会错失出口。",
    "按钮后不及时返左被追锯追上；中层中央按钮不能开第二洞，必须到右端。",
    "左先或来回交替三次的路线不足；等待不会自动移除锯，未完成按钮顺序落中央仍失败。",
    "近门早跳失败；不下阶错过A；留在C被送入左墙；E尚未露出右悬出部分就跳会掉下。",
]
old = ["旧稿直接上层出生，只有塌块与一刺，缺弹起、三刺和暗洞。",
    "旧稿普通上坡台阶，缺隐藏双柱、升台三锯、两次右升台和缩台。",
    "旧稿三层往右落，缺按钮减速、追锯、右端开洞和逐层折返。",
    "旧稿平地等待计时缩锯，缺慢落高速横移和右左右右四按钮。",
    "旧稿普通上坡台阶，缺五跳下阶及A/B/C/D/E五台换乘。"]
gap = ("精确1:1仍未完成：碰撞盒、输入缓冲/离台宽限、动画、按钮触发域、升降/横移/缩台/锯的速度端点与全部支路仍待校准。"
    "轨迹对照中第一关360候选比当前400在单个下跳片段更贴近，但上层避刺仍使用400；第五关残余轨迹误差约7像素。"
    "静态地形IoU约0.971..0.995仅覆盖初始形状；其余主线、前门支路、恶魔脸/地图、真实全量计数和手机尚未验收。")
for i, stage in enumerate(source["stages"]):
    id_ = stage["id"]
    result = next(r for r in browser["results"] if r["id"] == id_)
    evidence = ["poki-live/fourteenth-door-raw/" + n for group in stage["evidence"].values() for n in group]
    evidence += ["../../only-one-door-replica/tests/" + n for n in result["images"].values()]
    evidence += ["../../only-one-door-replica/tests/" + n for n in [
        "poki-changing-browser.json", "poki-changing-fidelity-final.log", "poki-changing-routes-final.log"]]
    evidence += ["poki-changing-physics-comparison.json", "poki-changing-terrain-comparison.json"]
    assert all((research / n).is_file() for n in evidence), id_
    stage.update(local_reconstruction_verified=True, ready_for_1_to_1=False,
        status="original-main-route-and-current-local-browser-verified; exact-fidelity-pending",
        local_evidence=evidence, local_validation_scope="当前浏览器五关主路线、13组错路/重开与222路线回归；非精确1:1。")
    stage["pending"] = [gap]
    record = dict(id=id_, name=names[i], geometry=stage["geometry"], mechanic="；".join(stage["mechanic"]),
        solution=solutions[i], failure=failures[i], original_success_observed=True,
        original_failure_observed=True, replica_rebuilt=True, replica_browser_success=True,
        old_replica_error=old[i], evidence=evidence, gap=gap,
        conformity_status="原作/当前本地主要路线通过；精确参数与支路待验。", ready_for_1_to_1=False)
    obs["levels"] = [o for o in obs["levels"] if o["id"] != id_] + [record]
    level = next(l for l in raw["levels"] if l["id"] == id_)
    level.update(spec_status="poki_live_mechanic_and_solution", objective=solutions[i], ready_for_1_to_1=False,
        source_version="指定Poki构建" + source["reference_build"] + "正常输入与可见Canvas；原引擎未读取。")
    g = stage["geometry"]
    level["layout"].update(coordinate_system="960x540可见像素测量，非原引擎碰撞边界。",
        geometry=g, relative_description=record["mechanic"], spawn=g["idle_black_player"][:2],
        door=g.get("door_outer", g.get("revealed_center_door_approximately")))
    level["mechanics"] = [dict(description=m, basis="指定Poki正常实玩", trigger=None, timing=None) for m in stage["mechanic"]]
    level["solution_steps"], level["fail_conditions"] = [solutions[i]], [failures[i]]
    level["win_condition"] = "原作后继关/完成地图独立确认；本地当前浏览器过门和存档确认。"
    level["unverified"] = [gap]
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"] + [
        dict(source_id="POKI-LIVE", url=source["reference_url"], kind="browser_keyboard_and_pixels",
            retrieved_at=source["observed_at"], build_id=source["reference_build"],
            original_success_observed=True, screenshots=["research/" + n for n in evidence])]
    section = f"#### {id_}：{names[i]}\n\n指定[Poki]({source['reference_url']})构建`{source['reference_build']}`。\n\n"
    section += "**可见布局**：`" + json.dumps(g, ensure_ascii=False) + "`。\n\n"
    section += f"**主要解法**：{solutions[i]}\n\n**失败/阻挡**：{failures[i]}\n\n**旧稿问题**：{old[i]}\n\n"
    section += "**证据**：" + "、".join(f"[记录{j+1}](../research/{e})" for j, e in enumerate(evidence)) + "。\n\n"
    section += f"**当前范围**：{gap} `ready_for_1_to_1=false`。\n\n"
    spec, changed = re.subn(r"(?ms)^#### " + re.escape(id_) + r"：.*?(?=^#{1,4} |\Z)", lambda _: section, spec, count=1)
    assert changed == 1
    baseline = re.sub(r"(?m)^\| " + re.escape(id_) + r" \|.*\n", "", baseline)
    baseline = baseline.replace("\n原作截图见",
        f"\n| {id_} | {record['mechanic']} | {old[i]} | 原作/本地主要路线通过；精确参数与支路待验 |\n\n原作截图见", 1)
raw["meta"]["counts_by_status"] = dict(Counter(l["spec_status"] for l in raw["levels"]))
assert raw["meta"]["counts_by_status"]["poki_live_mechanic_and_solution"] == 70
next_work = "继续第十五门及指定Poki全部主线；补前门支路/参数、恶魔脸/地图、真实全量计数和手机。"
obs["active_audit"] = dict(id="1-15-1", original_success_observed=False, replica_rebuilt=False, next=next_work)
obs["remaining_work"][0] = next_work
obs["replica_verification"].update(changing_browser="../../only-one-door-replica/tests/poki-changing-browser.json",
    changing_fidelity="../../only-one-door-replica/tests/poki-changing-fidelity-final.log",
    changing_terrain="poki-changing-terrain-comparison.json", changing_physics="poki-changing-physics-comparison.json")
source.update(status="original-five-main-routes-and-current-local-browser-verified; exact-fidelity-and-branches-pending",
    local_reconstruction_verified=True, ready_for_1_to_1=False, next=next_work,
    quality=dict(first_round="初稿输入路线与错路检查，发现减速后跳程和移动台侧撞问题。",
        comparison="四段源跳跃轨迹候选对照、五幅RGB地形mask和追锯连续图；纠正14-4门起初可见。",
        revisions="分离升速/落速限制，校正中层加速/追锯，补墙/天花板，移动单向台按上一帧顶面换乘，缩台居中。",
        second_round="当前五关浏览器过门/存档、13组错路与重开、222路线和重力/弹簧/传送回归。"))
note = "2026-11-24：第十四门五关原作/当前本地主要路线通过，累计70关；重建三刺弹起、升台三锯/缩台、按钮变速追锯、慢落四按钮及五台换乘。精确1:1与全部主线未完成。"
if note not in raw["meta"]["revision_notes"]: raw["meta"]["revision_notes"].append(note)
baseline = baseline.replace("当前六十五小关主要路线已实玩过门。", "当前七十小关主要路线已实玩过门。")
baseline = re.sub(r"(\|\n)\n(?=\|)", r"\1", baseline)
if note not in baseline: baseline += "\n" + note + "\n"
write(research / "poki-platform-changes-live-observations.json", source)
write(research / "poki-live-observations.json", obs)
write(reverse / "outputs/levels.json", raw)
spec_path.write_text(spec); baseline_path.write_text(baseline)
notes = {
    "README.md": "第十四门原作/本地五关主路线通过，累计70；继续第十五门。精确1:1未完成。[平台变化证据](../2026-11-20/only-one-door-reverse/research/poki-platform-changes-live-observations.json)。",
    "01-architecture.md": "第十四门五套独立reference图，颜色#cd7748/#40322b；五台是A下横移/B左升/C中横移/D左升/E上右移，绝不把同一台转方向代替换乘。14-4初始图已见中心灰门，门始终可见，巨锯及缺承载阻挡。",
    "02-runtime.md": "physics动作可改跑速；maxRise和maxFall分开，fullJump可忽略松开削跳。oneWay碰撞用contactVy与上一帧台顶，避免先处理下沉台阶清零vy后无法换乘。platformResize centered保持几何中心；按钮hitBox允许可见轮廓与触发区分开。浏览器路线结束立即还原step和松输入，避免后台无限累积trace。",
    "03-level-data.md": "pokiChanging五关：1弹起+三刺+暗洞；2双柱/升台三锯/两右台/缩台；3按钮后180慢跑、落中层800快跑、下层400及追锯；4高速1080/慢落90和右左右右；5短跳重力12000及五台换乘。参数为当前重建，第一关下跳360候选略胜当前400，精确值仍待验。",
    "04-running-and-testing.md": "[当前五关浏览器](../2026-11-20/only-one-door-replica/tests/poki-changing-browser.json)、[13组主线/错路/重开](../2026-11-20/only-one-door-replica/tests/poki-changing-fidelity-final.log)、[222路线](../2026-11-20/only-one-door-replica/tests/poki-changing-routes-final.log)。node tests/poki-changing-fidelity.js；ego-browser载tests/poki-changing-browser.mjs（TaskSpace11/p4）。[四段轨迹](../2026-11-20/only-one-door-reverse/research/poki-changing-physics-comparison.json)、[五幅地形](../2026-11-20/only-one-door-reverse/research/poki-changing-terrain-comparison.json)。不代表手机/全分支精确1:1。",
    "05-research-and-release.md": "第十四门原作后继/完成地图和当前本地浏览器均确认主线；canonical70个poki_live_mechanic_and_solution，ready仍全false，真实总数仍null。追锯/14-4门可见性曾推翻初稿；本地13错路/重开、222回归通过。继续指定Poki第十五门和所有主线、未验分支/参数/手机。",
}
for name, text in notes.items():
    path = wiki / name
    value = path.read_text()
    if name == "README.md": value = value.replace("第十三门五关重建：65关", "第十四门五关重建：70关")
    if name == "03-level-data.md":
        value = value.replace("207个带`spec`、65个", "212个带`spec`、70个")
        value = value.replace("第一章前十三道门显式设置", "第一章前十四道门显式设置")
        value = value.replace("其余15个对象", "其余10个对象").replace("不会补这15项", "不会补这10项")
    if text not in value: value += "\n" + text + "\n"
    path.write_text(value)
print(json.dumps(dict(merged=[s["id"] for s in source["stages"]], observed_main_wins=70,
    local_counts=counts, next="1-15-1", ready_for_1_to_1=False), ensure_ascii=False))
