"""Merge source finale records only after current-browser and negative checks."""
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
write = lambda p, data: p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
source = read(research / "poki-finale-live-observations.json")
browser = read(replica / "tests/poki-finale-browser.json")
negative = read(replica / "tests/poki-finale-browser-negative.json")
assert len(browser["results"]) == 5
assert all(r["end"] == "won" and r["completed"] for r in browser["results"])
assert browser["results"][0]["frames"][-1]["door"]["x"] == 30
assert browser["results"][2]["frames"][-1]["portals"][1]["uses"] == 3
assert all(s["fired"] for s in browser["results"][3]["frames"][-1]["sensors"])
assert len(negative["results"]) == 5
assert all(r["end"] == "dead" and r["restart"]["id"] == r["id"] for r in negative["results"])
assert negative["gateway"]["end"] == "won" and negative["gateway"]["menuVisible"]
assert not negative["gateway"]["postNumbered"] and negative["gateway"]["numberedCount"] == 222
assert read(replica / "tests/poki-finale-fidelity-final.log")["count"] == 16
assert (replica / "tests/poki-finale-all-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
terrain = read(research / "poki-finale-terrain-comparison.json")
assert len(terrain["results"]) == 5 and terrain["results"][1]["terrain_iou"] > 0.98
counts = json.loads(subprocess.check_output(["node", "-e",
    "const a=require('./outputs/js/levels');console.log(JSON.stringify({count:a.length,"
    "reference:a.filter(l=>l.reference).length,spec:a.filter(l=>l.spec).length,"
    "missingChapter:a.filter(l=>!l.chapter).length,generated:a.filter(l=>l.generated).length}));"],
    cwd=replica, text=True))
assert counts == dict(count=222, reference=80, spec=222, missingChapter=0, generated=68)
for name in ["loop", "portals", "springs", "gravity", "changing"]:
    data = read(replica / f"tests/poki-finale-{name}-regression.log")
    assert data.get("count", len(data.get("results", []))) > 0

solutions = [
    "走近200诱双锯，退到128外起跳并在左阶梯等回锯；再跳避回锯，向右跑过顶刺波进786传送门，回出生后再诱门左移；左返128起跳跨66..102新坑，进30左门。",
    "早跳第一切口，被210柱回推后再跳；跨282切口，498柱回推时切口已填回；近627反向跳诱606落块和714柱，等填回后跳642..714；822附近再跳入894移后门。",
    "左地面三段跳，上246升台自动弹起到318长台；跳462缺口，分跳144/108/72隐形台进上门；追468移动底门，三次下落到435/543/651后右进858出口。",
    "上下翻重力绕横梁，按下228、上336、下840、上228、下444、上606；回程绕开246顶刺，444两侧新刺通过原地绕屏直落按钮；绕过最后上下大锯，等间隙再绕屏下落到894门槽。",
    "右行逐个踩六凸钮，移动变慢、抖屏增强；出口移到30左边后立即左返，赶在右侧巨大锯齿压墙前进门；进入未编号景色门场景，拒绝传送后走左紫门回选关。",
]
failures = [
    "最低顶下跳不过地锯；门移位后必须返左跨新坑，本地禁止移动门掠过身体就提前通关。",
    "直走掉102切口；横推柱、606额外落块与门原支撑开坑需等待或重跳。",
    "第一、二圆点可直走，第三附近地面接触致死；离开上门后一直向右会错过移动下门。",
    "未按六钮不能走通；下侧横走444前新刺致死；本地延长最后等待到0.82秒会撞返回上锯。",
    "门左移后继续右行会被巨大锯齿追上。",
]
old = [
    "旧稿只有平地、一个静态锯和移门，缺低顶四级阶梯、两锯、顶刺波、传送返程及新坑。",
    "旧稿两块碎地和短暂藏门，缺矩形台五次切口、三柱横推、填回、扩坑和右移出口。",
    "旧稿三浮台与直接右传送，缺地面标记区别、升台连续弹跳、隐形三阶和反复追移动下门。",
    "旧稿平地顶板及一次自动翻重力，缺绕屏横梁、六钮链、新刺和门槽追锯。",
    "旧稿开场从右向左跨三刺，缺从左开始六钮减速抖屏、临末移门、巨型压墙和景色门后继。",
]
gap = (
    "主机关与本地主要路线已通过，精确1:1仍未完成。16-1原作成功仍是三段连续记录，整段重录待补；"
    "16-2本地采用明确等待及填回时序，原作横推的两种时机、额外落块和门速度需标定；"
    "16-3升台一侧碰撞、隐形台边界和下门轨迹未精确量取；"
    "16-4锯端点/周期、末门柱缩去方式与源画面108高可见头部尚有差异，本地最后等0.3秒，原作等24采样帧，二者不得写成相同参数；"
    "16-5当前只降低跑速，原作是否整体时间缩放、巨型轮廓、抖屏和门动画未标定；"
    "未编号结尾返回的是本地选关，原作地图/恶魔眼动画尚未完整复刻。剩余PartII及后续主线、全量清点、前门支路和手机未验收。"
)
audit = read(research / "poki-live-observations.json")
catalog = read(reverse / "outputs/levels.json")
spec_path, baseline_path = reverse / "outputs/level-spec.md", reverse / "outputs/poki-baseline.md"
spec, baseline = spec_path.read_text(), baseline_path.read_text()
def files(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [s for item in value for s in files(item)]
    return []

for i, stage in enumerate(source["stages"]):
    id_ = stage["id"]
    result = next(r for r in browser["results"] if r["id"] == id_)
    evidence = ["poki-live/sixteenth-door-raw/" + f for key in
        ["success", "segmented_success", "independent_successor", "failures"] for f in files(stage.get(key, []))]
    evidence += ["../../only-one-door-replica/tests/" + f for f in result["images"].values()]
    evidence += ["../../only-one-door-replica/tests/" + f for f in [
        "poki-finale-browser.json", "poki-finale-browser-negative.json",
        "poki-finale-fidelity-final.log", "poki-finale-all-routes-final.log"]]
    evidence += ["poki-finale-terrain-comparison.json"]
    assert all((research / f).is_file() for f in evidence), id_
    stage.update(local_reconstruction_verified=True, ready_for_1_to_1=False,
        status="original-route-and-current-local-browser-main-route-verified; exact-fidelity-pending",
        local_evidence=evidence, local_validation_scope="五关当前浏览器主线、错路及键盘重开、16项机关检查、222路线、结尾与原始RGB对照。",
        remaining_local_gaps=gap)
    stage["pending"] = [gap] + [p for p in stage.get("pending", []) if p != gap and
        "rebuild and verify" not in p.lower() and "reconstruct and verify" not in p.lower()]
    record = dict(id=id_, name=stage["name"], geometry=stage["geometry"],
        mechanic="；".join(stage["mechanic"]), solution=solutions[i], failure=failures[i],
        old_replica_error=old[i], original_success_observed=True, original_failure_observed=True,
        replica_rebuilt=True, replica_browser_success=True, evidence=evidence, gap=gap,
        conformity_status="原作/本地主要路线通过；精确参数与支路待验。", ready_for_1_to_1=False)
    audit["levels"] = [r for r in audit["levels"] if r["id"] != id_] + [record]
    item = next(l for l in catalog["levels"] if l["id"] == id_)
    item.update(spec_status="poki_live_mechanic_and_solution", objective=solutions[i],
        ready_for_1_to_1=False, source_version="指定Poki构建"+source["reference_build"]+"正常输入与可见像素；原引擎未读取。",
        solution_steps=[solutions[i]], fail_conditions=[failures[i]], unverified=[gap],
        retry_rules="本地当前浏览器R/重开恢复初始机关；原作完整重试规则仍待全分支标定。",
        win_condition="原作独立后继确认；当前本地浏览器实际进门和存档确认。")
    item["layout"].update(coordinate_system="960x540可见像素测量，非原引擎碰撞边界。",
        geometry=stage["geometry"], relative_description=record["mechanic"])
    item["mechanics"] = [dict(description=record["mechanic"], basis="指定原作普通输入与可见Canvas、独立攻略对照",
        trigger=None, timing=None)]
    item["evidence"] = [e for e in item["evidence"] if e.get("source_id") != "POKI-LIVE"] + [
        dict(source_id="POKI-LIVE", url=source["reference_url"], kind="browser_keyboard_and_pixels",
            retrieved_at=source["observed_at"], build_id=source["reference_build"],
            original_success_observed=True, screenshots=["research/"+e for e in evidence])]
    section = f"#### {id_}：{stage['name']}\n\n"
    section += f"指定[Poki]({source['reference_url']})构建`{source['reference_build']}`。\n\n"
    section += "**可见布局**：`"+json.dumps(stage["geometry"],ensure_ascii=False)+"`。\n\n"
    section += f"**主要解法**：{solutions[i]}\n\n**失败/阻挡**：{failures[i]}\n\n**旧稿问题**：{old[i]}\n\n"
    section += "**证据**："+ "、".join(f"[记录{n+1}](../research/{e})" for n,e in enumerate(evidence))+"。\n\n"
    section += f"**当前范围**：{gap} `ready_for_1_to_1=false`。\n\n"
    spec, count = re.subn(r"(?ms)^#### "+re.escape(id_)+r"：.*?(?=^#{1,4} |\Z)",lambda _:section,spec,count=1)
    assert count == 1
    baseline = re.sub(r"(?m)^\| "+re.escape(id_)+r" \|.*\n","",baseline)
    baseline = baseline.replace("\n原作截图见",
        f"\n| {id_} | {solutions[i]} | {old[i]} | 主路线通过，精确时序/碰撞仍有差异 |\n\n原作截图见",1)

next_work = "补16-1整段原作录像；继续PartII及指定Poki其余主线，标定已知差异/前门支路、地图与脸、真实全量计数和手机。"
audit["active_audit"] = dict(id="post-1-16-map", original_success_observed=True,
    replica_rebuilt=True, pending_source_evidence="poki-finale-live-observations.json", next=next_work)
audit["remaining_work"][0] = next_work
audit["replica_verification"].update(finale_browser="../../only-one-door-replica/tests/poki-finale-browser.json",
    finale_negative="../../only-one-door-replica/tests/poki-finale-browser-negative.json",
    finale_fidelity="../../only-one-door-replica/tests/poki-finale-fidelity-final.log",
    finale_terrain="poki-finale-terrain-comparison.json")
source.update(status="five-original-routes-and-current-local-main-routes-verified; exact-fidelity-pending",
    local_reconstruction_verified=True, ready_for_1_to_1=False, next=next_work,
    local_remaining_gaps=gap)
source["post_finale"].update(local_main_route_verified=True,
    local_evidence="../../only-one-door-replica/tests/poki-finale-browser-negative.json",
    pending="原作地图/眼动画、门拒绝触发与紫门转场仍未精确复刻。")
source["quality"].update(
    local_first_round="替换五个旧模板；路线检查发现柱推回坑、升台追上空中玩家的误穿、门移动途中提前胜利与最后门槽时序。",
    local_comparison="原作成功/错路和RGB轮廓对照；第二关旧初始柱脚/支撑多出22054像素，修正后重验。浏览器旧缓存记录被判无效并重跑当前版本。",
    local_revisions="修升台相对顶面碰撞、方形传送接触、移门锁；六钮逐次揭示、原地绕刺；结尾留在未编号场景回本地选关。",
    local_second_round="当前五关浏览器主线/存档、五个错路与R重开、景色拒绝及选关回读、16项机关、222路线与必要回归。参数差异明确保留。")
catalog["meta"]["counts_by_status"] = dict(Counter(l["spec_status"] for l in catalog["levels"]))
assert catalog["meta"]["counts_by_status"]["poki_live_mechanic_and_solution"] == 80
note = "2026-11-25：终门五关按指定Poki重建并通过当前浏览器主线、错路和重开，累计80条来源/本地主线记录；未编号结尾返回本地选关。精确1:1、16-1整段来源复验、PartII等剩余主线和手机仍未完成。"
if note not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(note)
baseline = baseline.replace("当前七十五小关主要路线已实玩过门。","当前八十小关有原作成功和本地主要路线记录；16-1原作成功仍为三段连续录像。")
baseline = re.sub(r"(\|\n)\n(?=\|)",r"\1",baseline)
if note not in baseline:
    baseline += "\n"+note+"\n\n"+gap+"\n"
write(research/"poki-finale-live-observations.json",source)
write(research/"poki-live-observations.json",audit)
write(reverse/"outputs/levels.json",catalog)
spec_path.write_text(spec)
baseline_path.write_text(baseline)
notes = {
    "README.md": "终门五关当前浏览器主线与错路重开通过，累计80条主路线证据；精确1:1仍未完成。[终门记录](../2026-11-20/only-one-door-reverse/research/poki-finale-live-observations.json)。",
    "01-architecture.md": "终门数据拆为outputs/js/finale.js，在levels.js中追加，HTML先加载finale.js。编号总数仍222；postFinale是未编号运行场景，主线5进门后进入景色拒绝、左紫门并回本地选关。",
    "02-runtime.md": "door.locked及doorLock/doorUnlock只控制通关，保留移动门画面；隐藏门不再按残余alpha接受通关。oneWay+bouncePower升台按相对顶面速度接触，可以追上仍在上升的人并再弹。portal.square可用36×36矩形接触；旧门保持圆形默认。门color/label用于未编号紫门。",
    "03-level-data.md": "本地222对象现在全部显式chapter/spec，80个reference、68个generated；终门五套旧平地模板已替换。16-4六钮下228/上336/下840/上228/下444/上606及新刺逐次激活；末柱收起和等待时序仍与来源有差异。计数80不是全量游戏验收。",
    "04-running-and-testing.md": "[当前五关](../2026-11-20/only-one-door-replica/tests/poki-finale-browser.json)、[浏览器错路/重开及结尾](../2026-11-20/only-one-door-replica/tests/poki-finale-browser-negative.json)、[16项机制](../2026-11-20/only-one-door-replica/tests/poki-finale-fidelity-final.log)、[222路线](../2026-11-20/only-one-door-replica/tests/poki-finale-all-routes-final.log)、[RGB对照](../2026-11-20/only-one-door-reverse/research/poki-finale-terrain-comparison.json)。当前浏览器TaskSpace1/p2；8775启动动作保存在../.trae/environments/run.json。浏览器检查先关闭该页缓存并核对postFinale及关卡机关，旧缓存跑通不能算当前验证。",
    "05-research-and-release.md": "canonical80个poki_live_mechanic_and_solution，ready全false、真实总数仍null。16-1原作需整段重录；16-4末柱和锯周期/最后等待、16-5速度或时间缩放尚有差异。原作结尾回PartII地图，本地回选关；地图/脸未完整复刻。继续PartII等剩余主线与参数、支路、计数和手机。",
}
for name,text in notes.items():
    p=wiki/name
    content=p.read_text()
    if name == "README.md":
        content=content.replace("已更新到2026-11-24第十五门五关重建：75关",
            "已更新到2026-11-25终门五关重建：80关")
    if name == "03-level-data.md":
        content=content.replace("217个带`spec`、75个","222个带`spec`、80个")
        content=content.replace(
            "第一章前十五道门显式设置`chapter: 1`；其余5个对象未设置`chapter`；末尾只为有`chapter`的对象补缺失`spec`，不会补这5项",
            "第一章16道门均显式设置`chapter: 1`；全部222个对象都有`chapter`和`spec`")
    historical = ["本地16门仍为旧稿", "本地16门未重建", "本地五关仍待重建",
        "这些来源行为尚未写入本地", "第十六门原作已进入，未通关未重建",
        "最后两关原作核对和本地五关重建尚未完成", "本地旧稿尚未替换",
        "levels.js的16门仍为旧稿", "levels.js仍是旧稿"]
    content="\n".join(
        "**重建前记录**："+line if any(s in line for s in historical) and
        not line.startswith("**重建前记录**：") else line for line in content.split("\n"))
    if text not in content:
        content+="\n### 2026-11-25 · 终门本地重建与实测\n\n"+text+"\n\n"+gap+"\n"
    p.write_text(content)
print(json.dumps(dict(merged=[s["id"] for s in source["stages"]], main_records=80,
    local_counts=counts, ready_for_1_to_1=False, next=next_work),ensure_ascii=False))
