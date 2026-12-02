"""Freeze third tunnel source play, browser counterexamples and successor."""
import collections
import json
import re
import shutil
from pathlib import Path

import numpy as np
from PIL import Image

root = Path(__file__).resolve().parents[2]
research = root / "only-one-door-reverse/research"
replica = root / "only-one-door-replica"
raw = research / "poki-live/part-two-tunnels-raw"
wiki = root.parent / "code-wiki"


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


tags = [
    "poki4-tunnels-stage3-jump", "poki4-tunnels-stage3-close-jump",
    "poki4-tunnels-stage3-bait", "poki4-tunnels-stage3-route",
    "poki4-tunnels-stage3-return-pixels", "poki4-tunnels-stage3-wide-final",
    "poki4-tunnels-stage4-entry",
]
files = []
for tag in tags:
    data = read(Path("/tmp/poki-part-two-third-raw") / (tag + ".json"))
    assert not data["actionError"]
    for name in [tag + ".json", tag + "-action.js"] + [x["file"] for x in data["images"]]:
        shutil.copyfile(Path("/tmp/poki-part-two-third-raw") / name, raw / name)
        files.append("poki-live/part-two-tunnels-raw/" + name)
successor = read(raw / "poki4-tunnels-stage4-entry.json")["records"][-1]
assert successor["progress"] == [True, True, True, True, False]
assert successor["player"]["x"] == 78 and successor["door"]["x"] == 861
browser = read(replica / "tests/poki-part-two-third-tunnel-browser.json")
assert [(x["mode"], x["end"], x["cause"]) for x in browser["results"]] == [
    ("main", "won", ""), ("walk", "dead", "fall"), ("early-jump", "dead", "fall"),
    ("long-wait", "dead", "fall"), ("old-final-edge", "dead", "fall"),
]
assert browser["results"][0]["completed"]
retry = read(replica / "tests/poki-part-two-third-tunnel-retry.json")
assert len(retry) == 5 and all(x["time"] == 0 and not any(x["events"]) for x in retry)
for src, name in [
    ("/tmp/third-tunnel-browser.log", "poki-part-two-third-tunnel-browser.log"),
    ("/tmp/third-tunnel-all-routes.log", "poki-part-two-third-tunnel-all-routes.log"),
    ("/tmp/third-tunnel-shared.log", "poki-part-two-third-tunnel-shared-regression.log"),
]:
    shutil.copyfile(src, replica / "tests" / name)
assert (replica / "tests/poki-part-two-third-tunnel-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")

source_name = "poki4-tunnels-stage3-wide-final-0-initial.png"
a = np.asarray(Image.open(raw / source_name).convert("RGB"))
b = np.asarray(Image.open(replica / "tests/2-3-3-browser-main-start.png").convert("RGB"))
assert a.shape == b.shape == (540, 960, 3)
ma, mb = (np.all(x == [64, 138, 69], axis=2) for x in (a, b))
roi = np.ones(ma.shape, dtype=bool)
roi[:72] = False
roi[246:291, 24:72] = False
overlap, union = int(np.sum(ma & mb & roi)), int(np.sum((ma | mb) & roi))
comparison = Image.new("RGB", (1920, 540))
comparison.paste(Image.fromarray(a), (0, 0))
comparison.paste(Image.fromarray(b), (960, 0))
comparison.save(research / "poki-2-3-3-source-local.png")
pixels = {
    "id": "2-3-3", "terrain_iou": overlap / union,
    "changed_pixels": int(np.sum((ma ^ mb) & roi)),
    "source": "poki-live/part-two-tunnels-raw/" + source_name,
    "local": "../../only-one-door-replica/tests/2-3-3-browser-main-start.png",
    "comparison": "poki-2-3-3-source-local.png",
    "hud_rows_excluded": 72, "exclusions": [[24, 246, 72, 291]],
    "limit": "Initial terrain mask only, excluding HUD and door. Motion, collision timing and phone play remain unverified.",
    "ready_for_1_to_1": False,
}
write(research / "poki-part-two-third-tunnel-pixels.json", pixels)
pending = "初态地形与机关主路已核实；触发阈值、升降/横移速度、跳跃和惯性、输入窗口与动画仍为重建。未确认动态精确1:1或手机实测。"
stage = {
    "id": "2-3-3", "name": "诱发升柱快跳，避背推与末段扩坑",
    "geometry": {
        "spawn": [906, 258, 12, 30], "door": [30, 252, 36, 36],
        "platforms": [[0, 288, 174, 72], [210, 288, 144, 72],
                      [390, 288, 144, 72], [570, 288, 144, 72], [750, 288, 210, 72]],
        "front_columns": [[678, 288, 36, 72], [498, 288, 36, 72], [318, 288, 36, 72]],
        "front_column_peak_y": 216,
        "rear_column": {"initial": [462, 288, 36, 72], "peak_y": 216, "left_destination_x": 390},
        "final_edge": {"initial_x": 210, "destination_x": 246, "initial_gap": [174, 36], "final_gap": [174, 72]},
        "measurement_resolution": 3,
    },
    "solution": "前三缺口先在右侧起跳触发前柱，马上退右落稳，等前柱回平再左跳。第三处不能长等：后柱升起后向左推人。最后一处前沿向右移36，坑扩成72；退回后从约252处左跳，进入左门。后继第四房间稳定HUD四格确认。",
    "mechanic": "前三处36宽前柱突然升高72后缩回。第三处还会从462升起背后柱并移到390，将等候角色推入坑。末处210..246地块右移至246，缺口由36加宽到72。",
    "fail_conditions": [
        "盲左或首次直接跳，撞前柱后掉坑",
        "第三处前柱回平后等太久，被后柱推落",
        "末坑加宽后仍从原210附近起跳，已离开支撑而落坑",
    ],
    "original_success_observed": True, "original_success_recording_complete": True,
    "replica_rebuilt": True, "replica_browser_success": True,
    "ready_for_1_to_1": False, "pending": pending, "evidence": files,
    "browser": "../../only-one-door-replica/tests/poki-part-two-third-tunnel-browser.json",
    "retry": "../../only-one-door-replica/tests/poki-part-two-third-tunnel-retry.json",
    "pixels": "poki-part-two-third-tunnel-pixels.json",
}
next_entry = {
    "id": "2-3-4", "original_success_observed": False, "replica_rebuilt": False,
    "initial_spawn": [78, 114, 12, 30], "initial_door": [858, 288, 36, 36],
    "initial_description": "顶廊底144，五个36宽深井在174/318/462/606/750处，下方井底刺；右端门在竖槽下部。",
    "latest_source": "poki4-tunnels-stage4-entry.json",
    "remaining": "实玩第四关完整主路、错路与门槽机关，再替换旧模板；继续第五关和全部后续主线。",
}
counts = {"canonical_source_and_local_routes": 92, "reference_implementations": 93,
          "actual_runtime_routes": 222, "additional_original_only_routes": 0}
checkpoint_path = research / "poki-part-two-tunnels-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint["stages"] = [x for x in checkpoint["stages"] if x["id"] != stage["id"]] + [stage]
checkpoint.update(counts=counts, next_source_entry=next_entry)
checkpoint["source_files"] = list(dict.fromkeys(checkpoint["source_files"] + files))
checkpoint["quality_third_room"] = {
    "first_round": "原作比较直接跳、诱发退回、长等与回平即跳；发现背推和末坑加宽。本地先核主路。",
    "comparison": "固定长等与读取前柱回平；原起跳边缘与扩坑后边缘；原作PNG与本地PNG地形掩码独立计算。",
    "second_round": "当前浏览器1主路won、4错路fall、5次R完整复位；222/222路线和shared fidelity通过。",
    "remaining": pending,
}
checkpoint["source_label_correction"] += " 第三关wide-final脚本的failed标签是过门动画误判；第四关entry稳定四格HUD和新布局确认通过。return-pixels的arrival标签实为末坑死亡，未计通过。"
write(checkpoint_path, checkpoint)
continuation_path = research / "poki-second-door-continuation-checkpoint.json"
continuation = read(continuation_path)
continuation["completed_part_two_tunnels"] = {
    "ids": ["2-3-1", "2-3-2", "2-3-3"], "evidence": "poki-part-two-tunnels-checkpoint.json", **counts,
}
continuation["next_source_entry"] = next_entry
continuation["remaining"][0] = next_entry["remaining"]
write(continuation_path, continuation)
audit_path = research / "poki-live-observations.json"
audit = read(audit_path)
audit["levels"] = [x for x in audit["levels"] if x["id"] != stage["id"]] + [stage]
audit["active_audit"] = next_entry
audit["replica_verification"].update(
    part_two_third_tunnel_browser=stage["browser"], part_two_third_tunnel_pixels=stage["pixels"],
    current_all_routes="../../only-one-door-replica/tests/poki-part-two-third-tunnel-all-routes.log")
write(audit_path, audit)
catalog_path = root / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
target = next(x for x in catalog["levels"] if x["id"] == stage["id"])
target.update(numbering_status="purple_part_two_third_door_confirmed",
              spec_status="poki_live_mechanic_and_solution", door_theme=stage["name"],
              layout={"coordinate_system": "960x540 visible pixels; motion reconstructed",
                      "geometry": stage["geometry"], "spawn": stage["geometry"]["spawn"],
                      "door": stage["geometry"]["door"], "relative_description": stage["name"]},
              mechanics=[{"description": stage["mechanic"], "basis": "Normal input and visible source canvas"}],
              solution_steps=[stage["solution"]], fail_conditions=stage["fail_conditions"],
              win_condition="Original successor and current local browser passage observed.",
              unverified=[pending], ready_for_1_to_1=False)
target["evidence"] = [x for x in target["evidence"] if x.get("kind") != "source_third_tunnel_and_browser"]
target["evidence"].append({
    "source_id": "POKI-LIVE", "url": "https://poki.com/zh/g/level-devil",
    "build_id": "1cadebb3-d6cc-49ba-872b-a78291c7b895", "kind": "source_third_tunnel_and_browser",
    "original_success_observed": True,
    "files": ["research/poki-part-two-tunnels-checkpoint.json",
              "research/poki-part-two-third-tunnel-pixels.json",
              "../only-one-door-replica/tests/poki-part-two-third-tunnel-browser.json"],
})
status_counts = dict(collections.Counter(x["spec_status"] for x in catalog["levels"]))
catalog["meta"]["counts_by_status"] = status_counts
note = "2026-11-25：Part II第三门第三关升柱/背推/扩坑原作通过及浏览器核验；92条来源/本地主路、93个reference、222条本地路线，精确1:1和手机待核。"
if note not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(note)
write(catalog_path, catalog)
artifact_path = research / "artifact-audit.json"
artifact = read(artifact_path)
artifact.update(spec_status_counts=status_counts, live_wins_with_matching_build_and_screenshots=92)
write(artifact_path, artifact)
current = "Part II第三门前三关已原作通过并重建，当前浏览器主路、错路与R核验；累计92条来源/本地主路、93个reference、222条本地路线。第三关新增背推和末坑加宽，第四关已进入。动态精确1:1、真实总数和手机未核验。"
heading = "### 2026-11-25 · 第三门升柱背推与扩坑已实玩"
link = "[前三关来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-tunnels-checkpoint.json)"
for path in wiki.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n\n第三关以第四关稳定四格HUD确认，1主路/4错路/5次R和222路线已通过。初态地形掩码单独计算，不能代替动态与手机验收。\n"
    path.write_text(text)
baseline_path = root / "only-one-door-reverse/outputs/poki-baseline.md"
text = baseline_path.read_text()
if heading not in text:
    baseline_path.write_text(text.rstrip() + "\n\n" + heading + "\n\n" + current +
                             "\n\n[前三关证据](../research/poki-part-two-tunnels-checkpoint.json)\n")
broken, links = [], 0
for path in wiki.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" in url or url.startswith("#"):
            continue
        links += 1
        if not (path.parent / url.split("#")[0]).exists():
            broken.append((str(path), url))
assert not broken, broken
write(research / "poki-part-two-third-tunnel-registration.json", {
    "counts": counts, "browser_main_wins": 1, "browser_wrong_route_deaths": 4,
    "browser_resets": 5, "wiki_local_links": links, "broken_links": broken,
    "terrain_iou": pixels["terrain_iou"], "ready_for_1_to_1": False, "next": next_entry,
})
print(json.dumps({"counts": counts, "wiki_links": links,
                  "terrain_iou": pixels["terrain_iou"], "next": next_entry["id"]}, ensure_ascii=False))
