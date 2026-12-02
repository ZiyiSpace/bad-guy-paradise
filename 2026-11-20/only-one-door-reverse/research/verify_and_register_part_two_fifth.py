"""Freeze the portal solution and register current source/browser evidence."""
import collections
import json
import re
import shutil
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

root = Path(__file__).resolve().parents[2]
research = root / "only-one-door-reverse/research"
replica = root / "only-one-door-replica"
wiki = root.parent / "code-wiki"
raw = research / "poki-live/part-two-shapes-raw"


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


tags = [
    "poki4-stage5-two-box-probe",
    "poki4-stage5-portal-return-probe",
    "poki4-stage5-portal-return-grounded",
    "poki4-stage5-portal-return-fast",
]
files = []
for tag in tags:
    data = read(Path("/tmp/poki-part-two-raw") / (tag + ".json"))
    assert not data["actionError"]
    names = [tag + ".json", tag + "-action.js"] + [x["file"] for x in data["images"]]
    for name in names:
        shutil.copyfile(Path("/tmp/poki-part-two-raw") / name, raw / name)
        files.append("poki-live/part-two-shapes-raw/" + name)
positive = read(raw / (tags[-1] + ".json"))
assert positive["records"][-1]["progress"] == [False] * 5
assert any(x["state"] == "empty-bottom-descent" for x in positive["images"])
final_image = np.asarray(Image.open(raw / positive["images"][-1]["file"]).convert("RGB"))
assert np.mean((final_image[:, :, 2] > final_image[:, :, 0]) &
               (final_image[:, :, 2] > final_image[:, :, 1])) > .7

browser = read(replica / "tests/poki-part-two-fifth-browser.json")
assert [(x["mode"], x["end"], x["cause"]) for x in browser["results"]] == [
    ("main", "won", ""), ("miss-box", "dead", "spike"), ("wait-return", "dead", "saw")
]
retry = read(replica / "tests/poki-part-two-fifth-retry.json")
assert retry["box"] == [750, 36, 0, 0, True] and not retry["bridge"]
for src, name in [
    ("/tmp/shape5-browser.log", "poki-part-two-fifth-browser.log"),
    ("/tmp/shape5-all-routes.log", "poki-part-two-fifth-all-routes.log"),
    ("/tmp/shape5-first-regression.log", "poki-part-two-fifth-first-regression.log"),
    ("/tmp/shape5-shared-regression.log", "poki-part-two-fifth-shared-regression.log"),
]:
    shutil.copyfile(src, replica / "tests" / name)
assert (replica / "tests/poki-part-two-fifth-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
counts = json.loads(subprocess.check_output([
    "node", "-e", "const l=require('./outputs/js/levels');console.log(JSON.stringify({"
    "runtime:l.length,chapters:l.reduce((a,x)=>(a[x.chapter||1]=(a[x.chapter||1]||0)+1,a),{}),"
    "references:l.filter(x=>x.reference).length}));"
], cwd=replica, text=True))
assert counts == {"runtime": 222, "chapters": {"1": 80, "2": 66, "3": 76}, "references": 90}

a = np.asarray(Image.open(raw / "poki4-stage5-portal-return-fast-0-stable-original-initial.png").convert("RGB"))
b = np.asarray(Image.open(replica / "tests/2-2-5-browser-main-start.png").convert("RGB"))
assert a.shape == b.shape == (540, 960, 3)
ma, mb = (np.all(x == [87, 150, 117], axis=2) for x in (a, b))
roi = np.ones(ma.shape, dtype=bool)
roi[:64] = False
roi[390:435, 820:900] = False
roi[450:470, 670:722] = False
intersection, union = int(np.sum(ma & mb & roi)), int(np.sum((ma | mb) & roi))
comparison = Image.new("RGB", (1920, 540))
comparison.paste(Image.fromarray(a), (0, 0))
comparison.paste(Image.fromarray(b), (960, 0))
comparison.save(research / "poki-part-two-fifth-source-local.png")
pixels = {
    "id": "2-2-5", "terrain_iou": intersection / union,
    "changed_pixels": int(np.sum((ma ^ mb) & roi)),
    "source": "poki-live/part-two-shapes-raw/poki4-stage5-portal-return-fast-0-stable-original-initial.png",
    "local": "../../only-one-door-replica/tests/2-2-5-browser-main-start.png",
    "comparison": "poki-part-two-fifth-source-local.png",
    "exclusions": {"hud_top_rows": 64, "door_and_spiral": [820, 390, 900, 435],
                   "spike_tips": [670, 450, 722, 470]},
    "limit": "Initial terrain mask only. Door, spiral, spike tips, HUD and dynamic motion are excluded.",
    "ready_for_1_to_1": False,
}
write(research / "poki-part-two-fifth-pixels.json", pixels)

stage = {
    "id": "2-2-5", "name": "运箱填坑后传回顶层，再抢跑下楼",
    "original_success_observed": True, "original_success_recording_complete": True,
    "replica_rebuilt": True, "replica_browser_success": True, "ready_for_1_to_1": False,
    "geometry": {
        "spawn": [870, 42, 12, 30], "door": [858, 396, 36, 36],
        "top_box": [750, 36, 36, 36], "shelf_backbone": [606, 0, 36, 324],
        "ceiling": [642, 0, 288, 36],
        "shelves": [[750, 72, 180, 36], [642, 144, 180, 36], [750, 216, 180, 36],
                    [606, 288, 216, 36], [642, 360, 288, 36]],
        "pit": [672, 432, 48, 36], "spiral": [822, 396, 36, 36],
        "measurement_resolution": 3,
    },
    "solution": "左推顶箱落第二架，走到左侧并等箱落稳；右推落第三架，右跳越箱并落地再左推落第四架。右推落末架，右跳越箱并落地再左推到地面。站到箱左侧后右推填672..720坑，右行触822附近螺旋，传回顶层。坑仍填好、箱和螺旋消失，立即左下到第二架，再交错右、左、右、左下楼；越出台阶后在下落中尽早折返，落底即右跑进门。原作连续记录真实回到紫色主地图。",
    "mechanic": "单箱逐层侧推填坑，方形螺旋只用一次并传回顶层，保持已填坑和追击齿轮进度。第二次不需要新箱，返程必须赶在持续向右推进并变大的五个竖列齿轮前通过。",
    "pending": "源作回图与当前本地浏览器主路已证实，精确箱体重力/空中摩擦、填坑对齐与触发、齿轮出现/增长/移速、螺旋显露的精确条件、传送动画和控制时窗仍为重建；初态掩码不代表精确1:1或手机验证。",
    "evidence": files,
    "browser": "../../only-one-door-replica/tests/poki-part-two-fifth-browser.json",
    "retry": "../../only-one-door-replica/tests/poki-part-two-fifth-retry.json",
    "pixels": "poki-part-two-fifth-pixels.json",
    "source_state_label_correction": "早期把螺旋扩散标成death、把返程误称第二次运箱；原始动作标签保留。连续记录中坑保留、顶层无箱、螺旋消失、最终主地图推翻这两个解释。最后脚本仍标empty-floor-to-door，因为人物进门时已消失；结果以真实回图判定。",
}
current_counts = {
    "canonical_source_and_local_routes": 89, "reference_implementations": 90,
    "actual_runtime_routes": 222, "additional_original_only_routes": 0,
}
next_entry = {"id": "2-3-1", "original_success_observed": False,
              "replica_rebuilt": False, "remaining": "继续紫色地图第三门，先实玩主路、机关和错路再替换旧模板；随后继续所有主线。"}
quality = {
    "first_round": "原作连续填坑/传送/返程实玩及本地完整路线，发现空中折返漏箱和箱体下落差异并修订。",
    "comparison": "普通失败/传送两种解释用连续保留状态区分；地面再推与空中折返对照；原作PNG与当前浏览器初态掩码独立比较。",
    "second_round": "当前浏览器主路won、漏箱spike、传送后停留saw、R恢复通过；222/222路线、首关六项与shared fidelity回归通过。",
    "remaining": stage["pending"] + " 后续主线、Balls首关、16-1连续来源、地图脸/总数与手机仍待完成。",
}
write(research / "poki-part-two-fifth-checkpoint.json", {
    "date": "2026-11-25", "stage": stage, "counts": current_counts,
    "quality": quality, "next_source_entry": next_entry,
})
observations_path = research / "poki-part-two-shapes-live-observations.json"
observations = read(observations_path)
observations["stages"] = [x for x in observations["stages"] if x["id"] != "2-2-5"] + [stage]
observations.update(current_counts=current_counts, quality_fifth=quality,
                    next=next_entry["remaining"])
write(observations_path, observations)
checkpoint_path = research / "poki-second-door-continuation-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint["completed_part_two_fifth"] = {"evidence": "poki-part-two-fifth-checkpoint.json", **current_counts}
checkpoint["next_source_entry"] = next_entry
checkpoint["remaining"][0] = next_entry["remaining"]
write(checkpoint_path, checkpoint)
audit_path = research / "poki-live-observations.json"
audit = read(audit_path)
audit["levels"] = [x for x in audit["levels"] if x["id"] != "2-2-5"] + [stage]
audit["active_audit"] = next_entry
audit["replica_verification"].update(
    part_two_fifth_browser=stage["browser"], part_two_fifth_pixels=stage["pixels"],
    current_all_routes="../../only-one-door-replica/tests/poki-part-two-fifth-all-routes.log")
write(audit_path, audit)
catalog_path = root / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
target = next(x for x in catalog["levels"] if x["id"] == "2-2-5")
target.update(
    numbering_status="purple_part_two_second_door_confirmed",
    spec_status="poki_live_mechanic_and_solution", door_theme=stage["name"],
    layout={"coordinate_system": "960x540 visible pixels; motion remains reconstructed",
            "geometry": stage["geometry"], "spawn": stage["geometry"]["spawn"],
            "door": stage["geometry"]["door"], "relative_description": stage["name"]},
    mechanics=[{"description": stage["mechanic"], "basis": "Normal input and visible source canvas"}],
    solution_steps=[stage["solution"]],
    win_condition="Continuous original map return and current local browser passage verified.",
    fail_conditions=["未填坑直接过底部会落刺", "传送后停留或返程慢会被齿轮追上"],
    unverified=[stage["pending"]], ready_for_1_to_1=False)
target["evidence"] = [x for x in target["evidence"] if x.get("kind") != "continuous_box_portal_return_and_local_browser"]
target["evidence"].append({
    "source_id": "POKI-LIVE", "url": "https://poki.com/zh/g/level-devil",
    "build_id": "1cadebb3-d6cc-49ba-872b-a78291c7b895", "original_success_observed": True,
    "kind": "continuous_box_portal_return_and_local_browser",
    "files": ["research/" + x for x in files] + [
        "research/poki-part-two-fifth-checkpoint.json", "research/poki-part-two-fifth-pixels.json",
        "../only-one-door-replica/tests/poki-part-two-fifth-browser.json"]})
status_counts = dict(collections.Counter(x["spec_status"] for x in catalog["levels"]))
catalog["meta"]["counts_by_status"] = status_counts
note = "2026-11-25：真正Part II第二门第5关连续回图，重建单箱填坑/一次返顶传送/齿轮追击；累计89条来源/本地主路、90个reference、222条本地运行路线。精确1:1与手机仍未核验。"
if note not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(note)
write(catalog_path, catalog)
artifact_path = research / "artifact-audit.json"
artifact = read(artifact_path)
artifact.update(spec_status_counts=status_counts, live_wins_with_matching_build_and_screenshots=89)
write(artifact_path, artifact)
current = "真正Part II第二门五关已重建并通过当前浏览器主路、错路和R。当前89条来源/本地主路线、90个reference实现、222条本地运行路线；第5关连续原作确认填坑后传回顶层再抢跑回图。继续第三门及后续主线；精确1:1、真实总数和手机仍未核验。"
link = "[第5关来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-fifth-checkpoint.json)"
heading = "### 2026-11-25 · 第五关填坑传送与抢跑返程已核实"
for path in wiki.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    text = text.replace(
        "**221 个运行关卡**：第一章 80、第二章 65、第三章 76。考据仍保留222个历史工作编号；真正2-2-5未过门重建，尚未放回运行数组。",
        "**222 个运行关卡**：第一章 80、第二章 66、第三章 76。考据保留222个历史工作编号；真正Part II第二门五关已补回运行数组。运行计数不代表原作真实总数已核实。")
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n\n浏览器：主路通过、漏箱落刺、传送后停留被齿轮追击、R完整恢复；222条本地路线与已有推箱/公共机制回归通过。\n"
    path.write_text(text)
baseline = root / "only-one-door-reverse/outputs/poki-baseline.md"
text = baseline.read_text()
if heading not in text:
    baseline.write_text(text.rstrip() + "\n\n" + heading + "\n\n" + current +
                        "\n\n[第5关证据](../research/poki-part-two-fifth-checkpoint.json)\n")
broken, links = [], 0
for path in wiki.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" in url or url.startswith("#"):
            continue
        links += 1
        if not (path.parent / url.split("#")[0]).exists():
            broken.append((str(path), url))
assert not broken, broken
write(research / "poki-part-two-fifth-registration.json", {
    "counts": current_counts, "runtime_chapters": counts["chapters"],
    "browser_main_wins": 1, "browser_wrong_route_deaths": 2, "browser_resets": 1,
    "wiki_local_links": links, "broken_links": broken, "terrain_iou": pixels["terrain_iou"],
    "ready_for_1_to_1": False, "next": next_entry,
})
print(json.dumps({"counts": current_counts, "wiki_links": links,
                  "terrain_iou": pixels["terrain_iou"], "next": next_entry["id"]}, ensure_ascii=False))
