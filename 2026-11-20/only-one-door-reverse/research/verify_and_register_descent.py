"""Verify the current fourth room and register its visible source passage."""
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
raw = research / "poki-live/part-two-fourth-door-raw"


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


browser = read(replica / "tests/poki-part-two-descent-browser.json")
assert [(r["mode"], r["end"], r["cause"]) for r in browser["results"]] == [
    ("main", "won", ""), ("right", "dead", "fall"), ("no-retreat", "dead", "fall")]
assert browser["results"][0]["completed"]
retry = read(replica / "tests/poki-part-two-descent-retry.json")
assert len(retry) == 3 and all(r["time"] == 0 and not any(r["events"]) for r in retry)
assert Path("/tmp/descent-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
assert "fidelity checks passed:" in Path("/tmp/descent-shared.log").read_text()
for name in ["browser", "all-routes", "shared"]:
    shutil.copyfile("/tmp/descent-" + name + ".log", replica / "tests" / ("poki-part-two-descent-" + name + ".log"))
prefixes = ("poki4-stage4-activated-retreat", "poki4-stage4-first-lower-wait",
            "poki4-stage4-right.", "poki4-stage4-right-", "poki4-stage4-lower-hop",
            "poki4-stage4-after-wait-hop", "poki4-stage5-reset-observe")
for path in Path("/tmp/poki-part-two-fourth-door-raw").iterdir():
    if path.name.startswith(prefixes):
        shutil.copyfile(path, raw / path.name)
source = read(raw / "poki4-stage4-activated-retreat.json")
successor = read(raw / "poki4-stage5-reset-observe.json")
assert source["actionError"] is None and successor["actionError"] is None
assert any(r.get("door", {}).get("x") == 36 for r in source["records"] if r.get("door"))
last = successor["records"][-1]
assert last["progress"] == [True] * 5
assert last["player"] == {"x": 78, "y": 375, "w": 12, "h": 30}

comparisons = []
for source_image, local_image, label, exclusions in [
    ("poki4-stage4-activated-retreat-1-initial.png", "2-4-4-descent-browser-main-start.png",
     "initial", [(788, 138, 830, 185)]),
    ("poki4-stage4-first-lower-wait-22-frame-156.png", "2-4-4-descent-browser-main-pillar-down.png",
     "pillar-down", [(98, 130, 150, 185), (445, 130, 525, 220)]),
]:
    a = np.asarray(Image.open(raw / source_image).convert("RGB"))
    b = np.asarray(Image.open(replica / "tests" / local_image).convert("RGB"))
    assert a.shape == b.shape == (540, 960, 3)
    ma, mb = np.all(a == [58, 105, 85], axis=2), np.all(b == [58, 105, 85], axis=2)
    roi = np.ones(ma.shape, dtype=bool)
    roi[:72] = False
    for left, top, right, bottom in exclusions + [(488, 350, 544, 405)]:
        roi[top:bottom, left:right] = False
    iou = int(np.sum((ma & mb) & roi)) / int(np.sum((ma | mb) & roi))
    assert iou == 1.0, (label, iou)
    pair = Image.new("RGB", (1920, 540))
    pair.paste(Image.fromarray(a), (0, 0)); pair.paste(Image.fromarray(b), (960, 0))
    filename = "2-4-4-descent-" + label + "-source-local.png"
    pair.save(research / filename)
    comparisons.append({"source": "poki-live/part-two-fourth-door-raw/" + source_image,
        "local": "../../only-one-door-replica/tests/" + local_image,
        "comparison": filename, "terrain_iou": iou, "changed_pixels": int(np.sum((ma ^ mb) & roi)),
        "hud_doors_players_excluded": True, "ready_for_1_to_1": False})
write(research / "poki-part-two-descent-pixels.json", {
    "comparisons": comparisons, "ready_for_1_to_1": False,
    "limits": "Two static terrain states match. This does not establish exact trigger timing, translations, offscreen pillar extent, angular speed, slope release, doors, player, HUD or phone play."})

pending = "原作完整通路及稳定第五关已记录；本地一主路、两条跌落反例、三次R与222路线回归通过。初态与竖柱下移后的两幅静态地形匹配；速度、触发窗口、陡坡脱离、画面外竖柱长度、门、角色、HUD和手机仍需精确核验。"
stage = {"id": "2-4-4", "name": "竖柱退开下移，触发下板后跳回等翻转",
    "geometry": {"spawn": [798, 150, 12, 30], "door": [498, 360, 36, 36],
        "side_walls": [[0, 0, 30, 540], [930, 0, 30, 540]],
        "upper_left_floor": [30, 180, 435, 36], "upper_right_floor": [678, 180, 252, 36],
        "middle_block": [498, 180, 180, 252], "lower_floor": [30, 396, 468, 36],
        "visible_initial_pillar": [570, 0, 36, 180],
        "pillar_lower_stable_state": [462, 180, 36, 252],
        "pillar_after_lower_switch_y": 432,
        "rotating_boards": [[156, 198, 252, 36], [804, 198, 252, 36], [339, 414, 252, 36]],
        "offscreen_initial_pillar_top_inferred": -72, "measurement_resolution": 3},
    "mechanic": "向左持续走时竖柱先退至462，再下移填住上层缺口；左长板翻转让角色落到下层。下方凸起把竖柱继续下移，中段长板随后逆时针半圈翻转。",
    "solution": "从上右出生向左走到底并落到下层；到x174附近等竖柱下移。接近x255时跳起，继续到x270触发中板后马上折返至x204，等板转完再向右；本轮在x438附近补跳后进门。",
    "fail_conditions": ["一直向右触发右板翻转，掉出房间。",
        "下层直接向右走，或早跳后不在中段折返，会随长板失去支撑而跌落。",
        "折返过早不能触发中板，下一次走过去仍会翻转。",
        "在x240过早起跳再折返，返回固定板时已降到地板以下。"],
    "original_success_observed": True, "original_success_recording_complete": True,
    "source_route_record_note": "activated-retreat's final failure occurs in the next room; the fourth room gate passage, transition and distinct successor precede it. A separate R capture confirms stable fifth-room HUD and spawn.",
    "replica_rebuilt": True, "replica_browser_success": True, "ready_for_1_to_1": False,
    "successor": "poki-live/part-two-fourth-door-raw/poki4-stage5-reset-observe-0-stable-next-room-initial.png",
    "evidence": ["poki-live/part-two-fourth-door-raw/" + p.name for p in sorted(raw.iterdir())
                 if p.name.startswith(prefixes)],
    "browser": "../../only-one-door-replica/tests/poki-part-two-descent-browser.json",
    "retry": "../../only-one-door-replica/tests/poki-part-two-descent-retry.json",
    "pixels": "poki-part-two-descent-pixels.json", "pending": pending}
write(research / "poki-part-two-rotation-4-source.json", stage)
catalog_path = root / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
target = next(l for l in catalog["levels"] if l["id"] == stage["id"])
target.update(numbering_status="part_two_fourth_door_confirmed", spec_status="poki_live_mechanic_and_solution",
    door_theme=stage["name"], layout={"coordinate_system": "960x540 visible pixels; dynamics reconstructed",
        "geometry": stage["geometry"], "relative_description": stage["name"]},
    mechanics=[{"description": stage["mechanic"], "basis": "Normal input and visible source canvas"}],
    solution_steps=[stage["solution"]], fail_conditions=stage["fail_conditions"],
    win_condition="Source passage followed by stable fifth room; current local browser passage observed.",
    unverified=[pending], ready_for_1_to_1=False)
target["evidence"] = [e for e in target["evidence"] if e.get("kind") != "source_descent_and_browser"] + [{
    "kind": "source_descent_and_browser", "source_id": "POKI-LIVE", "url": "https://poki.com/zh/g/level-devil",
    "original_success_observed": True, "files": ["research/poki-part-two-rotation-4-source.json",
        "research/poki-part-two-descent-pixels.json", "../only-one-door-replica/tests/poki-part-two-descent-browser.json"]}]
status_counts = dict(collections.Counter(l["spec_status"] for l in catalog["levels"]))
refs = int(subprocess.check_output(["node", "-e",
    "console.log(require('./outputs/js/levels').filter(l=>l.reference).length)"], cwd=replica))
counts = {"canonical_source_and_local_routes": status_counts["poki_live_mechanic_and_solution"],
    "reference_implementations": refs, "actual_runtime_routes": 222, "additional_original_only_routes": 0}
assert counts["canonical_source_and_local_routes"] == 98 and refs == 99
current = "Part II第四门第四关原作与本地实玩通过；累计98条来源/本地主路、99个reference、222条本地路线。竖柱退开下移与三板翻转已重建，一主路、两失败路线、三次R通过；继续第五关。动态精确1:1、真实总数、HUD和手机未核验。"
active = {"id": "2-4-5", "original_success_observed": False, "replica_rebuilt": False,
    "initial_spawn": [78, 375, 12, 30], "initial_door": [30, 144, 36, 36],
    "initial_floor": [0, 405, 210, 18], "visible_round_support_centers": [
        [228, 198], [480, 198], [732, 198], [480, 342], [264, 450], [696, 450]],
    "stable_image": stage["successor"], "latest_source": "poki-live/part-two-fourth-door-raw/poki4-stage5-reset-observe.json",
    "remaining": "继续第四门第五关及全部后续主线；之后补Balls首关、16-1连续来源、动态参数、地图脸/真实总数、HUD和手机。"}
catalog["meta"]["counts_by_status"] = status_counts
if current not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(current)
write(catalog_path, catalog)
checkpoint = read(research / "poki-part-two-fourth-door-checkpoint.json")
checkpoint["stages"] = [s for s in checkpoint["stages"] if s["id"] != stage["id"]] + [stage]
checkpoint.update(counts=counts, active_entry=active)
checkpoint["quality_descent"] = {
    "first_round": "原作右走、左走停柱、持续顶柱、下层早跳、连续跳、早退和晚退对照；晚起跳并触发后折返成功，稳定第五关确认。",
    "comparison": "多个PNG表明竖柱是平移而非转动。首版承载会把板下角色拉到上面，使原作失败的直走也赢；限制新增快板在陡坡继续承载，保留旧方块流程。独立像素比较定位120个凸起轮廓像素并修正。",
    "second_round": "最终浏览器主路won，两错路fall，三次R全恢复；222/222与共享回归通过，初态与柱下移静态地形IoU均1.0。动态与手机不冒称1:1。"}
write(research / "poki-part-two-fourth-door-checkpoint.json", checkpoint)
continuation = read(research / "poki-second-door-continuation-checkpoint.json")
continuation["completed_part_two_rotations"].update(ids=["2-4-1", "2-4-2", "2-4-3", "2-4-4"], **counts)
continuation["next_source_entry"] = active; continuation["remaining"][0] = active["remaining"]
write(research / "poki-second-door-continuation-checkpoint.json", continuation)
audit = read(research / "poki-live-observations.json")
audit["levels"] = [s for s in audit["levels"] if s["id"] != stage["id"]] + [stage]
audit["active_audit"] = active
audit["replica_verification"].update(part_two_descent_browser=stage["browser"],
    part_two_descent_pixels=stage["pixels"],
    current_all_routes="../../only-one-door-replica/tests/poki-part-two-descent-all-routes.log")
write(research / "poki-live-observations.json", audit)
artifact = read(research / "artifact-audit.json")
artifact.update(spec_status_counts=status_counts, live_wins_with_matching_build_and_screenshots=98)
write(research / "artifact-audit.json", artifact)
heading = "### 2026-11-25 · 竖柱下移与翻板折返"
link = "[竖柱翻板关来源与实玩证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-rotation-4-source.json)"
for path in wiki.glob("*.md"):
    lines = path.read_text().splitlines(); lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n\n" + pending + "\n"
    path.write_text(text)
baseline = root / "only-one-door-reverse/outputs/poki-baseline.md"
text = baseline.read_text()
if heading not in text:
    baseline.write_text(text.rstrip() + "\n\n" + heading + "\n\n" + current +
        "\n\n[竖柱翻板关证据](../research/poki-part-two-rotation-4-source.json)\n")
links, broken = 0, []
for path in wiki.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" in url or url.startswith("#"):
            continue
        links += 1
        if not (path.parent / url.split("#")[0]).exists():
            broken.append((str(path), url))
assert not broken, broken
write(research / "poki-part-two-descent-registration.json", {"counts": counts, "wiki_links": links,
    "broken_links": broken, "comparisons": comparisons, "next": active, "ready_for_1_to_1": False})
print(json.dumps({"counts": counts, "terrain_iou": [c["terrain_iou"] for c in comparisons],
    "wiki_links": links, "next": active["id"]}, ensure_ascii=False))
