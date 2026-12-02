"""Register fifth tunnel from frozen source and current browser evidence."""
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


stage = read(research / "poki-part-two-fifth-tunnel-source.json")
assert stage["original_success_observed"] and stage["original_success_recording_complete"]
stage["successor_confirmation"] = "Visually inspected stable Part II map with three preceding green doors and the next door highlighted."
browser = read(replica / "tests/poki-part-two-fifth-tunnel-browser.json")
assert [(x["mode"], x["end"], x["cause"]) for x in browser["results"]] == [
    ("main", "won", ""), ("early-center", "dead", "fall"),
    ("wall-ride", "dead", "spike"), ("no-refuge-jump", "dead", "saw"),
]
assert browser["results"][0]["completed"]
retry = read(replica / "tests/poki-part-two-fifth-tunnel-retry.json")
assert len(retry) == 4 and all(x["time"] == 0 and x["player"] == [114, 402] and
                             x["gap"] == [318, 318, 0, False] and not any(x["events"]) for x in retry)
for src, name in [
    ("fifth-tunnel-browser", "poki-part-two-fifth-tunnel-browser"),
    ("fifth-tunnel-browser-first", "poki-part-two-fifth-tunnel-browser-first"),
    ("fifth-tunnel-all-routes", "poki-part-two-fifth-tunnel-all-routes"),
    ("fifth-tunnel-shared", "poki-part-two-fifth-tunnel-shared-regression"),
]:
    shutil.copyfile(Path("/tmp") / (src + ".log"), replica / "tests" / (name + ".log"))
assert (replica / "tests/poki-part-two-fifth-tunnel-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
source_name = "poki4-tunnels-stage5-recess-jump-0-initial.png"
a = np.asarray(Image.open(research / "poki-live/part-two-tunnels-raw" / source_name).convert("RGB"))
b = np.asarray(Image.open(replica / "tests/2-3-5-browser-main-start.png").convert("RGB"))
assert a.shape == b.shape == (540, 960, 3)
ma, mb = (np.all(x == [64, 138, 69], axis=2) for x in (a, b))
roi = np.ones(ma.shape, dtype=bool)
roi[:72] = False
roi[393:435, 855:897] = False
pixels = {
    "id": "2-3-5",
    "terrain_iou": int(np.sum(ma & mb & roi)) / int(np.sum((ma | mb) & roi)),
    "changed_pixels": int(np.sum((ma ^ mb) & roi)),
    "source": "poki-live/part-two-tunnels-raw/" + source_name,
    "local": "../../only-one-door-replica/tests/2-3-5-browser-main-start.png",
    "comparison": "poki-2-3-5-source-local.png",
    "hud_rows_excluded": 72, "exclusions": [[855, 393, 897, 435]],
    "limit": "Initial terrain only. Door/HUD excluded; moving gaps, side spikes, refuge timing, ball pixels, physics and phone play unverified.",
    "ready_for_1_to_1": False,
}
comparison = Image.new("RGB", (1920, 540))
comparison.paste(Image.fromarray(a), (0, 0))
comparison.paste(Image.fromarray(b), (960, 0))
comparison.save(research / pixels["comparison"])
write(research / "poki-part-two-fifth-tunnel-pixels.json", pixels)
pending = "原作完整路线及稳定完成地图已记录；本地1主路、3错路、4次R与222路线通过。初态地形匹配；中洞过渡、侧刺、升降、凹室、球像素与碰撞/惯性仍为重建，动态精确1:1和手机未核验。"
stage.update(
    replica_rebuilt=True, replica_browser_success=True, pending=pending,
    browser="../../only-one-door-replica/tests/poki-part-two-fifth-tunnel-browser.json",
    retry="../../only-one-door-replica/tests/poki-part-two-fifth-tunnel-retry.json",
    pixels="poki-part-two-fifth-tunnel-pixels.json",
    mechanic="升台中间开洞后闭合，再出现两侧刺；右下降台附近右墙打开凹室，大球沿竖井向上穿过。必须在球出来前跳进凹室，球通过后落回下降台。下降台会继续落出房间，需要及时进入右下廊。",
)
write(research / "poki-part-two-fifth-tunnel-source.json", stage)
counts = {"canonical_source_and_local_routes": 94, "reference_implementations": 95,
          "actual_runtime_routes": 222, "additional_original_only_routes": 0}
next_entry = {
    "id": "2-4-1", "original_success_observed": False, "replica_rebuilt": False,
    "initial_description": "第三门完成后稳定Part II地图，下一门高亮；待进入读取可见布局。",
    "remaining": "继续实玩Part II第四门及全部后续主线，替换对应旧模板；之后补Balls首关、16-1完整片段、动态参数、地图脸/真实总数和手机。",
}
checkpoint_path = research / "poki-part-two-tunnels-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint["stages"] = [x for x in checkpoint["stages"] if x["id"] != stage["id"]] + [stage]
checkpoint.update(counts=counts, next_source_entry=next_entry)
checkpoint.pop("pending_source_room", None)
checkpoint["quality_fifth_room"] = {
    "first_round": "原作对照过早居中落洞、贴墙撞刺、下降台居中/不跳避球与跳入凹室；完整成功输入以稳定地图确认。",
    "comparison": "收缩/横移实体与切开平台缺口：前者可能载人横移，采用共享pit切口。反例松键后滑到洞边，修正为与原作一样保持中间。另用独立PNG掩码核地形。",
    "second_round": "当前浏览器主路won，早居中fall、贴壁spike、不跳凹室saw，4次R恢复全部事件/地形/洞/刺/球；222/222与shared通过。",
    "remaining": pending,
}
write(checkpoint_path, checkpoint)
continuation_path = research / "poki-second-door-continuation-checkpoint.json"
continuation = read(continuation_path)
continuation["completed_part_two_tunnels"] = {
    "ids": ["2-3-1", "2-3-2", "2-3-3", "2-3-4", "2-3-5"],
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
    part_two_fifth_tunnel_browser=stage["browser"], part_two_fifth_tunnel_pixels=stage["pixels"],
    current_all_routes="../../only-one-door-replica/tests/poki-part-two-fifth-tunnel-all-routes.log")
write(audit_path, audit)
catalog_path = root / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
target = next(x for x in catalog["levels"] if x["id"] == stage["id"])
target.update(
    numbering_status="purple_part_two_third_door_confirmed",
    spec_status="poki_live_mechanic_and_solution", door_theme=stage["name"],
    layout={"coordinate_system": "960x540 visible pixels; dynamics reconstructed",
            "geometry": stage["geometry"], "spawn": stage["geometry"]["spawn"],
            "door": stage["geometry"]["door"], "relative_description": stage["name"]},
    mechanics=[{"description": stage["mechanic"], "basis": "Normal input and visible source canvas"}],
    solution_steps=[stage["solution"]], fail_conditions=stage["fail_conditions"],
    win_condition="Original stable completion map and current local browser passage observed.",
    unverified=[pending], ready_for_1_to_1=False)
kind = "source_fifth_tunnel_and_browser"
target["evidence"] = [x for x in target["evidence"] if x.get("kind") != kind] + [{
    "source_id": "POKI-LIVE", "url": "https://poki.com/zh/g/level-devil",
    "build_id": "1cadebb3-d6cc-49ba-872b-a78291c7b895", "kind": kind,
    "original_success_observed": True,
    "files": ["research/poki-part-two-fifth-tunnel-source.json",
              "research/poki-part-two-fifth-tunnel-pixels.json",
              "../only-one-door-replica/tests/poki-part-two-fifth-tunnel-browser.json"],
}]
status_counts = dict(collections.Counter(x["spec_status"] for x in catalog["levels"]))
catalog["meta"]["counts_by_status"] = status_counts
note = "2026-11-25：Part II第三门五关原作通过及本地重建；94条来源/本地主路、95个reference、222条本地路线，动态1:1和手机仍待核。"
if note not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(note)
write(catalog_path, catalog)
artifact_path = research / "artifact-audit.json"
artifact = read(artifact_path)
artifact.update(spec_status_counts=status_counts, live_wins_with_matching_build_and_screenshots=94)
write(artifact_path, artifact)
current = "Part II第三门五关已原作通过并重建，累计94条来源/本地主路、95个reference、222条本地路线。第五关中洞、侧刺、凹室升球主路/错路/R已跑；继续第四门。动态精确1:1、真实总数和手机未核验。"
heading = "### 2026-11-25 · 第三门五关实玩与凹室升球已重建"
link = "[五关来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-tunnels-checkpoint.json)"
for path in wiki.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n\n第五关原作过门后稳定完成地图确认。本地1主路、3死亡反例、4次R通过；中洞采用pit切口避免把角色横向带出。初态地形掩码只核几何，不证明动态或手机一致。\n"
    path.write_text(text)
baseline_path = root / "only-one-door-reverse/outputs/poki-baseline.md"
text = baseline_path.read_text()
if heading not in text:
    baseline_path.write_text(text.rstrip() + "\n\n" + heading + "\n\n" + current +
                             "\n\n[五关证据](../research/poki-part-two-tunnels-checkpoint.json)\n")
broken, links = [], 0
for path in wiki.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" in url or url.startswith("#"):
            continue
        links += 1
        if not (path.parent / url.split("#")[0]).exists():
            broken.append((str(path), url))
assert not broken, broken
write(research / "poki-part-two-fifth-tunnel-registration.json", {
    "counts": counts, "browser_main_wins": 1, "browser_wrong_route_deaths": 3,
    "browser_resets": 4, "wiki_local_links": links, "broken_links": broken,
    "terrain_iou": pixels["terrain_iou"], "ready_for_1_to_1": False, "next": next_entry,
})
print(json.dumps({"counts": counts, "wiki_links": links,
                  "terrain_iou": pixels["terrain_iou"], "next": next_entry["id"]}, ensure_ascii=False))
