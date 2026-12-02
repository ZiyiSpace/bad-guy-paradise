"""Correct the first-map replay without counting it as a new campaign door."""
import json
import re
import shutil
from collections import Counter
from pathlib import Path

research = Path(__file__).resolve().parent
reverse = research.parent
replica = reverse.parent / "only-one-door-replica"
wiki = reverse.parents[1] / "code-wiki"
read = lambda p: json.loads(p.read_text())
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
browser = read(replica / "tests/poki-platforms-refresh-browser.json")
retry = read(replica / "tests/poki-platforms-refresh-retry.json")
assert len(browser["results"]) == 15
assert all(r["end"] == ("won" if r["mode"] == "main" else "dead") for r in browser["results"])
assert len(retry) == 5 and all(not any(r["events"]) for r in retry)

audit = read(research / "poki-live-observations.json")
catalog = read(reverse / "outputs/levels.json")
if any(x["id"] == "2-2-1" and x.get("numbering_status") == "purple_part_two_second_door_confirmed"
       for x in catalog["levels"]):
    raise SystemExit("Mapping correction is complete and new Part II evidence exists; do not reapply the one-time repair.")
replay = read(research / "poki-second-door-live-observations.json")
old_source = read(research / "poki-platform-observations.json")
mapping_evidence = [
    "poki-live/sixth-door-raw/poki6-completed-map-check.png",
    "poki-live/part-two-second-door-raw/poki2-2-5-running-jump-followup-map-6-map-after-second-door.png",
]
actual = research / "poki-live/part-two-shapes-raw"
actual.mkdir(exist_ok=True)
for src, name in [
    ("/tmp/poki4-part-two-settled.png", "part-two-map.png"),
    ("/tmp/poki4-true-part-two-second-initial.png", "true-second-native-initial.png"),
    ("/tmp/poki-part-two-raw/poki4-true-part-two-second-initial-0-stable-original-initial.png", "true-second-canvas-initial.png"),
]:
    shutil.copyfile(src, actual / name)
    mapping_evidence.append("poki-live/part-two-shapes-raw/" + name)

correction = (
    "旧2-2-1至5是误返第一组地图后重玩的Platforms，已归1-6-1至5，不增加来源通关计数。"
    "原始文件名保留作追溯。真正Part II第二门已经通过紫箭头进入：绿色房间、两个方柱和两段刺坑，"
    "首关出生78/222、门858/216；与Platforms布局不同。Balls位于已留证的紫色Part II地图，2-1映射保留。")
gap = (
    "主机关与桌面浏览器路线已经核验；精确1:1未完成。速度、跳跃、触发阈值、"
    "恢复/消失的时序、碰撞边界、首次进关/重试相位、HUD、人物动画、地图脸与手机仍需核验。")
audit["levels"] = [x for x in audit["levels"] if not x["id"].startswith("2-2-")]
for stage in replay["stages"]:
    previous = stage["id"]
    canonical = "1-6-" + str(stage["id"].split("-")[-1])
    stage.update(id=canonical, historical_working_id=previous, mapping_verified=True)
    n = int(canonical.split("-")[-1])
    if n == 3:
        stage["mechanic"].append(
            "最高层归位后整塔下沉。完整原作记录在to-door帧顶252、transition帧顶363，"
            "不能把未停留的通关摘要解释成没有下沉。")
        stage["solution"] = "最后一层起跳时同时向右，在台右缘落脚后立即再跳到606起的右岸；不可在整塔下沉时从中心慢慢走向边缘。"
    if n == 4:
        stage["mechanic"].append(
            "后方台会再消失：完整原作pad-jump-678帧首台已不见，to-door帧前两台不见。"
            "本轮恢复定时加落脚后隐藏前台为重建解释，精确触发仍待停留对照。")
    stage["pending"] = [gap]
    stage["evidence"].extend([
        "../../only-one-door-replica/tests/poki-platforms-refresh-browser.json",
        "../../only-one-door-replica/tests/poki-platforms-refresh-retry.json",
    ])
    entry = next(x for x in audit["levels"] if x["id"] == canonical)
    entry["previous_observation"] = {
        "name": entry["name"], "mechanic": entry["mechanic"],
        "solution": entry["solution"], "evidence": entry["evidence"],
    }
    entry.update(stage, mechanic="；".join(stage["mechanic"]),
                 original_failure_observed=True, replica_rebuilt=True,
                 replica_browser_success=True, conformity_status=gap)
    target = next(x for x in catalog["levels"] if x["id"] == canonical)
    target["layout"].update(geometry=stage["geometry"], spawn=stage["geometry"]["spawn"],
                            door=stage["geometry"]["door_outer"], relative_description=stage["name"])
    target.update(door_theme=stage["name"], numbering_status="first_campaign_platforms_replay_confirmed",
                  solution_steps=[stage["solution"]],
                  mechanics=[dict(description=m, basis="指定Poki正常输入与可见Canvas") for m in stage["mechanic"]],
                  unverified=[gap], ready_for_1_to_1=False)
    target["evidence"].append(dict(source_id="POKI-LIVE", url=audit["target_url"],
        build_id=audit["build_id"], original_success_observed=True,
        kind="canonical_mapping_correction", screenshots=["research/" + e for e in mapping_evidence]))

for target in catalog["levels"]:
    if not target["id"].startswith("2-2-"):
        continue
    target["misassigned_platforms_record"] = {
        "canonical_id": target["id"].replace("2-2-", "1-6-"),
        "evidence": [e for e in target["evidence"] if e.get("source_id") != "S7"],
    }
    target["evidence"] = [e for e in target["evidence"] if e.get("source_id") == "S7"]
    for e in target["evidence"]:
        e["current_build_scope"] = "历史第二门录像；当前Part II关卡尚未完成逐关对照，不能视为通关证明。"
    target.update(spec_status="video_partial", numbering_status="actual_part_two_second_door_pending",
                  win_condition="未核实：当前Part II第二门的逐关来源通关与本地实现待完成。",
                  solution_steps=["从已恢复的紫色Part II第二门继续实玩，逐关留证后重建。"],
                  mechanics=[dict(description="待实玩当前Part II第二门；旧Platforms机关已归1-6。",
                                  basis="编号纠正，非当前关卡机关证据")],
                  unverified=[correction, gap], ready_for_1_to_1=False)
    target["layout"].update(geometry={}, spawn=None, door=None,
        relative_description=f"Part II第二门第{target['stage']}小关（待实玩）")
    if target["stage"] == 1:
        target["layout"].update(spawn=[78,222,12,30], door=[858,216,36,36],
            geometry=dict(walls=[30,930], ceiling_bottom=72, floor_top=252,
                          column_x=[138,534], column_top=180,
                          spike_pits=[[318,288,108],[642,288,108]]))
        target["initial_observation_only"] = "首关初态与方柱下半截横移已观察；未完成原作通关，不计入主路线核验。"

# Give every actual source win the same auditable build/file contract.
for target in catalog["levels"]:
    if target["spec_status"] != "poki_live_mechanic_and_solution":
        continue
    observation = next(x for x in audit["levels"] if x["id"] == target["id"])
    assert observation["original_success_observed"]
    if any(e.get("source_id") == "POKI-LIVE" and e.get("original_success_observed")
           for e in target["evidence"]):
        continue
    files = []
    for e in target["evidence"]:
        for f in e.get("files", []):
            if f.startswith("poki-live/") and (research / f).is_file():
                files.append("research/" + f)
    assert files, target["id"]
    target["evidence"].append(dict(source_id="POKI-LIVE", url=audit["target_url"],
        build_id=audit["build_id"], original_success_observed=True,
        kind="visible_canvas_and_normal_input", screenshots=files))

counts = Counter(x["spec_status"] for x in catalog["levels"])
assert counts["poki_live_mechanic_and_solution"] == len(audit["levels"]) == 84
catalog["meta"]["counts_by_status"] = dict(counts)
catalog["meta"]["revision_notes"].append("2026-11-25 编号纠正：" + correction + " 当前84条来源/本地主路线，85个带reference实现。旧89/90为重复计数，已撤回。")
audit["active_audit"] = dict(id="2-2-1", initial_only=True,
    next="继续真正Part II第二门；补首关完整原作路线并重建。")
audit["replica_verification"]["platforms_refresh_browser"] = "../../only-one-door-replica/tests/poki-platforms-refresh-browser.json"
audit["remaining_work"][0] = audit["active_audit"]["next"]
replay.update(status="first-campaign-platforms-replay-corrected",
    map_label_observed="Platforms", map_campaign=1, mapping_verified=True,
    numbering_correction=correction, mapping_evidence=mapping_evidence,
    next=audit["active_audit"]["next"])
old_source["current_replay"] = dict(record="poki-second-door-live-observations.json",
    correction=correction, branch_retained=["第三关整塔下沉","第四关后方台再消失"])
write(research / "poki-second-door-live-observations.json", replay)
write(research / "poki-platform-observations.json", old_source)
write(research / "poki-live-observations.json", audit)
write(reverse / "outputs/levels.json", catalog)

checkpoint = read(research / "poki-second-door-continuation-checkpoint.json")
checkpoint["mapping_correction"] = dict(detail=correction, evidence=mapping_evidence)
checkpoint["completed_batch"].update(
    working_ids=[f"1-6-{i}" for i in range(1,6)],
    canonical_source_and_local_routes=84, reference_implementations=85,
    browser_results="../../only-one-door-replica/tests/poki-platforms-refresh-browser.json",
    current_all_routes="See current mapping route log; historical222 includes duplicated2-2 implementations")
checkpoint["next_source_entry"] = dict(id="2-2-1", map_campaign=2,
    mapping_verified=True, state="actual-first-stage-observed-not-yet-won",
    raw_directory="/tmp/poki-part-two-raw", evidence=mapping_evidence)
checkpoint["browser_interruption"]["restored_task_space_id"] = 4
write(research / "poki-second-door-continuation-checkpoint.json", checkpoint)

summary = (
    "Platforms复玩已正确归1-6-1至5，旧2-2重复计数撤回。当前84条来源/本地主路线、85个带reference实现；"
    "原作总数仍未核实，精确1:1全部false。真正Part II第二门已进入并采到绿色方柱/刺坑初态，尚未通关。")
link = "[地图与编号纠正](../2026-11-20/only-one-door-reverse/research/poki-second-door-live-observations.json)"
heading = "### 2026-11-25 · Platforms归位与Part II入口恢复"
details = {
    "README.md": correction + "\n\n" + audit["active_audit"]["next"],
    "01-architecture.md": "`shapes.js`现为第一组Platforms复玩数据，由levels按1-6编号替换。原先2-2重复实现已移除；真正2-2等待当前来源逐关重建。",
    "02-runtime.md": "保留三截台依次坠落、五台整排折返缩窄、整塔下沉、后方窄台消失和倒数第二阶上升。第三关最后一层同时向右起跳，落台边立即再跳；不会在塔下沉时慢走。",
    "03-level-data.md": "四处旧编号的原始文件名保留作追溯，观测对象已改为1-6。2-2工作目录条目撤回live状态，首关只登记78/222出生、858/216门、138/534方柱与318/642刺坑的初态。Balls的紫色Part II地图证据支持2-1映射。",
    "04-running-and-testing.md": "当前验证见`tests/poki-platforms-refresh-browser.json`：五条主线、十条错路和五次R重开。第三关不跳被挤落、顶层等待随塔坠落均应失败；第四关后方台消失保留。旧poki-shapes-browser报告只对应错误工作编号下的历史实现，不能用于当前2-2验收。",
    "05-research-and-release.md": correction + "\n\n" + gap + "\n\n" + audit["active_audit"]["next"],
}
for name, body in details.items():
    path = wiki / name
    text = path.read_text()
    text = re.sub(r"\n### 2026-11-25 · 第二门(?:前两关|五关)当前构建核验[\s\S]*$", "", text)
    text = re.sub(r"\n### 2026-11-25 · Platforms归位与Part II入口恢复[\s\S]*$", "", text)
    lines = text.splitlines()
    if len(lines) > 2:
        lines[2] = summary + " " + link
    path.write_text("\n".join(lines).rstrip() + "\n\n" + heading + "\n\n" + summary + " " + link + "\n\n" + body + "\n")

for filename in ["poki-baseline.md", "sources.md"]:
    path = reverse / "outputs" / filename
    text = re.sub(r"\n### 2026-11-25 · 第二门(?:前两关|五关)当前构建核验[\s\S]*$", "", path.read_text())
    path.write_text(text.rstrip() + "\n\n" + heading + "\n\n" + summary + "\n\n" +
        "[编号与来源复核](../research/poki-second-door-live-observations.json)\n\n" + correction + "\n")
path = reverse / "outputs/level-spec.md"
text = path.read_text()
for n in range(1,6):
    ident = f"2-2-{n}"
    target = next(x for x in catalog["levels"] if x["id"] == ident)
    block = f"#### {ident}：Part II第二门第{n}小关（待实玩）\n\n{correction}\n\n"
    block += target["win_condition"] + "\n\n" + target.get("initial_observation_only","当前小关尚未采到。") + "\n"
    text, count = re.subn(rf"#### {ident}：[^\n]*\n[\s\S]*?(?=\n#### |\Z)", lambda m: block, text, count=1)
    assert count == 1
path.write_text(text)
print(json.dumps(dict(corrected_source_routes=84, duplicated_routes_removed=5,
    current_reference_implementations=85, ready_for_1_to_1=False), ensure_ascii=False))
