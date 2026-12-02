"""Register fourth tunnel from frozen source and current browser evidence."""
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
wiki = root.parent / "code-wiki"


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


stage = read(research / "poki-part-two-fourth-tunnel-source.json")
assert stage["original_success_observed"] and stage["original_success_recording_complete"]
raw = research / "poki-live/part-two-tunnels-raw"
successor = read(raw / "poki4-tunnels-stage5-entry.json")["records"][-1]
assert successor["progress"] == [True] * 5 and successor["player"]["x"] == 114
browser = read(replica / "tests/poki-part-two-fourth-tunnel-browser.json")
assert [(x["mode"], x["end"], x["cause"]) for x in browser["results"]] == [
    ("main", "won", ""), ("well-walk", "dead", "spike"),
    ("shaft-walk", "dead", "spike"), ("late-release", "playing", ""),
]
assert browser["results"][0]["completed"]
assert browser["results"][3]["frames"][-1]["player"]["groundId"] == "shaft-right-wall"
retry = read(replica / "tests/poki-part-two-fourth-tunnel-retry.json")
assert len(retry) == 4 and all(x["time"] == 0 and x["player"] == [78, 114] for x in retry)
for src, name in [
    ("fourth-tunnel-browser", "poki-part-two-fourth-tunnel-browser"),
    ("fourth-tunnel-all-routes", "poki-part-two-fourth-tunnel-all-routes"),
    ("fourth-tunnel-shared", "poki-part-two-fourth-tunnel-shared-regression"),
]:
    shutil.copyfile(Path("/tmp") / (src + ".log"), replica / "tests" / (name + ".log"))
assert (replica / "tests/poki-part-two-fourth-tunnel-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
source_name = "poki4-tunnels-stage4-center-jump-1-initial.png"
a = np.asarray(Image.open(raw / source_name).convert("RGB"))
b = np.asarray(Image.open(replica / "tests/2-3-4-browser-main-start.png").convert("RGB"))
assert a.shape == b.shape == (540, 960, 3)
ma, mb = (np.all(x == [64, 138, 69], axis=2) for x in (a, b))
roi = np.ones(ma.shape, dtype=bool)
roi[:72] = False
roi[285:327, 855:897] = False
pixels = {
    "id": "2-3-4",
    "terrain_iou": int(np.sum(ma & mb & roi)) / int(np.sum((ma | mb) & roi)),
    "changed_pixels": int(np.sum((ma ^ mb) & roi)),
    "source": "poki-live/part-two-tunnels-raw/" + source_name,
    "local": "../../only-one-door-replica/tests/2-3-4-browser-main-start.png",
    "comparison": "poki-2-3-4-source-local.png",
    "hud_rows_excluded": 72, "exclusions": [[855, 285, 897, 327]],
    "limit": "Initial terrain and spike silhouette only. Door/HUD excluded; source contact boundaries, physics and phone play unverified.",
    "ready_for_1_to_1": False,
}
comparison = Image.new("RGB", (1920, 540))
comparison.paste(Image.fromarray(a), (0, 0))
comparison.paste(Image.fromarray(b), (960, 0))
comparison.save(research / pixels["comparison"])
write(research / "poki-part-two-fourth-tunnel-pixels.json", pixels)
pending = "原作主路与直接走入门槽死亡已记录；当前本地浏览器主路、井底/槽口死亡、晚松键停右壁与R复位通过。初态地形和刺形像素一致；物理、惯性、刺碰撞仍为重建，未确认动态精确1:1或手机实测。"
stage.update(
    name="五井连跳，提前松键落入窄刺门槽",
    replica_rebuilt=True, replica_browser_success=True, pending=pending,
    browser="../../only-one-door-replica/tests/poki-part-two-fourth-tunnel-browser.json",
    retry="../../only-one-door-replica/tests/poki-part-two-fourth-tunnel-retry.json",
    pixels="poki-part-two-fourth-tunnel-pixels.json",
    fail_conditions=["直接走进井底碰刺", "直接走到门槽，惯性将角色带到右侧刺"],
    local_only_counterexample="本地较晚松键的跳跃停在右壁顶上，尚无同输入的原作验证，不计原作死亡。",
)
stage["geometry"]["well_spike_pixels"] = {
    "top": 420, "bands_relative": [[9, 0, 18, 9], [6, 9, 24, 3]],
    "basis": "3px sampled source PNG, not engine geometry",
}
write(research / "poki-part-two-fourth-tunnel-source.json", stage)
counts = {"canonical_source_and_local_routes": 93, "reference_implementations": 94,
          "actual_runtime_routes": 222, "additional_original_only_routes": 0}
next_entry = {
    "id": "2-3-5", "original_success_observed": False, "replica_rebuilt": False,
    "initial_spawn": [114, 402, 12, 30], "initial_door": [858, 396, 36, 36],
    "initial_description": "左右下廊连着竖井，中央高墙；正在实玩升台与顶廊重组。",
    "latest_source": "poki4-tunnels-stage5-entry.json",
    "remaining": "实玩第五关完整主路和错路，替换旧模板；继续全部后续主线，再补未决原作片段、动态参数、总数和手机。",
}
checkpoint_path = research / "poki-part-two-tunnels-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint["stages"] = [x for x in checkpoint["stages"] if x["id"] != stage["id"]] + [stage]
checkpoint.update(counts=counts, next_source_entry=next_entry)
checkpoint.pop("pending_source_room", None)
checkpoint["quality_fourth_room"] = {
    "first_round": "对照冻结原作成功输入与直接走槽死亡；重建五井、窄刺门槽和释放方向后的滑行。",
    "comparison": "实际浏览器主路对照直接走槽；较晚松键实际停右壁，修正未经来源支持的必死假设。另以源/本地PNG独立计算地形及刺形掩码。",
    "second_round": "当前浏览器1主路won、2错路spike、1晚松键停右壁、4次R；222/222路线与shared通过。",
    "remaining": pending,
}
write(checkpoint_path, checkpoint)
continuation_path = research / "poki-second-door-continuation-checkpoint.json"
continuation = read(continuation_path)
continuation["completed_part_two_tunnels"] = {
    "ids": ["2-3-1", "2-3-2", "2-3-3", "2-3-4"],
    "evidence": "poki-part-two-tunnels-checkpoint.json", **counts,
}
continuation["next_source_entry"] = next_entry
continuation["remaining"][0] = next_entry["remaining"]
write(continuation_path, continuation)
audit_path = research / "poki-live-observations.json"
audit = read(audit_path)
audit["levels"] = [x for x in audit["levels"] if x["id"] != stage["id"]] + [stage]
audit["active_audit"] = next_entry
audit["replica_verification"].update(
    part_two_fourth_tunnel_browser=stage["browser"], part_two_fourth_tunnel_pixels=stage["pixels"],
    current_all_routes="../../only-one-door-replica/tests/poki-part-two-fourth-tunnel-all-routes.log")
write(audit_path, audit)
catalog_path = root / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
target = next(x for x in catalog["levels"] if x["id"] == stage["id"])
target.update(
    numbering_status="purple_part_two_third_door_confirmed",
    spec_status="poki_live_mechanic_and_solution", door_theme=stage["name"],
    layout={"coordinate_system": "960x540 visible pixels; physics reconstructed",
            "geometry": stage["geometry"], "spawn": stage["geometry"]["spawn"],
            "door": stage["geometry"]["door"], "relative_description": stage["name"]},
    mechanics=[{"description": "五口深井的底刺；门槽两側凸刺，仅余窄缝，跳后提前松方向让角色垂直落门。",
                "basis": "Normal input and visible source canvas"}],
    solution_steps=[stage["solution"]], fail_conditions=stage["fail_conditions"],
    win_condition="Original fifth-room successor and current local browser passage observed.",
    unverified=[pending], ready_for_1_to_1=False)
kind = "source_fourth_tunnel_and_browser"
target["evidence"] = [x for x in target["evidence"] if x.get("kind") != kind] + [{
    "source_id": "POKI-LIVE", "url": "https://poki.com/zh/g/level-devil",
    "build_id": "1cadebb3-d6cc-49ba-872b-a78291c7b895", "kind": kind,
    "original_success_observed": True,
    "files": ["research/poki-part-two-fourth-tunnel-source.json",
              "research/poki-part-two-fourth-tunnel-pixels.json",
              "../only-one-door-replica/tests/poki-part-two-fourth-tunnel-browser.json"],
}]
status_counts = dict(collections.Counter(x["spec_status"] for x in catalog["levels"]))
catalog["meta"]["counts_by_status"] = status_counts
note = "2026-11-25：Part II第三门第四关五井和窄刺门槽原作及浏览器通过；93条来源/本地主路、94个reference、222条本地路线；动态1:1和手机仍待核。"
if note not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(note)
write(catalog_path, catalog)
artifact_path = research / "artifact-audit.json"
artifact = read(artifact_path)
artifact.update(spec_status_counts=status_counts, live_wins_with_matching_build_and_screenshots=93)
write(artifact_path, artifact)
current = "Part II第三门前四关已原作通过并重建，累计93条来源/本地主路、94个reference、222条本地路线。第四关五井与窄刺门槽主路、错路和R已跑；第五关实玩中。动态精确1:1、真实总数和手机未核验。"
heading = "### 2026-11-25 · 第三门五井与窄刺门槽已实玩"
link = "[前四关来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-tunnels-checkpoint.json)"
for path in wiki.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n\n第四关以第五房间稳定五格HUD确认。本地1主路、2刺死亡、1晚松键停壁和4次R通过；初态地形与刺形掩码IoU为1.0，不能代替物理和手机验收。\n"
    path.write_text(text)
baseline_path = root / "only-one-door-reverse/outputs/poki-baseline.md"
text = baseline_path.read_text()
if heading not in text:
    baseline_path.write_text(text.rstrip() + "\n\n" + heading + "\n\n" + current +
                             "\n\n[前四关证据](../research/poki-part-two-tunnels-checkpoint.json)\n")
broken, links = [], 0
for path in wiki.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" in url or url.startswith("#"):
            continue
        links += 1
        if not (path.parent / url.split("#")[0]).exists():
            broken.append((str(path), url))
assert not broken, broken
write(research / "poki-part-two-fourth-tunnel-registration.json", {
    "counts": counts, "browser_main_wins": 1, "browser_wrong_route_deaths": 2,
    "local_only_missed_door": 1, "browser_resets": 4, "wiki_local_links": links,
    "broken_links": broken, "terrain_iou": pixels["terrain_iou"],
    "ready_for_1_to_1": False, "next": next_entry,
})
print(json.dumps({"counts": counts, "wiki_links": links,
                  "terrain_iou": pixels["terrain_iou"], "next": next_entry["id"]}, ensure_ascii=False))
