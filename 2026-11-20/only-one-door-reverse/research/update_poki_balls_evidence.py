"""Promote the four verified Balls routes; keep the first playable approximation pending."""
import json
import re
from collections import Counter
from pathlib import Path

research = Path(__file__).resolve().parent
reverse = research.parent
replica = reverse.parent / "only-one-door-replica"
wiki = reverse.parents[1] / "code-wiki"
read = lambda p: json.loads(p.read_text())
write = lambda p, d: p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n")
source = read(research / "poki-size-live-observations.json")
browser = read(replica / "tests/poki-balls-browser.json")
negative = read(replica / "tests/poki-balls-browser-negative.json")
pixels = read(research / "poki-balls-pixel-comparison.json")
assert len(browser["results"]) == 5
assert all(r["end"] == "won" and r["completed"] for r in browser["results"])
assert len(negative["results"]) == 4
assert all(r["end"] == "dead" and r["restart"]["id"] == r["id"] for r in negative["results"])
assert read(replica / "tests/poki-balls-fidelity-final.log")["count"] == 9
assert (replica / "tests/poki-balls-all-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
assert all(r["static_ground_mask_iou"] > .99 for r in pixels["results"])
assert read(replica / "tests/poki-balls-finale-regression-final.log")["count"] == 16
assert len(read(replica / "tests/poki-balls-saws-regression-final.log")["checks"]) == 8
source["status"] = "four-local-routes-verified; first-playable-approximation-and-full-source-route-pending"
source["local_reconstruction_verified"] = False
source["local_browser_playable_stages"] = 5
source["local_source_mechanic_verified_stages"] = 4
source["stages"][1]["geometry"]["ceiling_bottom"] = 0
source["stages"][1]["geometry"]["ceiling_measurement_correction"] = (
    "The frozen current-source initial frame has background to y0 between the two walls; the earlier72 ceiling was incorrect.")
source["stages"][3]["geometry"]["ceiling_bottom"] = 0
solutions = [
    "右出生走左踏钮，跳跃诱薄梁，右到末端后左返并追左移门。完整原作主输入缺失，本地追随速度较慢，仅保留可玩草稿。",
    "右走到306诱巨圆，退到168附近；等一轮低点、上升与再下落的早期窗口后右跑，从抬升中的巨圆下方穿到858门。",
    "分段前进并等第二、第五、第六圆抬起；第三等待点放在552附近，624起跳跨642..678新坑后进822门。本地新出生先等首圆到低点，重试相位仍待校准。",
    "108、390分跳小刺，582附近等低圆抬起，678跳第三刺；右端等待圆球升起，再左返792起跳接住约714处的空中门。",
    "210起跳，依次落到303、393、483、573、663附近的五个圆；等当前支撑圆上升且顶面接近132..180再起跳，最后落右台进786门。",
]
gap = (
    "精确1:1未完成。第二关巨圆入口、周期、碰撞和早出发窗口仍为重建；第三关新出生/重试相位与首段等待有差异；"
    "第四关圆球相位分离、门运动和小刺碰撞未精确标定；第五关支撑曲面、下降时接触及跳输入时机仍待来源对照。"
    "HUD、人物动画、底刺轮廓、地图/脸和手机未验收。")
evidence_base = [
    "../../only-one-door-replica/tests/poki-balls-browser.json",
    "../../only-one-door-replica/tests/poki-balls-browser-negative.json",
    "../../only-one-door-replica/tests/poki-balls-fidelity-final.log",
    "../../only-one-door-replica/tests/poki-balls-all-routes-final.log",
    "poki-balls-pixel-comparison.json",
]
audit = read(research / "poki-live-observations.json")
catalog = read(reverse / "outputs/levels.json")
for i, stage in enumerate(source["stages"]):
    result = browser["results"][i]
    stage["local_browser_playable"] = True
    stage["local_reconstruction_verified"] = i > 0
    stage["ready_for_1_to_1"] = False
    stage["local_browser_evidence"] = evidence_base
    stage["local_pending"] = gap if i else (
        "缺首关完整来源主输入，本地320追随速度使圆球落后于角色，明显不同于来源近身追随；不得计入来源/本地主机关通过。")
    stage["local_solution"] = solutions[i]
    if not i:
        continue
    raw_names = [stage["success"]]
    raw_names += stage.get("failure_records", [])
    for key in ["independent_successor","support_duration_record","map_successor_image","successor_image"]:
        if isinstance(stage.get(key), str):
            raw_names.append(stage[key])
    ev = [f"poki-live/part-two-first-door-raw/{name}" for name in raw_names] + evidence_base
    ev += ["../../only-one-door-replica/tests/"+name for name in result["images"].values()]
    entry = dict(id=stage["id"],name=stage["name"],geometry=stage["geometry"],
                 mechanic="；".join(stage["mechanic"]),solution=solutions[i],
                 original_success_observed=True,original_failure_observed=True,
                 replica_rebuilt=True,replica_browser_success=True,evidence=ev,gap=gap,
                 conformity_status="原作/本地主机关与路线通过；精确1:1未完成。",ready_for_1_to_1=False)
    audit["levels"] = [x for x in audit["levels"] if x["id"] != stage["id"]] + [entry]
    target = next(x for x in catalog["levels"] if x["id"] == stage["id"])
    target.update(spec_status="poki_live_mechanic_and_solution",source_version=source["reference_build"],
                  door_theme=stage["name"],solution_steps=[solutions[i]],
                  mechanics=[dict(description=m,basis="指定Poki可见Canvas与正常输入") for m in stage["mechanic"]],
                  win_condition="原作过门后继及当前本地浏览器进门/存档已确认，精确参数待标定。",
                  unverified=[gap],ready_for_1_to_1=False)
    target["layout"].update(coordinate_system="960x540；可见像素量取，非原作碰撞数据。",
                            geometry=stage["geometry"],relative_description=stage["name"])
    target["evidence"] = [e for e in target["evidence"] if e.get("source_id") != "Poki-Balls"]
    target["evidence"] += [dict(source_id="Poki-Balls",kind="visible_canvas_and_normal_input",
                               url=source["reference_url"],build=source["reference_build"],files=ev)]

counts = Counter(x["spec_status"] for x in catalog["levels"])
assert counts["poki_live_mechanic_and_solution"] == 84
catalog["meta"]["counts_by_status"] = dict(counts)
note = "2026-11-25：Balls五个本地草稿均可浏览器通关，第2至5关主要机关/错路重开核验，计数84。首关较慢追随只是可玩草稿，缺完整来源主输入，不计入核验。无顶梁的第2/4关已按PNG纠正，全部精确1:1保持false。"
if note not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(note)
source["local_quality"] = dict(
    first_round="五条路线运行发现首圆相位、门ID、持续圆台支撑和浏览器首次输入前偷跑问题。",
    comparison="直接回查原作失败与PNG；固定半径巨圆优于旧缩放圆，像素台阶圆优于平滑弧。来源第2/4关没有此前误记顶梁。首关放慢追随虽可通关但与来源近身追随矛盾，明确不晋级。",
    revisions="增加输入启动弹跳、常半径抛物线、移动圆支撑、下降不接受起跳、空中门返程；修正顶梁和像素轮廓。",
    second_round="当前浏览器5草稿通关，2至5错路/R重开；9行为检查、222条路线、8锯检查和16终门检查；五秒持续支撑及RGB/静态平台对照。精确1:1全false。")
next_work = "补首关完整来源及追随机制，并继续PartII第二门与余下主线。16-1整段、精确参数/支路、地图与脸、真实总数和手机仍待完成。"
source["next"] = next_work
audit["active_audit"] = dict(id="2-1-balls-first-pending-and-part-two-next",
                           replica_rebuilt_stages=5,verified_new_routes=4,
                           pending_source_evidence="poki-size-live-observations.json",next=next_work)
for key,name in [("balls_browser","poki-balls-browser.json"),("balls_negative","poki-balls-browser-negative.json"),
                 ("balls_fidelity","poki-balls-fidelity-final.log")]:
    audit["replica_verification"][key] = "../../only-one-door-replica/tests/"+name
assert len(audit["levels"]) == 84
write(research / "poki-size-live-observations.json",source)
write(research / "poki-live-observations.json",audit)
write(reverse / "outputs/levels.json",catalog)

heading = "### 2026-11-25 · Balls 本地重建与核验"
summary = (
    "Balls五个本地草稿已替换并在当前浏览器通关；第2至5关原作/本地主机关、错路和重开通过，累计84条主路线记录。"
    "首关慢追随只是可玩草稿，完整来源输入和近身追随机制尚缺，不计入核验。222是工作槽数，85个实现带reference，精确1:1全false、真实总数仍null。")
link = "[Balls来源与差距](../2026-11-20/only-one-door-reverse/research/poki-size-live-observations.json)"
details = {
    "README.md": f"{summary} {link}\n\n{next_work}",
    "01-architecture.md": f"{summary} {link}\n\n新增`outputs/js/balls.js`，在`index.html`先加载、由`levels.js`浏览器/Node统一追加五个既有编号。没有增加工作槽。",
    "02-runtime.md": f"{summary} {link}\n\n`cloneMotion/stepMover`支持`curve: bounce`的常半径抛物线；圆的`parallelMotion`与横移叠加。`moversStartOnInput`冻结初态，首次输入后持续运行。圆台保留承载接触，`supportRisingJump`在下降阶段拒绝起跳；`round`绘制3像素台阶轮廓。首关`bounceSurface/follow`仍是草稿。",
    "03-level-data.md": f"{summary} {link}\n\n`balls.js`恢复无顶梁巨圆、七交错圆/末坑、三移动圆/小刺/空中返程门，以及五承载圆/底刺。`2-1-1.reference.mechanicVerified=false`并有`reconstructionPending`，不得凭通关改为已复刻。",
    "04-running-and-testing.md": f"{summary} {link}\n\n执行`node tests/poki-balls-fidelity.js`（9检查）、`node tests/play.js`（222/222）；当前Ego浏览器记录`tests/poki-balls-browser.json`与`tests/poki-balls-browser-negative.json`。后者含第2至5关错路/R重开，前者记录五圆逐一接触。五秒持续承载、既有锯8检查和终门16检查通过。`research/poki-balls-pixel-comparison.json`仅证明配色与标明静态区域吻合，不代表整帧或时序匹配。",
    "05-research-and-release.md": f"{summary} {link}\n\ncanonical计数84，首关仍`video_partial`。PNG对照纠正第2/4关误记顶梁；第3关重试相位、第四关圆球分离相位/门轨迹、第五关支撑曲面和下降起跳仍有参数缺口。HUD/角色/地图/脸和手机未验收。\n\n{next_work}",
}
for name,body in details.items():
    path = wiki / name
    text = path.read_text()
    text = re.sub(r"2026-11-25最新研究：[^\n]*",summary+" "+link,text,count=1)
    text = text.replace("80关带指定Poki构建的`reference`", "85关带指定Poki构建的`reference`，其中84条来源/本地主路线通过")
    if heading in text:
        text = text[:text.index(heading)].rstrip()
    path.write_text(text.rstrip()+"\n\n"+heading+"\n\n"+body+"\n")
for filename in ["poki-baseline.md","level-spec.md","sources.md"]:
    path = reverse / "outputs" / filename
    text = path.read_text()
    if heading in text:
        text = text[:text.index(heading)].rstrip()
    rows = "\n".join(f"| {s['id']} | {s['name']} | {'可玩草稿，未核验' if i==0 else '主机关/本地浏览器/错路重开通过，非精确1:1'} |"
                     for i,s in enumerate(source["stages"]))
    path.write_text(text.rstrip()+"\n\n"+heading+"\n\n"+summary+
                    "\n\n[Balls完整来源](../research/poki-size-live-observations.json)\n\n"+
                    "| 小关 | 核心机关 | 当前状态 |\n| --- | --- | --- |\n"+rows+"\n\n"+gap+"\n")
print(json.dumps(dict(verified_routes=84,playable_balls_drafts=5,balls_verified_routes=4,
                     canonical_counts=dict(counts),ready_for_1_to_1=False),ensure_ascii=False,indent=2))
