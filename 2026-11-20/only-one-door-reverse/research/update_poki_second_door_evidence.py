"""Record five visible current-build routes without promoting exact fidelity."""
import json
import re
from collections import Counter
from pathlib import Path

research = Path(__file__).resolve().parent
if json.loads((research / "poki-second-door-live-observations.json").read_text()).get("map_campaign") == 1:
    raise SystemExit("Historical 2-2 records were mapped back to 1-6. Do not use this script to reintroduce duplicate Part II evidence.")
reverse = research.parent
replica = reverse.parent / "only-one-door-replica"
wiki = reverse.parents[1] / "code-wiki"
raw = research / "poki-live/part-two-second-door-raw"
read = lambda p: json.loads(p.read_text())
write = lambda p,d: p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n")
browser = read(replica / "tests/poki-shapes-browser.json")
retry = read(replica / "tests/poki-shapes-retry.json")
pixels = read(research / "poki-second-door-pixel-comparison.json")
assert len(browser["results"]) == 15
assert all(r["end"] == ("won" if r["mode"] == "main" else "dead") for r in browser["results"])
assert len(retry) == 5 and all(r["train"]["offset"] == 0 for r in retry)
assert all(r["initial_terrain_mask_iou"] > .99 for r in pixels["results"])
assert (replica / "tests/poki-second-door-all-routes.log").read_text().splitlines()[-1] == "passed 222 / 222"
assert read(replica / "tests/poki-second-door-balls-regression.log")["count"] == 9
successes = ["poki2-2-1-stay-left-final-ferry.json","poki2-2-2-reversal-left-jumps-main.json"]
assert all(read(raw / name)["state"] == "successor-observe" and not read(raw / name)["actionError"] for name in successes)
successes += ["poki2-2-3-alternating-stack-edge-jump-main.json",
              "poki2-2-4-restored-five-pads-gap-jumps.json",
              "poki2-2-5-raised-step-running-jump-main.json"]
assert all(read(raw/name)["state"] == "successor-observe" for name in successes[2:4])
fifth=read(raw/successes[4])
assert fifth["records"][-2]["player"]["x"]>=774 and fifth["records"][-2]["player"]["y"]<150
assert read(raw/"poki2-2-5-running-jump-followup-map.json")["state"]=="settled-observe"
assert (raw/"poki2-2-5-running-jump-followup-map-6-map-after-second-door.png").exists()
gap = (
    "主机关和主路线已在指定原作与本地浏览器核验，精确1:1仍未完成。"
    "运行速度、跳跃拟合、事件阈值、运动函数、碰撞边界、首次进关/重试相位、HUD和人物动画仍需同步标定；"
    "旧中文录像的同编号地形与当前Poki不同，不可直接套用。地图名称/脸、手机与后续关卡尚未完成。")
names = ["载人台左截落下、右截落下后留中截过门","随台左移、等全排折返后向左连跳"]
names += ["落到中央后跳上左右交替推来的五层台",
          "五块落脚台先缩没再从左到右恢复",
          "楼梯追落后乘倒数第二阶上升并助跑过门"]
solutions = [
    "222附近起跳登移动台；左截坠落时转移到中截，右截坠落前留到左侧存活中截；中截接近702时向右起跳，落右岸进822门。",
    "右出生后轻点左启动全排并松开，乘平台左移到354附近；等全排折返向右，立即向左跳，再按当前移动台左缘连跳，落左岸进102门。",
]
solutions += [
    "向右走落到426..534中台；右、左、右、左、右五层36高台推进时逐层起跳，升到252；走到519边缘再起跳跨72缝，落606右岸进714门。",
    "第一次输入后五台缩没，先跳上318起的第一台并停住，等其余逐块恢复；分次跳390、462、534、606台和678右岸，进786门。本轮完整路径分两段记录。",
    "连续六次跨36高台阶到642起的倒数第二阶，靠近690触发该阶升到144；留在台上，退回672附近再助跑到702起跳，越过72缝进786门。直接跳最上阶和静止边缘起跳均失败。",
]
mechanics = [
    ["初始左岸与三块36宽台相连，总台段174..282；靠近后该段向右移。",
     "台段横移时左截先下落，余下两截继续横移；之后右截下落，只剩中截。",
     "落块仍能载人下落。只追前方或停在将坠落的一截会掉出下方；应换到存活中截。",
     "最后由36宽中截跳到786起的右岸，进门后出现右出生/左门的下一关。"],
    ["右出生，左侧门；五块108宽台按180间距循环横移，初态66/246/426/606/786。",
     "R重试后轻点左启动，平台载人向左移动约480，再整排向右折返。",
     "折返后平台逐渐缩窄，不能一直留在原台；可趁平台向右时向左跨间隙。",
     "朝左走或在全排向左时连跳均在坑中失败。一直乘原台会在返程右端落下。",
     "等折返后向左跳三次到左岸门；后继关出生222/222、出口720/222与三格进度可见。"],
]
mechanics += [
    ["左高台174..354顶252，右高台606..786顶252，中台426..534顶432。",
     "落中央后，五块108宽36高台从左右交替水平推进到426；右、左、右、左、右叠到252。",
     "新台会把原地站着的人从当前台挤下去，需要每一层出现时起跳。",
     "五层叠满后需走到中央台右缘再跳72宽缺口；从中心直接跳会落下。",
     "原作过门后出现五块36宽、顶252的下一关与第四格进度。"],
    ["左岸102..282顶252，右岸678..858顶252，五块36宽台初始318/390/462/534/606。",
     "第一次输入后五台按中心缩到不可见；随后从左到右逐个恢复。",
     "沿原始画面一路连跳时第二台尚未恢复，会掉入间隙；在第一台等待后可通关。",
     "过门后可见第5格进度、222/402出生与七个72宽36高上行台阶。"],
    ["初态左岸102..282顶432；七块72宽台从282开始按36高度上行，右岸786起顶144。",
     "爬到中段后身后台阶依次下移，停在低阶等待会被载到下方。",
     "靠近690时倒数第二阶642..714从216升到144；最上阶714..786随后下移。",
     "直接沿最上阶向门走失败；留在倒数第二阶升到门高后，从后侧助跑跨72缝可过门。",
     "原作助跑片段结束于774/93附近角色消失；下一次普通零输入观察已返回主地图，确认过门而非死亡。",
     "旧像素脚本把两次门前消失都标为successor/death，不能凭该字段验收；已按轨迹、地形变化与真实地图复核。"],
]
failures = [
    ["poki2-2-1-first-edge-jump.json","poki2-2-1-ride-ferry-main.json","poki2-2-1-ferry-dropping-sections.json"],
    ["poki2-2-2-left-platform-route.json","poki2-2-2-moving-left-edge-route.json","poki2-2-2-passenger-left-bank-main.json"],
]
failures += [
    ["poki2-2-3-center-drop-first-probe.json",
     "poki2-2-3-first-step-jump-probe.json",
     "poki2-2-3-five-neutral-stair-jumps-corrected.json"],
    ["poki2-2-4-forward-jumping-probe.json"],
    ["poki2-2-5-ascending-staircase-probe.json",
     "poki2-2-5-penultimate-lift-edge-route.json"],
]
geometries = [
    dict(spawn=[114,330,12,30],ceiling_bottom=144,walls=[66,894],
         left_bank=[66,360,108,180],right_bank=[786,360,108,180],
         door_outer=[822,324,36,36],ferry_initial=[[174,360,36,36],[210,360,36,36],[246,360,36,36]],
         first_drop_sample_left_x=363,second_drop_sample_left_x=561),
    dict(spawn=[834,330,12,30],ceiling_bottom=144,walls=[66,894],
         left_bank=[66,360,108,180],door_outer=[102,324,36,36],
         train_initial=[[x,360,108,36] for x in [66,246,426,606,786]],
         visible_passenger_reversal_x_approx=354,visible_travel_approx=480),
]
geometries += [
    dict(spawn=[222,222,12,30],ceiling_bottom=144,walls=[174,786],
         left_bank=[174,252,180,288],right_bank=[606,252,180,288],
         center_pad=[426,432,108,36],door_outer=[714,216,36,36],
         stack_top_sequence=[396,360,324,288,252],stack_directions=["left","right","left","right","left"]),
    dict(spawn=[114,222,12,30],ceiling_bottom=36,walls=[102,858],
         left_bank=[102,252,180,288],right_bank=[678,252,180,288],
         pads=[[x,252,36,36] for x in [318,390,462,534,606]],door_outer=[786,216,36,36]),
    dict(spawn=[222,402,12,30],ceiling_bottom=36,walls=[102,858],
         left_bank=[102,432,180,108],right_bank=[786,144,72,396],
         stairs=[[282+i*72,396-i*36,72,36] for i in range(7)],
         lift_initial=[642,216,72,36],lift_end_top=144,door_outer=[786,108,36,36]),
]
stages=[]
audit=read(research/"poki-live-observations.json")
catalog=read(reverse/"outputs/levels.json")
for i in range(5):
    id=f"2-2-{i+1}"
    local=[r for r in browser["results"] if r["id"]==id]
    ev=[f"poki-live/part-two-second-door-raw/{name}" for name in [successes[i]]+failures[i]]
    if i==3:ev.append("poki-live/part-two-second-door-raw/poki2-2-4-first-pad-reveal-wait.json")
    if i==4:ev += ["poki-live/part-two-second-door-raw/poki2-2-5-running-jump-followup-map.json",
                  "poki-live/part-two-second-door-raw/poki2-2-5-running-jump-followup-map-6-map-after-second-door.png"]
    ev += ["../../only-one-door-replica/tests/poki-shapes-browser.json",
           "../../only-one-door-replica/tests/poki-shapes-retry.json",
           "poki-second-door-pixel-comparison.json"]
    ev += ["../../only-one-door-replica/tests/"+file for r in local for file in r["images"].values()]
    stage=dict(id=id,name=names[i],geometry=geometries[i],mechanic=mechanics[i],
               solution=solutions[i],success=successes[i],failure_records=failures[i],
               original_success_observed=True,original_success_recording_complete=i<3,
               local_browser_playable=True,local_reconstruction_verified=True,
               ready_for_1_to_1=False,pending=[gap],evidence=ev)
    stages.append(stage)
    entry=dict(stage,mechanic="；".join(mechanics[i]),original_failure_observed=True,
               replica_rebuilt=True,replica_browser_success=True,gap=gap,
               conformity_status="原作/本地主机关与路线通过；精确1:1未完成。")
    audit["levels"]=[l for l in audit["levels"] if l["id"]!=id]+[entry]
    target=next(l for l in catalog["levels"] if l["id"]==id)
    target.update(spec_status="poki_live_mechanic_and_solution",
                  source_version="1cadebb3-d6cc-49ba-872b-a78291c7b895",door_theme=names[i],
                  solution_steps=[solutions[i]],
                  mechanics=[dict(description=m,basis="指定Poki可见Canvas与正常输入；单一原作构建") for m in mechanics[i]],
                  win_condition="原作过门后继与当前本地浏览器实际进门已核验。",
                  retry_rules="原作窗口R重试与本地R重开已实测；相位和精确输入时序仍需标定。",
                  fail_conditions=[
                      ["直接越过移动台边缘坠落","停在左/右落块上被载到下方"],
                      ["全排向左时连跳落入间隙","一直留在原台返程到右端坠落"],
                      ["不跳新台被挤下去","从叠满中央台的中心直接跳72缝"],
                      ["五台尚未恢复时一路连跳","直接走入36宽缝"],
                      ["中段楼梯下移时继续等","直接走上最上阶","在升高平台边缘静止起跳距离不足"],
                  ][i],
                  unverified=[gap],ready_for_1_to_1=False)
    target["layout"].update(coordinate_system="960x540可见像素；不等同原作碰撞坐标。",
                            geometry=geometries[i],spawn=geometries[i]["spawn"],
                            door=geometries[i]["door_outer"],relative_description=names[i])
    target["evidence"]=[e for e in target["evidence"] if e.get("source_id")!="Poki-Second-Door"]
    for e in target["evidence"]:
        if e.get("source_id")=="S7":e["current_build_scope"]="同编号录像地形不同，仅保留历史材料；不得支撑当前Poki机关。"
    target["evidence"].append(dict(source_id="Poki-Second-Door",
        kind="visible_canvas_and_normal_input",url="https://poki.com/zh/g/level-devil",files=ev))
next_work="继续指定原作第二部分第三门及后续主线并替换旧模板。第二门4/5通关分段录像仍需连续重录；Balls首关追随、16-1整段、精确参数/支路、地图脸、真实计数与手机仍待完成。"
observations=dict(reference_url="https://poki.com/zh/g/level-devil",
                 reference_build="1cadebb3-d6cc-49ba-872b-a78291c7b895",observed_at="2026-11-25",
                 historical_working_label="Shapes；当前地图标签尚未确认",
                 method="普通键盘/鼠标与可见Canvas像素；未读原作引擎或存储API。",
                 status="all-five-source-and-local-routes-verified",ready_for_1_to_1=False,
                 controls="本轮实测：玩法用canvas ArrowLeft/ArrowRight/ArrowUp；地图Space与R命令用window键盘事件。Canvas的A/D输入未产生位移。helper可按arrowKeys配置，不得把发键当作位移。",
                 stages=stages,next=next_work,
                 source_outcome_review=dict(
                     fourth="完整来源路径为first-pad-reveal-wait与restored-five-pads-gap-jumps两段，第五关初态和第五格进度已另采样。",
                     fifth="raised-step-running-jump-main的death为脚本x>785阈值误分类，轨迹结束774/93附近；followup-map证实返回地图。",
                     rejected_fifth_success="ascending-staircase-probe标successor-observe，但没有地图，角色在768附近下坠，实际失败；不可用作成功证据。",
                     original_engine_access=False),
                 quality=dict(first_round="原作边缘起跳、载人台停留和左向连跳对照，发现两次不同落块与全排折返/缩窄。",
                     comparison="连续走跳失败与乘台/换截成功对照；当前原作优先于不同地形的旧同编号录像。可见跳跃二次拟合约g1867，修正最初低重力草稿为g1800。",
                     second_round="当前五关浏览器主线/十条错路死亡/五次R重开，初态地形IoU最低0.99905；222条运行路线与9项共享支撑检查。第5关门前误分类用真实回图反证纠正，精确参数保持未核验。"))
write(research/"poki-second-door-live-observations.json",observations)
counts=Counter(l["spec_status"] for l in catalog["levels"])
assert counts["poki_live_mechanic_and_solution"]==89 and len(audit["levels"])==89
catalog["meta"]["counts_by_status"]=dict(counts)
note="2026-11-25：第二部分第二门五关按当前原作替换旧模板，原作/本地浏览器主机关与路线累计89条，带reference实现90条。五关初态地形IoU最低0.99905，4/5原作通关分段留证；全部精确1:1仍false；真实总数未核实。"
if note not in catalog["meta"]["revision_notes"]:catalog["meta"]["revision_notes"].append(note)
audit["active_audit"]=dict(id="part-two-second-door-all-five-verified",
                         pending_source_evidence="poki-second-door-live-observations.json",next=next_work)
audit["replica_verification"]["second_door_browser"]="../../only-one-door-replica/tests/poki-shapes-browser.json"
audit["replica_verification"]["second_door_pixels"]="poki-second-door-pixel-comparison.json"
write(research/"poki-live-observations.json",audit)
write(reverse/"outputs/levels.json",catalog)

heading="### 2026-11-25 · 第二门五关当前构建核验"
summary="当前原作第二门五关已替换并通过本地浏览器主线/错路/R重开。累计89条原作/本地主路线，90个实现带reference；4/5原作通关为分段录像。222仅工作槽数，真实总数仍null，精确1:1全部false。"
link="[第二门来源与差距](../2026-11-20/only-one-door-reverse/research/poki-second-door-live-observations.json)"
details={
    "README.md":next_work,
    "01-architecture.md":"`outputs/js/shapes.js`由index先加载、levels在Node/浏览器统一追加既有2-2-1至5编号；没有增加工作槽。",
    "02-runtime.md":"复用平台横移与parallel纵移承载掉块、platformTrain左移/折返/循环/缩窄、centered platformResize与事件延时。第3至5关只改数据，没有改核心碰撞或运动逻辑。",
    "03-level-data.md":"2-2-1三截载人台两次分离；2-2-2五台左载、整排右返并缩窄；2-2-3五层台左右交替挤人；2-2-4五台缩没再顺序恢复；2-2-5身后阶下沉、倒数第二阶升高并助跑过缝。旧同编号录像布局不同，已限定历史证据适用范围。",
    "04-running-and-testing.md":"`tests/poki-shapes-browser.json`记录五次通关/十次错路死亡；`poki-shapes-retry.json`记录五个初态重开。像素对照仅核对初始地形，最低IoU0.99905不表示动画匹配。222路线与9项共享支撑回归通过。第5关像素脚本误分成功/死亡，以轨迹与真实回图复核。",
    "05-research-and-release.md":gap+"\n\n"+next_work,
}
for name,body in details.items():
    path=wiki/name;text=path.read_text()
    text=re.sub(r"2026-11-25最新研究：[^\n]*",summary+" "+link,text,count=1)
    text=re.sub(r"\n### 2026-11-25 · 第二门(?:前两关|五关)当前构建核验[\s\S]*$","",text)
    path.write_text(text.rstrip()+"\n\n"+heading+"\n\n"+summary+" "+link+"\n\n"+body+"\n")
for filename in ["poki-baseline.md","sources.md"]:
    path=reverse/"outputs"/filename;text=path.read_text()
    text=re.sub(r"\n### 2026-11-25 · 第二门(?:前两关|五关)当前构建核验[\s\S]*$","",text)
    path.write_text(text.rstrip()+"\n\n"+heading+"\n\n"+summary+"\n\n"+
        "[当前来源记录](../research/poki-second-door-live-observations.json)\n\n"+gap+"\n")
path=reverse/"outputs/level-spec.md";text=path.read_text()
for i in range(5):
    block=(f"#### 2-2-{i+1}：{names[i]}\n\n"
           "来源：[当前指定Poki完整输入/截图记录](../research/poki-second-door-live-observations.json)，"
           "构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。旧中文录像同编号地形不同。\n\n"
           "**可见机关**："+"；".join(mechanics[i])+"\n\n"
           "**实测路线**："+solutions[i]+"\n\n"
           "**核验**：原作过门后继或真实回图、本地浏览器进门、错路死亡及R重开已保存；初态地形IoU最低0.99905。第4/5关原作通关分段留证，连续录像尚待补齐。\n\n"+gap+"\n")
    text=re.sub(rf"#### 2-2-{i+1}：[^\n]*\n[\s\S]*?(?=\n#### |\Z)",block,text,count=1)
path.write_text(text)
print(json.dumps(dict(source_and_local_routes=89,reference_implementations=90,
                     new_routes=5,ready_for_1_to_1=False),ensure_ascii=False))
