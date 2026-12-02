"""Register observed source/local results; never promote exact-motion status."""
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


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


browser = read(replica / "tests/poki-part-two-third-fourth-browser.json")
assert len(browser["results"]) == 6
assert [(r["id"], r["mode"], r["end"]) for r in browser["results"]] == [
    ("2-2-3", "main", "won"), ("2-2-3", "walk", "playing"), ("2-2-3", "shortcut", "dead"),
    ("2-2-4", "main", "won"), ("2-2-4", "walk", "dead"), ("2-2-4", "shortcut", "dead"),
]
assert len(read(replica / "tests/poki-part-two-third-fourth-retry.json")) == 2
for src, name in [
    ("/tmp/shapes34-browser.log", "poki-part-two-third-fourth-browser.log"),
    ("/tmp/shapes34-all-routes.log", "poki-part-two-third-fourth-all-routes.log"),
    ("/tmp/shapes34-first-regression.log", "poki-part-two-third-fourth-first-regression.log"),
    ("/tmp/shapes34-shared-regression.log", "poki-part-two-third-fourth-shared-regression.log"),
]:
    shutil.copyfile(src, replica / "tests" / name)
all_routes = (replica / "tests/poki-part-two-third-fourth-all-routes.log").read_text()
assert all_routes.rstrip().endswith("passed 221 / 221")
assert "ego's nodejs process exited" not in (replica / "tests/poki-part-two-third-fourth-browser.log").read_text()

counts = json.loads(subprocess.check_output([
    "node", "-e",
    "const l=require('./outputs/js/levels');console.log(JSON.stringify({"
    "runtime:l.length,chapters:l.reduce((a,x)=>(a[x.chapter||1]=(a[x.chapter||1]||0)+1,a),{}),"
    "references:l.filter(x=>x.reference).length}));"
], cwd=replica, text=True))
assert counts == {"runtime": 221, "chapters": {"1": 80, "2": 65, "3": 76}, "references": 89}

pixel_results = []
for stage in (3, 4):
    raw_name = f"poki4-stage{stage}-continuous-0-" + (
        "original-initial.png" if stage == 3 else "stable-original-initial.png")
    source = research / "poki-live/part-two-shapes-raw" / raw_name
    local = replica / f"tests/2-2-{stage}-browser-main-start.png"
    a = np.asarray(Image.open(source).convert("RGB"))
    b = np.asarray(Image.open(local).convert("RGB"))
    assert a.shape == b.shape == (540, 960, 3)
    ma = np.all(a == [87, 150, 117], axis=2)
    mb = np.all(b == [87, 150, 117], axis=2)
    roi = np.ones(ma.shape, dtype=bool)
    roi[:64] = False
    roi[350:435, 30:(140 if stage == 3 else 215)] = False
    intersection = int(np.sum(ma & mb & roi))
    union = int(np.sum((ma | mb) & roi))
    changed = int(np.sum((ma ^ mb) & roi))
    comparison = Image.new("RGB", (1920, 540))
    comparison.paste(Image.fromarray(a), (0, 0))
    comparison.paste(Image.fromarray(b), (960, 0))
    comparison_file = f"poki-part-two-stage{stage}-source-local.png"
    comparison.save(research / comparison_file)
    pixel_results.append({
        "id": f"2-2-{stage}", "source": str(source.relative_to(research)),
        "local": str(local.relative_to(replica)), "comparison": comparison_file,
        "terrain_rgb": [87, 150, 117], "intersection": intersection, "union": union,
        "changed_pixels": changed, "terrain_iou": intersection / union,
        "exclusions": {"hud_top_rows": 64, "left_door_region": [30, 350, 140 if stage == 3 else 215, 435]},
        "limit": "Initial terrain mask only; excludes HUD/door, not a dynamic or whole-image equivalence result.",
    })
write(research / "poki-part-two-third-fourth-pixels.json", {
    "method": "Independent PNG solid-color masks from source capture and current browser canvas.",
    "ready_for_1_to_1": False, "results": pixel_results,
})

batch_path = research / "poki-part-two-source-third-fourth-checkpoint.json"
batch = read(batch_path)
for stage in batch["source_only_verified"]:
    stage.update(replica_rebuilt=True, replica_browser_success=True,
                 browser="../../only-one-door-replica/tests/poki-part-two-third-fourth-browser.json",
                 retry="../../only-one-door-replica/tests/poki-part-two-third-fourth-retry.json",
                 pixels="poki-part-two-third-fourth-pixels.json",
                 conformity_status="source_continuous_and_local_browser_main_verified; exact_motion_unverified")
    stage["pending"] += " 本地侧推/宽桥逃门、主路和错路现已重建；上述精确条件及动态缩块仍未核验。"
batch["historical_section_name"] = "source_only_verified records now include local verification; preserved for existing links"
batch["counts"] = {
    "canonical_source_and_local_routes": 88, "reference_implementations": 89,
    "actual_runtime_routes": 221, "additional_original_only_routes": 0,
}
batch["local_quality"] = {
    "first_round": "Shared push-bound implementation and 120Hz main routes; first-stage six checks and shared fidelity.",
    "comparison": "Current browser keyboard routes versus offline routes and source PNG terrain masks; blocked blind walking distinguished from death.",
    "second_round": "Current browser: two wins, one blocked route, three deaths and two R restores; 221 routes pass; initial terrain masks match.",
    "remaining": "Stage3 shrinking/disappearance, precise motion/contact triggers, all later main stages and mobile verification remain unfinished.",
}
batch["next"] = "继续第5关门前方形机关及所有后续主线；补动态缩块、精确触发、连续来源缺口与手机实测。"
write(batch_path, batch)

observations_path = research / "poki-part-two-shapes-live-observations.json"
observations = read(observations_path)
for stage in batch["source_only_verified"]:
    index = next(i for i, x in enumerate(observations["stages"]) if x["id"] == stage["id"])
    observations["stages"][index] = stage
observations["quality_third_fourth"] = batch["local_quality"]
observations["current_counts"] = batch["counts"]
observations["next"] = batch["next"]
write(observations_path, observations)

checkpoint_path = research / "poki-second-door-continuation-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint["source_only_third_fourth"].update(replica_rebuilt=True, replica_browser_success=True)
checkpoint["actual_part_two_third_fourth"] = {**batch["counts"],
    "ids": ["2-2-3", "2-2-4"], "evidence": batch_path.name}
checkpoint["remaining"][0] = batch["next"]
write(checkpoint_path, checkpoint)

audit_path = research / "poki-live-observations.json"
audit = read(audit_path)
for stage in batch["source_only_verified"]:
    audit["levels"] = [x for x in audit["levels"] if x["id"] != stage["id"]] + [stage]
audit["active_audit"] = {**checkpoint["next_source_entry"], "next": batch["next"]}
audit["replica_verification"].update(
    part_two_third_fourth_browser="../../only-one-door-replica/tests/poki-part-two-third-fourth-browser.json",
    part_two_third_fourth_pixels="poki-part-two-third-fourth-pixels.json",
    current_all_routes="../../only-one-door-replica/tests/poki-part-two-third-fourth-all-routes.log")
write(audit_path, audit)

catalog_path = root / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
for stage in batch["source_only_verified"]:
    target = next(x for x in catalog["levels"] if x["id"] == stage["id"])
    geometry = stage["geometry"]
    target.update(
        numbering_status="purple_part_two_second_door_confirmed",
        spec_status="poki_live_mechanic_and_solution", door_theme=stage["name"],
        layout={"coordinate_system": "960x540 visible pixels; collision parameters remain reconstructed",
                "geometry": geometry, "relative_description": stage["name"],
                "spawn": geometry.get("spawn", geometry.get("stable_reset_spawn")),
                "door": geometry.get("door", geometry.get("initial_door"))},
        mechanics=[{"description": stage["mechanic"], "basis": "Current source normal input and visible canvas"}],
        solution_steps=[stage["solution"]],
        win_condition="Continuous source successor/HUD and current local browser passage verified.",
        fail_conditions=(["底块挡住直走；过早登块后落空", "上截正下方上跳撞头"] if stage["id"] == "2-2-3"
                         else ["上层不跳间隙会落刺", "先落左门再直接追回门会落空"]),
        unverified=[stage["pending"]], ready_for_1_to_1=False)
    target["evidence"].append({
        "source_id": "POKI-LIVE", "url": observations["reference_url"],
        "build_id": observations["reference_build"], "original_success_observed": True,
        "kind": "continuous_normal_input_visible_canvas_and_local_browser",
        "files": ["research/" + x for x in stage["evidence"]] + [
            "research/" + batch_path.name, "research/poki-part-two-third-fourth-pixels.json",
            "../only-one-door-replica/tests/poki-part-two-third-fourth-browser.json"]})
status_counts = dict(collections.Counter(x["spec_status"] for x in catalog["levels"]))
catalog["meta"]["counts_by_status"] = status_counts
catalog["meta"]["revision_notes"].append(
    "2026-11-25：真正Part II第二门第3/4小关连续来源及当前浏览器通过；累计88条来源/本地主路、89个reference、221条本地路线。第5关未过；初态地形一致不代表动态缩块、精确1:1或手机已核验。")
write(catalog_path, catalog)
artifact_path = research / "artifact-audit.json"
artifact = read(artifact_path)
artifact["spec_status_counts"] = status_counts
artifact["live_wins_with_matching_build_and_screenshots"] = 88
write(artifact_path, artifact)

current = (
    "真正Part II第二门前四关已重建并通过当前浏览器主路、错路和R。"
    "当前88条来源/本地主路线、89个reference实现、221条本地运行路线；第3/4关有连续原作与独立后继。"
    "第5关门前机关、精确1:1、真实总数和手机仍未核验。"
)
link = "[来源与当前浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-source-third-fourth-checkpoint.json)"
historical_heading = "### 2026-11-25 · 原作第三、四关连续通过，复刻待补"
for path in wiki.glob("*.md"):
    text = path.read_text()
    lines = text.splitlines()
    assert lines[2].startswith("真正Part II第二门前两关")
    lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    text = text.replace(
        "**219 个运行关卡**：第一章 80、第二章 63、第三章 76。考据仍保留222个历史工作编号；真正2-2-3至5未实玩重建，尚未放回运行数组。",
        "**221 个运行关卡**：第一章 80、第二章 65、第三章 76。考据仍保留222个历史工作编号；真正2-2-5未过门重建，尚未放回运行数组。")
    text = text.replace(historical_heading, historical_heading + "（历史记录，见下方更新）")
    text += (
        "\n### 2026-11-25 · 第三、四关已补入当前复刻\n\n" + current + " " + link +
        "\n\n浏览器两条主路通过，一条直走被挡、三条错路死亡，两个R恢复通过。"
        "纯色初态地形掩码与原作截图一致；动态縮块和消失时序尚未复现。"
        "下一步继续第5关门前方形机关及后续主线。\n")
    path.write_text(text)
baseline = root / "only-one-door-reverse/outputs/poki-baseline.md"
baseline.write_text(baseline.read_text().rstrip() +
    "\n\n### 2026-11-25 · 真正Part II第二门第三、四关\n\n" + current +
    "\n\n两条浏览器主路、一条被挡错路、三条死亡错路、两次R与221条本地路线通过。"
    "第3关cap缩小/消失、第4关变宽和逃门的精确条件仍待核实；初态地形IoU1.0只限排除HUD与门的纯色掩码。"
    "\n\n[原作与本地证据](../research/poki-part-two-source-third-fourth-checkpoint.json)\n")

broken = []
links = 0
for path in wiki.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" in url or url.startswith("#"):
            continue
        links += 1
        if not (path.parent / url.split("#")[0]).exists():
            broken.append((str(path), url))
assert not broken, broken
write(research / "poki-part-two-third-fourth-registration.json", {
    "counts": batch["counts"], "runtime_chapters": counts["chapters"],
    "browser_main_wins": 2, "browser_wrong_route_deaths": 3,
    "browser_wrong_route_blocked": 1, "browser_resets": 2,
    "wiki_local_links": links, "broken_links": broken,
    "terrain_iou": [x["terrain_iou"] for x in pixel_results],
    "ready_for_1_to_1": False, "next": batch["next"],
})
print(json.dumps({"counts": batch["counts"], "wiki_links": links, "terrain_iou": [x["terrain_iou"] for x in pixel_results]}, ensure_ascii=False))
