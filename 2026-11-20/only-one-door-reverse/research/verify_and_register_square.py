"""Register the third rotation room without changing previously verified entries."""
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


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


browser = read(replica / "tests/poki-part-two-square-browser.json")
assert [(x["mode"], x["end"], x["cause"]) for x in browser["results"]] == [
    ("main", "won", ""), ("straight", "dead", "fall"), ("early-exit", "dead", "fall")]
retry = read(replica / "tests/poki-part-two-square-retry.json")
assert len(retry) == 3 and all(x["time"] == 0 and not any(x["events"]) for x in retry)
assert Path("/tmp/square-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
assert "fidelity checks passed:" in Path("/tmp/square-shared.log").read_text()
for name in ["browser", "all-routes", "shared"]:
    shutil.copyfile(Path("/tmp") / ("square-" + name + ".log"),
                    replica / "tests" / ("poki-part-two-square-" + name + ".log"))
for path in Path("/tmp/poki-part-two-fourth-door-raw").iterdir():
    if path.name.startswith(("poki4-stage3-", "poki4-stage4-observe")):
        shutil.copyfile(path, raw / path.name)
shutil.copyfile("/tmp/fit-square-visible.py", research / "fit-square-visible.py")
fits = read(Path("/tmp/square-fit.log"))
write(research / "poki-part-two-square-source-fit.json", {
    "method": "Top-edge least squares and fourth angular moment on visible PNG terrain only.",
    "measurements": fits,
    "limits": "Angles of a square are ambiguous modulo 90 degrees. Connected terrain and 3px sampling bias the initial mask; this is not independent verification of exact angular timing or contact physics."})

color = np.array([58, 105, 85])
comparisons = []
for source, local, label, excluded in [
    ("poki4-stage3-full-route-0-initial.png", "2-4-3-square-browser-main-start.png", "initial",
     [(66, 243, 110, 290)]),
    ("poki4-stage3-straight-3-frame-54.png", "2-4-3-square-browser-main-bridge-raised.png", "bridge30",
     [(275, 104, 345, 219)]),
]:
    a = np.asarray(Image.open(raw / source).convert("RGB"))
    b = np.asarray(Image.open(replica / "tests" / local).convert("RGB"))
    assert a.shape == b.shape == (540, 960, 3)
    ma, mb = np.all(a == color, axis=2), np.all(b == color, axis=2)
    roi = np.ones(ma.shape, dtype=bool)
    roi[:72] = False
    for left, top, right, bottom in excluded + [(850, 244, 902, 298)]:
        roi[top:bottom, left:right] = False
    union = int(np.sum((ma | mb) & roi))
    iou = int(np.sum(ma & mb & roi)) / union
    if label == "initial":
        assert iou == 1.0, iou
    side = Image.new("RGB", (1920, 540))
    side.paste(Image.fromarray(a), (0, 0)); side.paste(Image.fromarray(b), (960, 0))
    comparison = "2-4-3-square-" + label + "-source-local.png"
    side.save(research / comparison)
    comparisons.append({"source": "poki-live/part-two-fourth-door-raw/" + source,
        "local": "../../only-one-door-replica/tests/" + local, "comparison": comparison,
        "terrain_iou": iou, "changed_pixels": int(np.sum((ma ^ mb) & roi)),
        "hud_doors_players_excluded": True, "ready_for_1_to_1": False})
write(research / "poki-part-two-square-pixels.json", {
    "comparisons": comparisons, "ready_for_1_to_1": False,
    "limits": "Initial terrain only is exact. The raised bridge comparison does not establish retreat/extension timing, square rotation, slope contact, doors, HUD or phone play."})

pending = "原作完整路线与稳定第四关已记录；本地一主路、两失败路线、三次R及222条回归通过。初态地形匹配，桥支点/撤回、方块转速变化、伸桥触发与接触、HUD、手机仍需精确核验。"
stage = {"id": "2-4-3", "name": "抬升桥撤走，旋转方块上等门台伸桥",
    "geometry": {"spawn": [78, 258, 12, 30], "door": [858, 252, 36, 36],
        "left_floor": [0, 288, 102, 252], "initial_bridge": [102, 288, 252, 18],
        "square": [354, 180, 252, 252], "door_floor": [858, 288, 102, 252],
        "full_exit_extension": [678, 288, 180, 18], "measurement_resolution": 3},
    "mechanic": "左细桥先抬至约30度，停顿后水平向左撤走；方块逆时针旋转并加快。右门台延迟向左伸桥，最终左沿678。",
    "solution": "从x285附近跳上方块，靠中心小跳维持位置，等右桥伸到678后向右跨上门台。普通输入完整录制后，稳定第四关上右出生/下左门布局确认通过。",
    "fail_conditions": ["一直右走从抬升桥尖掉落。",
        "上方块后不等右桥伸出，直接冲右侧空隙跌落。",
        "只在旋转方块上等待而不维持位置，会随旋转离开支撑面；部分等待路线曾录到跌落。"],
    "original_success_observed": True, "original_success_recording_complete": True,
    "replica_rebuilt": True, "replica_browser_success": True, "ready_for_1_to_1": False,
    "successor": "poki-live/part-two-fourth-door-raw/poki4-stage4-observe-3-final.png",
    "evidence": ["poki-live/part-two-fourth-door-raw/" + p.name for p in sorted(raw.iterdir())
                 if p.name.startswith(("poki4-stage3-", "poki4-stage4-observe"))],
    "browser": "../../only-one-door-replica/tests/poki-part-two-square-browser.json",
    "retry": "../../only-one-door-replica/tests/poki-part-two-square-retry.json",
    "pixels": "poki-part-two-square-pixels.json", "pending": pending}
write(research / "poki-part-two-rotation-3-source.json", stage)
catalog = read(root / "only-one-door-reverse/outputs/levels.json")
target = next(x for x in catalog["levels"] if x["id"] == stage["id"])
target.update(numbering_status="part_two_fourth_door_confirmed", spec_status="poki_live_mechanic_and_solution",
    door_theme=stage["name"], layout={"coordinate_system": "960x540 visible pixels; dynamics reconstructed",
        "geometry": stage["geometry"], "relative_description": stage["name"]},
    mechanics=[{"description": stage["mechanic"], "basis": "Normal input and visible source canvas"}],
    solution_steps=[stage["solution"]], fail_conditions=stage["fail_conditions"],
    win_condition="Stable source successor and current local browser passage observed.",
    unverified=[pending], ready_for_1_to_1=False)
target["evidence"] = [x for x in target["evidence"] if x.get("kind") != "source_square_and_browser"] + [{
    "kind": "source_square_and_browser", "source_id": "POKI-LIVE", "url": "https://poki.com/zh/g/level-devil",
    "original_success_observed": True, "files": ["research/poki-part-two-rotation-3-source.json",
        "research/poki-part-two-square-pixels.json", "../only-one-door-replica/tests/poki-part-two-square-browser.json"]}]
status_counts = dict(collections.Counter(x["spec_status"] for x in catalog["levels"]))
refs = int(subprocess.check_output(["node", "-e",
    "console.log(require('./outputs/js/levels').filter(l=>l.reference).length)"], cwd=replica))
counts = {"canonical_source_and_local_routes": status_counts["poki_live_mechanic_and_solution"],
    "reference_implementations": refs, "actual_runtime_routes": 222, "additional_original_only_routes": 0}
assert counts["canonical_source_and_local_routes"] == 97 and refs == 98
current = "Part II第四门第三关原作完整通路与本地实玩通过；累计97条来源/本地主路、98个reference、222条本地路线。抬升桥撤回、旋转方块与延迟伸桥已重建，一主路、两失败路线、三次R通过；继续第四关。动态精确1:1、真实总数、HUD和手机未核验。"
active = {"id": "2-4-4", "original_success_observed": False, "replica_rebuilt": False,
    "initial_spawn": [798, 150, 12, 30], "initial_door": [498, 360, 36, 36],
    "stable_image": stage["successor"],
    "latest_source": "poki-live/part-two-fourth-door-raw/poki4-stage4-observe.json",
    "remaining": "继续第四门第四、第五关及全部后续主线；之后补Balls首关、16-1连续来源、动态参数、地图脸/真实总数、HUD和手机。"}
catalog["meta"]["counts_by_status"] = status_counts
if current not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(current)
write(root / "only-one-door-reverse/outputs/levels.json", catalog)
checkpoint = read(research / "poki-part-two-fourth-door-checkpoint.json")
checkpoint["stages"] = [x for x in checkpoint["stages"] if x["id"] != stage["id"]] + [stage]
checkpoint.update(counts=counts, active_entry=active)
checkpoint["quality_square"] = {
    "first_round": "原作直走、过早离开、等待和小跳平衡对照；最终连续普通输入通关，并观察稳定第四关。",
    "comparison": "早期把桥撤走误判成继续旋转；对照多个PNG边线，确认桥保持约30度而水平撤回。原作右桥延迟缓慢伸至678，比较仅走动与连续小跳后选择小跳维持位置。",
    "second_round": "当前本地浏览器一主路won、两反例fall、三次R全恢复，222/222与共享回归通过；初态独立地形IoU=1.0。动态、HUD和手机未达到精确1:1。"}
write(research / "poki-part-two-fourth-door-checkpoint.json", checkpoint)
continuation = read(research / "poki-second-door-continuation-checkpoint.json")
continuation["completed_part_two_rotations"].update(ids=["2-4-1", "2-4-2", "2-4-3"], **counts)
continuation["next_source_entry"] = active
continuation["remaining"][0] = active["remaining"]
write(research / "poki-second-door-continuation-checkpoint.json", continuation)
audit = read(research / "poki-live-observations.json")
audit["levels"] = [x for x in audit["levels"] if x["id"] != stage["id"]] + [stage]
audit["active_audit"] = active
audit["replica_verification"].update(part_two_square_browser=stage["browser"],
    part_two_square_pixels=stage["pixels"],
    current_all_routes="../../only-one-door-replica/tests/poki-part-two-square-all-routes.log")
write(research / "poki-live-observations.json", audit)
artifact = read(research / "artifact-audit.json")
artifact.update(spec_status_counts=status_counts, live_wins_with_matching_build_and_screenshots=97)
write(research / "artifact-audit.json", artifact)
heading = "### 2026-11-25 · 旋转方块与延迟伸桥"
link = "[方块关来源与实玩证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-rotation-3-source.json)"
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
        "\n\n[方块关证据](../research/poki-part-two-rotation-3-source.json)\n")
links, broken = 0, []
for path in wiki.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" in url or url.startswith("#"):
            continue
        links += 1
        if not (path.parent / url.split("#")[0]).exists():
            broken.append((str(path), url))
assert not broken, broken
write(research / "poki-part-two-square-registration.json", {"counts": counts, "wiki_links": links,
    "broken_links": broken, "comparisons": comparisons, "next": active, "ready_for_1_to_1": False})
print(json.dumps({"counts": counts, "terrain_iou": [x["terrain_iou"] for x in comparisons],
                  "wiki_links": links, "next": active["id"]}, ensure_ascii=False))
