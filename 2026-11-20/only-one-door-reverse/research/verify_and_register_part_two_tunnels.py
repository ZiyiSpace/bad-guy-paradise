"""Freeze source and current-browser evidence for the first two tunnel rooms."""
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
raw.mkdir(exist_ok=True)


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


tags = [
    "poki4-tunnels-stage1-jump", "poki4-tunnels-stage1-door",
    "poki4-tunnels-stage2-entry", "poki4-tunnels-stage2-walk",
    "poki4-tunnels-stage2-contact-back", "poki4-tunnels-stage2-rising-third",
    "poki4-tunnels-stage2-fourth-land-jump", "poki4-tunnels-after-land-jump",
    "poki4-tunnels-stage3-walk",
]
files = []
for tag in tags:
    data = read(Path("/tmp/poki-part-two-third-raw") / (tag + ".json"))
    assert not data["actionError"]
    names = [tag + ".json", tag + "-action.js"] + [x["file"] for x in data["images"]]
    for name in names:
        shutil.copyfile(Path("/tmp/poki-part-two-third-raw") / name, raw / name)
        files.append("poki-live/part-two-tunnels-raw/" + name)
assert read(raw / "poki4-tunnels-stage2-entry.json")["records"][-1]["progress"] == [True, True, False, False, False]
assert read(raw / "poki4-tunnels-after-land-jump.json")["records"][-1]["progress"] == [True, True, True, False, False]
browser = read(replica / "tests/poki-part-two-tunnels-browser.json")
expected = [
    ("2-3-1", "main", "won", ""), ("2-3-1", "walk", "dead", "spike"),
    ("2-3-2", "main", "won", ""), ("2-3-2", "walk", "dead", "fall"),
    ("2-3-2", "no-final-jump", "dead", "fall"),
]
assert [(x["id"], x["mode"], x["end"], x["cause"]) for x in browser["results"]] == expected
retry = read(replica / "tests/poki-part-two-tunnels-retry.json")
assert len(retry) == 5 and all(x["time"] == 0 and not any(x["events"]) for x in retry)
for src, name in [
    ("/tmp/tunnels-browser.log", "poki-part-two-tunnels-browser.log"),
    ("/tmp/tunnels-all-routes.log", "poki-part-two-tunnels-all-routes.log"),
    ("/tmp/tunnels-shared-regression.log", "poki-part-two-tunnels-shared-regression.log"),
]:
    shutil.copyfile(src, replica / "tests" / name)
assert (replica / "tests/poki-part-two-tunnels-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")

pixels = []
for id, source_name in [
    ("2-3-1", "poki4-tunnels-stage1-jump-1-initial.png"),
    ("2-3-2", "poki4-tunnels-stage2-entry-6-stable-current-room.png"),
]:
    a = np.asarray(Image.open(raw / source_name).convert("RGB"))
    b = np.asarray(Image.open(replica / ("tests/" + id + "-browser-main-start.png")).convert("RGB"))
    assert a.shape == b.shape == (540, 960, 3)
    ma, mb = (np.all(x == [64, 138, 69], axis=2) for x in (a, b))
    roi = np.ones(ma.shape, dtype=bool)
    roi[:72] = False
    if id == "2-3-1":
        exclusions = [[744, 354, 792, 399], [420, 234, 540, 255], [600, 450, 720, 471]]
    else:
        exclusions = [[816, 318, 864, 363]]
    for x0, y0, x1, y1 in exclusions:
        roi[y0:y1, x0:x1] = False
    overlap, union = int(np.sum(ma & mb & roi)), int(np.sum((ma | mb) & roi))
    comparison = Image.new("RGB", (1920, 540))
    comparison.paste(Image.fromarray(a), (0, 0))
    comparison.paste(Image.fromarray(b), (960, 0))
    comparison_name = "poki-" + id + "-source-local.png"
    comparison.save(research / comparison_name)
    pixels.append({
        "id": id, "terrain_iou": overlap / union, "changed_pixels": int(np.sum((ma ^ mb) & roi)),
        "source": "poki-live/part-two-tunnels-raw/" + source_name,
        "local": "../../only-one-door-replica/tests/" + id + "-browser-main-start.png",
        "comparison": comparison_name, "hud_rows_excluded": 72, "exclusions": exclusions,
        "limit": "Initial terrain mask only; excludes HUD, door and spike tips. Does not verify dynamic motion or exact 1:1.",
        "ready_for_1_to_1": False,
    })
write(research / "poki-part-two-tunnels-pixels.json", pixels)

pending = (
    "布局和可通主路已核实，精确触发阈值、运动速度、跳跃/惯性、升台碰撞、动画和输入时窗仍为重建。"
    "升台经过空中角色时的穿透规则依据连续像素推断，未读取原作引擎；初态掩码不代表动态精确1:1或手机实测。"
)
stages = [
    {
        "id": "2-3-1", "name": "跳登升块后折返，顶棚下降填坑",
        "geometry": read(research / "poki-part-two-tunnels-entry-checkpoint.json")["geometry"],
        "original_success_recording_complete": False,
        "solution": "左跑到上坑附近，趁108宽方块升起时跳登并左穿。从138..210井下落，落到底层后向右折返。606..714上方顶棚下降填掉下坑后，直接右行进门；后继HUD两格已留证。主路由jump和door两段拼接，不冒充连续录像。",
        "mechanic": "上坑方块升到108高度后右移；盲走等待会落到留在原位的刺坑。折返下层时，108宽顶棚下降填坑，原通道上方随之空出。",
        "fail_conditions": ["上层不跳，等升块右移后继续左行会掉刺"],
    },
    {
        "id": "2-3-2", "name": "触发退开窄升台，宽台连跳脱身",
        "geometry": {
            "spawn": [114, 330, 12, 30], "door": [822, 324, 36, 36],
            "floor_top_bottom": [360, 504], "ceiling_bottom": 252,
            "lifts": [[210, 360, 36, 144], [318, 360, 72, 144],
                      [498, 360, 108, 144], [678, 360, 144, 144]],
            "ceiling_gaps": [[210, 36], [318, 72], [498, 108]],
            "hidden_ceiling_piece": [678, 0, 144, 252], "measurement_resolution": 3,
        },
        "original_success_recording_complete": True,
        "solution": "先穿36宽升台；踏到72宽台马上向左退开，等台升走后跳过缺口。108宽缺口不能照搬等升完再跳，需在台刚升起时从其顶面跳出。落稳到606..678后，门前先跳、落上隐藏144宽升台时再按跳；连续帧显示台从跳离角色下方穿过，角色下落穿入右门，随后第三关HUD三格确认。",
        "mechanic": "36/72/108/144四个升台逐步变宽，第四台及相应顶棚初态隐藏在整块地形中。窄台先触发退开，宽台借刚升起的顶面，末台接跳。盲跑会被抬到顶端，等第三台升完再跳108宽缺口会落空。",
        "fail_conditions": ["盲跑被升台托到画面顶部", "等108宽台升走后单跳缺口会掉落", "末台缺少接跳会被抬到顶部"],
    },
]
for stage in stages:
    stage.update(
        original_success_observed=True, replica_rebuilt=True, replica_browser_success=True,
        ready_for_1_to_1=False, pending=pending,
        evidence=[x for x in files if ("stage1-" if stage["id"] == "2-3-1" else "stage2-") in x],
        browser="../../only-one-door-replica/tests/poki-part-two-tunnels-browser.json",
        retry="../../only-one-door-replica/tests/poki-part-two-tunnels-retry.json",
        pixels="poki-part-two-tunnels-pixels.json",
    )
next_entry = {
    "id": "2-3-3", "original_success_observed": False, "replica_rebuilt": False,
    "geometry": {"spawn": [906, 258, 12, 30], "door": [30, 252, 36, 36],
                 "platforms": [[0, 288, 174, 72], [210, 288, 144, 72],
                               [390, 288, 144, 72], [570, 288, 144, 72],
                               [750, 288, 210, 72]], "measurement_resolution": 3},
    "observed_wrong_route": "盲左跨714..750首缺口时，678..714细柱从邻台升到约234；角色掉进缺口，未通过。",
    "latest_source": "poki4-tunnels-stage3-walk.json",
    "remaining": "先R，在首缺口前向左跳，确认细柱与后续四段台的重组；发现完整主路后再替换2-3-3，并继续全部后续主线。",
}
counts = {"canonical_source_and_local_routes": 91, "reference_implementations": 92,
          "actual_runtime_routes": 222, "additional_original_only_routes": 0}
quality = {
    "first_round": "正常原作输入确认前两关、后继HUD和失败机关；当前本地运行发现升台空中碰撞与门的落地限制不符并修订。",
    "comparison": "原作连续像素对照实心/单向升台和持跳反弹解释；第三宽台等待跳与借升台跳对照；初态独立PNG掩码核验。",
    "second_round": "当前浏览器2主路won、3错路死亡、5次R平台与事件复位，222/222路线和shared fidelity通过。",
    "remaining": pending + " 第一关仍是分段源录像；第三关及后续主线、Balls首关、16-1整段、地图脸/总数、手机待完成。",
}
checkpoint = {"date": "2026-11-25", "stages": stages, "counts": counts, "quality": quality,
              "next_source_entry": next_entry, "source_files": files,
              "source_label_correction": "多个动作脚本的arrival/next-room只是程序标签；升台抬出HUD可使player=null，不是成功。2-3-1以stage2-entry两格后继确认，2-3-2以after-land-jump第三房间三格确认。"}
write(research / "poki-part-two-tunnels-checkpoint.json", checkpoint)
entry_path = research / "poki-part-two-tunnels-entry-checkpoint.json"
entry = read(entry_path)
entry.update(original_success_observed=True, replica_rebuilt=True,
             superseded_by="poki-part-two-tunnels-checkpoint.json",
             next_probe=next_entry["remaining"])
write(entry_path, entry)
continuation_path = research / "poki-second-door-continuation-checkpoint.json"
continuation = read(continuation_path)
continuation["completed_part_two_tunnels"] = {"ids": ["2-3-1", "2-3-2"], "evidence": "poki-part-two-tunnels-checkpoint.json", **counts}
continuation["next_source_entry"] = next_entry
continuation["remaining"][0] = next_entry["remaining"]
write(continuation_path, continuation)

audit_path = research / "poki-live-observations.json"
audit = read(audit_path)
audit["levels"] = [x for x in audit["levels"] if x["id"] not in ["2-3-1", "2-3-2"]] + stages
audit["active_audit"] = next_entry
audit["replica_verification"].update(
    part_two_tunnels_browser=stages[0]["browser"], part_two_tunnels_pixels=stages[0]["pixels"],
    current_all_routes="../../only-one-door-replica/tests/poki-part-two-tunnels-all-routes.log")
write(audit_path, audit)
catalog_path = root / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
for stage in stages:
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
    target["evidence"] = [x for x in target["evidence"] if x.get("kind") != "source_tunnels_and_browser"]
    target["evidence"].append({"source_id": "POKI-LIVE", "url": "https://poki.com/zh/g/level-devil",
                              "build_id": "1cadebb3-d6cc-49ba-872b-a78291c7b895",
                              "kind": "source_tunnels_and_browser", "original_success_observed": True,
                              "files": ["research/poki-part-two-tunnels-checkpoint.json",
                                        "research/poki-part-two-tunnels-pixels.json",
                                        "../only-one-door-replica/tests/poki-part-two-tunnels-browser.json"]})
status_counts = dict(collections.Counter(x["spec_status"] for x in catalog["levels"]))
catalog["meta"]["counts_by_status"] = status_counts
note = "2026-11-25：真正Part II第三门前两关原作后继/当前浏览器主路确认；91条来源/本地主路、92个reference、222条本地运行路线。精确1:1与手机未核验。"
if note not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(note)
write(catalog_path, catalog)
artifact_path = research / "artifact-audit.json"
artifact = read(artifact_path)
artifact.update(spec_status_counts=status_counts, live_wins_with_matching_build_and_screenshots=91)
write(artifact_path, artifact)
current = "真正Part II第三门前两关已重建并通过当前浏览器主路、错路和R。累计91条来源/本地主路、92个reference实现、222条本地运行路线；第三关已进入，盲走错路已留证，继续全部后续主线。精确1:1、真实总数和手机仍未核验。"
heading = "### 2026-11-25 · 第三门升块通道前两关已实玩"
link = "[前两关来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-tunnels-checkpoint.json)"
for path in wiki.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n\n第一关升块登顶/顶棚填坑；第二关窄台触发退开、宽台借升/门前接跳。原作后继HUD确认；第一关源录像仍分段，精确动力学未核实。\n"
    path.write_text(text)
baseline_path = root / "only-one-door-reverse/outputs/poki-baseline.md"
text = baseline_path.read_text()
if heading not in text:
    baseline_path.write_text(text.rstrip() + "\n\n" + heading + "\n\n" + current +
                             "\n\n[前两关证据](../research/poki-part-two-tunnels-checkpoint.json)\n")
broken, links = [], 0
for path in wiki.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" in url or url.startswith("#"):
            continue
        links += 1
        if not (path.parent / url.split("#")[0]).exists():
            broken.append((str(path), url))
assert not broken, broken
write(research / "poki-part-two-tunnels-registration.json", {
    "counts": counts, "browser_main_wins": 2, "browser_wrong_route_deaths": 3,
    "browser_resets": 5, "wiki_local_links": links, "broken_links": broken,
    "terrain_ious": {x["id"]: x["terrain_iou"] for x in pixels},
    "ready_for_1_to_1": False, "next": next_entry,
})
print(json.dumps({"counts": counts, "wiki_links": links,
                  "terrain_ious": {x["id"]: x["terrain_iou"] for x in pixels},
                  "next": next_entry["id"]}, ensure_ascii=False))
