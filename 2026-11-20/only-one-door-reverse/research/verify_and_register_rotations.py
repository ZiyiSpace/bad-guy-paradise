"""Freeze visible source play, compare pixels, and register two rotating rooms."""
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
raw.mkdir(exist_ok=True)


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


browser = read(replica / "tests/poki-part-two-rotations-browser.json")
assert [(x["id"], x["mode"], x["end"], x["cause"]) for x in browser["results"]] == [
    ("2-4-1", "main", "won", ""), ("2-4-1", "straight", "dead", "rotor"),
    ("2-4-1", "late-fold", "dead", "rotor"), ("2-4-2", "main", "won", ""),
    ("2-4-2", "straight", "dead", "fall"), ("2-4-2", "no-third-hop", "dead", "fall"),
]
retry = read(replica / "tests/poki-part-two-rotations-retry.json")
assert len(retry) == 6 and all(x["time"] == 0 and not any(x["events"]) for x in retry)
for name in ["browser", "all-routes", "shared"]:
    shutil.copyfile(Path("/tmp") / ("rotations-" + name + ".log"),
                    replica / "tests" / ("poki-part-two-rotations-" + name + ".log"))
assert (replica / "tests/poki-part-two-rotations-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
assert "fidelity checks passed:" in (replica / "tests/poki-part-two-rotations-shared.log").read_text()
for path in Path("/tmp/poki-part-two-fourth-door-raw").glob("poki4-*.png"):
    shutil.copyfile(path, raw / path.name)
for path in Path("/tmp/poki-part-two-fourth-door-raw").glob("poki4-*.json"):
    shutil.copyfile(path, raw / path.name)
for path in Path("/tmp/poki-part-two-fourth-door-raw").glob("poki4-*-action.js"):
    shutil.copyfile(path, raw / path.name)

color = np.array([58, 105, 85])
comparisons = []
for level, source, local, dynamic in [
    ("2-4-1", "poki4-stage1-straight-0-initial.png", "2-4-1-rotations-browser-main-start.png", False),
    ("2-4-2", "poki4-stage2-straight-0-initial.png", "2-4-2-rotations-browser-main-start.png", False),
    ("2-4-1", "poki4-stage1-straight-6-frame-72.png", "2-4-1-rotations-browser-main-left-exit-exposed.png", True),
]:
    a = np.asarray(Image.open(raw / source).convert("RGB"))
    b = np.asarray(Image.open(replica / "tests" / local).convert("RGB"))
    assert a.shape == b.shape == (540, 960, 3)
    ma, mb = np.all(a == color, axis=2), np.all(b == color, axis=2)
    roi = np.ones(ma.shape, dtype=bool)
    roi[:72] = False
    for left, top, right, bottom in [(27, 321, 69, 363), (747, 321, 789, 363), (891, 321, 933, 363)]:
        roi[top:bottom, left:right] = False
    union = int(np.sum((ma | mb) & roi))
    result = {"id": level, "dynamic": dynamic, "terrain_iou": int(np.sum(ma & mb & roi)) / union,
              "changed_pixels": int(np.sum((ma ^ mb) & roi)), "source": "poki-live/part-two-fourth-door-raw/" + source,
              "local": "../../only-one-door-replica/tests/" + local, "hud_rows_excluded": 72,
              "doors_excluded": True, "ready_for_1_to_1": False}
    if not dynamic:
        assert result["terrain_iou"] == 1.0, result
    result["comparison"] = level + "-rotations-" + ("angle44" if dynamic else "initial") + "-source-local.png"
    side = Image.new("RGB", (1920, 540))
    side.paste(Image.fromarray(a), (0, 0)); side.paste(Image.fromarray(b), (960, 0))
    side.save(research / result["comparison"])
    comparisons.append(result)

# Independent least-squares fit of eight source edge lines, with no runtime geometry input.
design, intercepts, edge_fits = [], [], []
for index in range(3, 11):
    path = next(raw.glob("poki4-stage1-straight-" + str(index) + "-*.png"))
    m = np.all(np.asarray(Image.open(path).convert("RGB")) == color, axis=2)
    xs, ys = [], []
    for y in range(100, 320, 3):
        changes = np.flatnonzero(np.diff(m[y, :822].astype(int)) == -1)
        if len(changes) == 1:
            ys.append(y); xs.append(changes[0] + 1)
    slope, intercept = np.polyfit(ys, xs, 1)
    angle = np.arctan(-slope)
    c = intercept * np.cos(angle)
    design.append([np.cos(angle), np.sin(angle), 1]); intercepts.append(c)
    edge_fits.append({"file": path.name, "angle_degrees": float(np.degrees(angle)), "samples": len(xs)})
fit, residual, _, _ = np.linalg.lstsq(design, intercepts, rcond=None)
pixels = {"comparisons": comparisons, "wall_fit": {"center": fit[:2].tolist(), "half_width": float(fit[2]),
          "sum_squared_residual": float(residual[0]), "edge_fits": edge_fits},
          "limit": "Initial terrain only matches exactly. One wall angle is compared independently; it does not establish angular timing, collision, complete outline, door/HUD or phone fidelity.",
          "ready_for_1_to_1": False}
write(research / "poki-part-two-rotations-pixels.json", pixels)

pending = "原作通过与稳定后继已记录；本地两条主路、四条失败路线、六次R及222路线通过。初态地形匹配，角速度/触发点/斜面承载/挤压与门、HUD、手机仍未精确核验。"


def evidence(tags):
    return ["poki-live/part-two-fourth-door-raw/" + p.name for p in sorted(raw.iterdir())
            if any(p.name.startswith(tag) for tag in tags)]


stages = [
    {"id": "2-4-1", "name": "左墙旋转扫房，及早折返进左门",
     "geometry": {"spawn": [186, 330, 12, 30], "door": [750, 324, 36, 36],
                  "real_door": [30, 324, 36, 36], "right_wall": [822, 0, 138, 540],
                  "visible_initial_floor": [138, 360, 684, 72],
                  "initial_left_wall_edge_x": 138, "rotating_wall_fit": pixels["wall_fit"],
                  "offscreen_wall_height_unmeasured": True, "measurement_resolution": 3},
     "mechanic": "左墙围绕可见拟合点(12,198)顺时针旋转，露出左门；右侧原门仍可见。转过水平后长墙扫过角色所在的空间。",
     "solution": "向右到可见x360附近立即折返；左墙逐渐退开，继续靠左进入30..66的新门。后继整条薄地板及右门布局确认通过。",
     "fail_conditions": ["持续向右或走到x576后才折返，扫墙覆盖角色并使其消失；本轮未记录原作死亡提示。"],
     "successor": "poki-live/part-two-fourth-door-raw/poki4-stage1-early-fold-18-final.png",
     "evidence": evidence(["poki4-stage1-"])},
    {"id": "2-4-2", "name": "三板相向旋转，末板反转前跳上门台",
     "geometry": {"spawn": [42, 330, 12, 30], "door": [894, 324, 36, 36],
                  "initial_floor": [0, 360, 960, 36], "board_centers": [[228, 378], [480, 378], [732, 378]],
                  "board_size": [252, 36], "fixed_floor": [[0, 360, 102, 36], [858, 360, 102, 36]],
                  "measurement_resolution": 3},
     "mechanic": "薄地板拆成三块绕中点转动的长板；第一块逆时针、第二块顺时针，第三块先轻微逆时针，玩家过中部后快速反向。",
     "solution": "从x90附近跳上第一块板，第二块右端x555附近再跳；第三块x804附近跳到858..960门台并走进门。第三关大方块稳定初态确认通过。",
     "fail_conditions": ["一路直走从第二块板右端跌落。", "过了第二块后不补第三块右端的一跳，落到固定门台下方并跌出房间。"],
     "successor": "poki-live/part-two-fourth-door-raw/poki4-stage3-reset-1-stable-initial.png",
     "evidence": evidence(["poki4-stage2-", "poki4-stage3-reset"])},
]
for stage in stages:
    stage.update(original_success_observed=True, original_success_recording_complete=True,
                 replica_rebuilt=True, replica_browser_success=True, ready_for_1_to_1=False, pending=pending,
                 browser="../../only-one-door-replica/tests/poki-part-two-rotations-browser.json",
                 retry="../../only-one-door-replica/tests/poki-part-two-rotations-retry.json",
                 pixels="poki-part-two-rotations-pixels.json",
                 successor_confirmation="Visually inspected a stable different layout after the visible input route.")
    write(research / ("poki-part-two-rotation-" + stage["id"].split("-")[-1] + "-source.json"), stage)
refs = int(subprocess.check_output(["node", "-e",
    "console.log(require('./outputs/js/levels').filter(l=>l.reference).length)"], cwd=replica))
counts = {"canonical_source_and_local_routes": 96, "reference_implementations": refs,
          "actual_runtime_routes": 222, "additional_original_only_routes": 0}
assert refs == 97
active = {"id": "2-4-3", "original_success_observed": False, "replica_rebuilt": False,
          "initial_spawn": [78, 258, 12, 30], "initial_door": [858, 252, 36, 36],
          "geometry": {"left_floor": [0, 288, 102, 252], "thin_bridge": [102, 288, 252, 18],
                       "square": [354, 180, 252, 252], "door_floor": [858, 288, 102, 252],
                       "measurement_resolution": 3},
          "colors": {"solid_rgb": [58, 105, 85], "background_rgb": [176, 214, 99]},
          "stable_image": "poki-live/part-two-fourth-door-raw/poki4-stage3-reset-1-stable-initial.png",
          "latest_source": "poki-live/part-two-fourth-door-raw/poki4-stage3-reset.json",
          "remaining": "继续实玩第四门第三至第五关及全部后续主线；之后补Balls首关、16-1连续来源、动态参数、地图脸/真实总数、HUD和手机。"}
quality = {"first_round": "原作普通输入核折返扫墙与三板通路，记录直走、晚折返、不补末跳的失败变化。",
           "comparison": "矩形近似不能表达旋转板；采用真实四顶点旋转体。独立PNG边线拟合得到墙心(12,197.25)、半宽125.98；初版墙接触把脚推入地板导致横向跳位，改成墙侧水平阻挡。",
           "second_round": "当前浏览器两主路won、四反例dead、六次R全恢复；222/222及共享回归通过。独立初态地形IoU=1.0；一幅旋转角截图不能证明完整动态1:1。",
           "remaining": pending}
write(research / "poki-part-two-fourth-door-checkpoint.json",
      {"counts": counts, "stages": stages, "active_entry": active, "quality": quality})
continuation = read(research / "poki-second-door-continuation-checkpoint.json")
continuation["completed_part_two_rotations"] = {"ids": ["2-4-1", "2-4-2"],
                                               "evidence": "poki-part-two-fourth-door-checkpoint.json", **counts}
continuation["next_source_entry"] = active
continuation["remaining"][0] = active["remaining"]
write(research / "poki-second-door-continuation-checkpoint.json", continuation)
audit = read(research / "poki-live-observations.json")
audit["levels"] = [x for x in audit["levels"] if x["id"] not in ["2-4-1", "2-4-2"]] + stages
audit["active_audit"] = active
audit["replica_verification"].update(
    part_two_rotations_browser=stages[0]["browser"], part_two_rotations_pixels=stages[0]["pixels"],
    current_all_routes="../../only-one-door-replica/tests/poki-part-two-rotations-all-routes.log")
write(research / "poki-live-observations.json", audit)
catalog = read(root / "only-one-door-reverse/outputs/levels.json")
for stage in stages:
    target = next(x for x in catalog["levels"] if x["id"] == stage["id"])
    target.update(numbering_status="part_two_fourth_door_confirmed", spec_status="poki_live_mechanic_and_solution",
                  door_theme=stage["name"], layout={"coordinate_system": "960x540 visible pixels; dynamics reconstructed",
                  "geometry": stage["geometry"], "relative_description": stage["name"]},
                  mechanics=[{"description": stage["mechanic"], "basis": "Normal input and visible source canvas"}],
                  solution_steps=[stage["solution"]], fail_conditions=stage["fail_conditions"],
                  win_condition="Stable successor layout and current local browser passage observed.",
                  unverified=[pending], ready_for_1_to_1=False)
    kind = "source_rotations_and_browser"
    target["evidence"] = [x for x in target["evidence"] if x.get("kind") != kind] + [{
        "kind": kind, "source_id": "POKI-LIVE", "url": "https://poki.com/zh/g/level-devil",
        "original_success_observed": True, "files": ["research/poki-part-two-fourth-door-checkpoint.json",
        "research/poki-part-two-rotations-pixels.json", "../only-one-door-replica/tests/poki-part-two-rotations-browser.json"]}]
status_counts = dict(collections.Counter(x["spec_status"] for x in catalog["levels"]))
assert status_counts["poki_live_mechanic_and_solution"] == 96
catalog["meta"]["counts_by_status"] = status_counts
current = "Part II第四门前两关原作通过并重建，累计96条来源/本地主路、97个reference、222条本地路线。旋转墙与三板主路、四反例、六次R通过；继续第三关大方块。动态精确1:1、真实总数、HUD和手机未核验。"
if current not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(current)
write(root / "only-one-door-reverse/outputs/levels.json", catalog)
artifact = read(research / "artifact-audit.json")
artifact.update(spec_status_counts=status_counts, live_wins_with_matching_build_and_screenshots=96)
write(research / "artifact-audit.json", artifact)
heading = "### 2026-11-25 · 第四门旋转墙与三块反转板"
link = "[旋转机关来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-fourth-door-checkpoint.json)"
for path in wiki.glob("*.md"):
    lines = path.read_text().splitlines(); lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n\n独立边线拟合测得旋转墙中心约(12,198)、宽252；本地使用四顶点旋转体与斜面承载。两个初态地形掩码匹配，单角度截图只核轮廓，不证明时序与接触一致。\n"
    path.write_text(text)
baseline = root / "only-one-door-reverse/outputs/poki-baseline.md"
text = baseline.read_text()
if heading not in text:
    baseline.write_text(text.rstrip() + "\n\n" + heading + "\n\n" + current +
                        "\n\n[旋转机关证据](../research/poki-part-two-fourth-door-checkpoint.json)\n")
links, broken = 0, []
for path in wiki.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" in url or url.startswith("#"):
            continue
        links += 1
        if not (path.parent / url.split("#")[0]).exists():
            broken.append((str(path), url))
assert not broken, broken
write(research / "poki-part-two-rotations-registration.json",
      {"counts": counts, "browser_main_wins": 2, "browser_wrong_route_deaths": 4, "browser_resets": 6,
       "wiki_local_links": links, "broken_links": broken, "pixels": pixels,
       "ready_for_1_to_1": False, "next": active})
print(json.dumps({"counts": counts, "wiki_links": links,
                  "initial_terrain_iou": [x["terrain_iou"] for x in comparisons if not x["dynamic"]],
                  "wall_angle44_iou": comparisons[2]["terrain_iou"], "next": active["id"]}, ensure_ascii=False))
