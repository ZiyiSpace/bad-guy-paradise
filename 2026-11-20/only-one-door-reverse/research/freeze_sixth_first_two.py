"""Freeze visible source passages without claiming a rebuilt or exact replica."""
import hashlib
import json
import shutil
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent
TEMP = Path("/tmp/poki-part-two-sixth-door-raw")
RAW = BASE / "poki-live/part-two-sixth-door-raw"
RAW.mkdir(parents=True, exist_ok=True)
PREFIX = "poki-live/part-two-sixth-door-raw/"
TAGS = [
    "poki2-sixth1-left-refuge",
    "poki2-sixth1-platform-idle",
    "poki2-sixth1-platform-oscillate",
    "poki2-sixth2-jump-keys",
    "poki2-sixth2-edge-pot-route",
    "poki2-sixth2-last-refuge-route",
    "poki2-sixth2-successor-watch",
]
runs = {}
files = {}


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def image(tag, state):
    matching = [i for i in runs[tag]["images"] if i["state"] == state]
    assert len(matching) == 1, (tag, state)
    return PREFIX + matching[0]["file"]


def record(tag, state):
    frame = next(i["frame"] for i in runs[tag]["images"] if i["state"] == state)
    return next(r for r in runs[tag]["records"] if r["frame"] == frame)


for tag in TAGS:
    run = json.loads((TEMP / (tag + ".json")).read_text())
    assert not run["actionError"] and run["records"], tag
    runs[tag] = run
    for name in [tag + ".json", tag + "-action.js"] + [q["file"] for q in run["images"]]:
        data = (TEMP / name).read_bytes()
        if (RAW / name).exists():
            assert (RAW / name).read_bytes() == data, name
        else:
            shutil.copyfile(TEMP / name, RAW / name)
        files[name] = hashlib.sha256(data).hexdigest()

one_tag = "poki2-sixth1-left-refuge"
two_tag = "poki2-sixth2-last-refuge-route"
successor_tag = "poki2-sixth2-successor-watch"
one_run, two_run, successor = [runs[q] for q in [one_tag, two_tag, successor_tag]]
assert one_run["state"] == "passed"
assert one_run["records"][-1]["progress"] == [True, True, False, False, False]
assert record(one_tag, "initial")["player"] == {"x": 78, "y": 330, "w": 12, "h": 30}
assert successor["state"] == "confirmed"
assert successor["records"][-1]["progress"] == [True, True, True, False, False]
assert successor["records"][-1]["player"] == {"x": 42, "y": 294, "w": 12, "h": 30}
assert two_run["records"][-1]["door"] is None
assert record(two_tag, "door-stair")["player"]["y"] == 114
assert all("retry" not in r.get("input", [])
           for r in two_run["records"] if r["frame"] > 8)
for tag in ["poki2-sixth1-platform-idle", "poki2-sixth1-platform-oscillate"]:
    assert not any(q["w"] == 72 and q["h"] == 18
                   for r in runs[tag]["records"] for q in r.get("coloredObjects", []))
    assert runs[tag]["records"][-1]["player"]["y"] == 330

common = {
    "source_url": "https://poki.com/zh/g/level-devil",
    "observed_at": "2026-11-25",
    "method": "Ordinary keyboard events and visible canvas pixels; no engine or storage inspection.",
    "original_success_observed": True,
    "original_success_recording_complete": True,
    "single_route_capture": True,
    "replica_rebuilt": False,
    "replica_browser_success": False,
    "ready_for_1_to_1": False,
    "reference_colors": {"background": "#c6bd79", "solid": "#24717e"},
    "timing": "Capture cadence is not native game timing. Trigger thresholds and motion rates require reconstruction and later calibration.",
}
one = {
    **common, "id": "2-6-1", "name": "触发成排落物，退到左边等碎裂后过门",
    "initial_spawn": [78, 330, 12, 30], "initial_door": [858, 324, 36, 36],
    "initial_floor": [0, 360, 960, 180],
    "initial_image": image(one_tag, "initial"),
    "source_run": PREFIX + one_tag + ".json",
    "success_image": image(one_tag, "second-stage"),
    "original_solution": [
        "R重置后向右走到画面中部约408，触发升台及成排下落物。",
        "立即折返最左侧约30，等待下落物碎裂与碎片消失。",
        "再向右走到右门；原作自动进入第二关，第二进度格填实。",
    ],
    "observations": [
        "本次首关初态只有360高地面、左出生点与右门。",
        "在约408触发时228处72宽小台已从地面冒出，最终停在261，厚18。",
        "11只罐/袋形物在约108,180,252,324,396,468,540,612,684,756,828列下降，后碎裂消失。",
        "直跑、门前起跳与返回升台柱的尝试均失败，失败探索仍留/tmp。",
        "在276..291停留5800ms，以及在264..276来回持续输入都没有触发升台；不能按首次输入后定时触发替代位置条件。",
        "成功路线在最左侧等候；升台仍留在228,261，未观察到第二个悬空平台。",
        "公开移动版录像中两个悬空平台属于版本差异证据，不能覆盖当前Poki单平台初态/终态。",
    ],
    "evidence": [PREFIX + one_tag + ".json", image(one_tag, "initial"),
                 image(one_tag, "rain-trigger"), image(one_tag, "rain-cleared"),
                 image(one_tag, "second-stage"),
                 PREFIX + "poki2-sixth1-platform-idle.json",
                 PREFIX + "poki2-sixth1-platform-oscillate.json"],
}
two = {
    **common, "id": "2-6-2", "name": "借落物登阶梯和跨刺坑，末级先躲碎裂再登台",
    "initial_visible_spawn": record(two_tag, "initial")["player"],
    "spawn_note": "Standing silhouette shifts with facing; physical body origin is not established.",
    "initial_door": [30, 108, 36, 36],
    "floor_tops": [[0, 174, 144], [174, 318, 216], [318, 498, 288],
                   [498, 606, 360], [606, 750, 288], [750, 894, 360],
                   [894, 960, 288]],
    "spiked_pit": [498, 348, 108, 12],
    "initial_image": image(two_tag, "initial"),
    "source_run": PREFIX + two_tag + ".json",
    "successor_run": PREFIX + successor_tag + ".json",
    "success_image": image(successor_tag, "third-stage-stable"),
    "transition_image": image(two_tag, "final"),
    "postcondition": "Route contains complete stairs/pit/final retreat/door approach and purple eyes. A separate no-input watch confirms the third stage; no R or movement occurs between these two captures.",
    "original_solution": [
        "从右低坑向左触发两只落物，等756处落物落下，跳上留下的罐形支点。",
        "站稳后再次向左跳，登上606..750的288高台。",
        "走到刺坑右唇约600，等540处落物下降到约204，向左跳上它；过早会撞侧面，过晚会撞横移落物。",
        "站稳在540处支点后再次左跳，跨到318..498的台面。",
        "在324处借留下的落物两段起跳，升到174..318的216高台。",
        "触发180处连续落物后退到约294，等第一只碎裂、后续落物留下可踩支点。",
        "再靠近180处支点，两段左跳上144高台，左行进门；后继第三关稳定确认。",
    ],
    "observations": [
        "W与ArrowUp在安全出生区的两条可见跳弧都只升约42..48像素，不能直接跨72高阶。",
        "756与864处首先下落；756处留下支点，864处碎裂。",
        "第二组在540与720附近出现，其中720一只向左移到约612；轨迹可见，不能仅按旧状态名homing断言追踪角色。",
        "540处支点让角色避开348高刺，留在其上可站稳。",
        "324与468处再下落，324附近留下可踩支点。",
        "最后180处先后至少两只下落；第一只触地碎裂，直接跳它失败；退开等候后180,180处留下支点。",
        "最后稳定支点顶部画面约为756处327、540处330、324处261、180处180，轮廓受碎裂/碰撞影响，不能统一用36方块外观。",
        "在早期坑路线中角色落上运动支点也可以再次跳出；该路线有成功局部证据，整关选用站稳后起跳方案。",
        "原作进门后的紫眼过渡没有黑角色/门/进度格，不能据此标死亡；后继确认是42,294出生、右门与三格进度。",
    ],
    "evidence": [PREFIX + two_tag + ".json", PREFIX + successor_tag + ".json",
                 image(two_tag, "initial"), image(two_tag, "first-pot-standing"),
                 image(two_tag, "pit-crossed"), image(two_tag, "upper-stair"),
                 image(two_tag, "last-pots-cleared"), image(two_tag, "last-pot-standing"),
                 image(two_tag, "door-stair"), image(two_tag, "final"),
                 image(successor_tag, "third-stage-stable"),
                 PREFIX + "poki2-sixth2-jump-keys.json",
                 PREFIX + "poki2-sixth2-edge-pot-route.json"],
}
for stage, source in [(1, one), (2, two)]:
    write(BASE / f"poki-part-two-sixth-{stage}-source.json", source)


def rectangles(relative_file, bounds):
    """Source-colored row runs; excludes the ordinary floor beneath a foothold."""
    pixels = Image.open(BASE / relative_file).convert("RGB")
    x, y, w, h = bounds
    rows = []
    for yy in range(y, y + h):
        xx = x
        while xx < x + w:
            if pixels.getpixel((xx, yy)) != (36, 113, 126):
                xx += 1
                continue
            start = xx
            while xx < x + w and pixels.getpixel((xx, yy)) == (36, 113, 126):
                xx += 1
            rows.append([start - x, yy - y, xx - start, 1])
    merged = []
    for row in rows:
        prior = next((q for q in reversed(merged) if q[0] == row[0] and q[2] == row[2]
                      and q[1] + q[3] == row[1]), None)
        if prior:
            prior[3] += 1
        else:
            merged.append(row)
    return merged


initial_file = image(two_tag, "initial")
settled_file = image(two_tag, "last-pots-cleared")
geometry = {
    "coordinate_system": "960x540 visible, pixels nearest-neighbor expanded from320x180",
    "solid_rgb": [36, 113, 126],
    "initial_two": two["floor_tops"],
    "spike_source": initial_file,
    "spike_bounds": two["spiked_pit"],
    "spike_pixels": rectangles(initial_file, two["spiked_pit"]),
    "foothold_source": settled_file,
    "footholds": [{"bounds": q, "pixels": rectangles(settled_file, q)}
                  for q in [[750, 318, 36, 42], [534, 318, 36, 30],
                            [318, 252, 36, 36], [174, 174, 36, 42]]],
}
write(BASE / "poki-part-two-sixth-geometry.json", geometry)
manifest = {
    "method": common["method"], "runs": TAGS, "files": files,
    "source_passed": ["2-6-1", "2-6-2"], "active": "2-6-3",
    "replica_rebuilt_ids": [], "ready_for_1_to_1": False,
}
write(BASE / "poki-part-two-sixth-source-manifest.json", manifest)
checkpoint = {
    "active": "2-6-3",
    "source_passed": ["2-6-1", "2-6-2"],
    "replica_pending": ["2-6-1", "2-6-2"],
    "phase": "source-first-two-frozen-build-current-source-then-continue",
    "counts": {"matched_source_build": 104, "reference_build": 105, "local_routes": 222},
    "ready_for_1_to_1": False,
    "current_original": {"task_space": 4, "page": "p1", "id": "2-6-3",
                         "visible_spawn": [42, 294, 12, 30],
                         "visible_door_grey": [897, 294, 27, 30]},
    "current_local": {"task_space": 4, "page": "p4", "url": "http://127.0.0.1:8775/"},
    "quality": {
        "first_round": "Direct run and jump attempts exposed falling object impacts and the insufficient 42..48px jump for72px steps.",
        "comparison": "Stationary and sustained oscillation reject an input timer in stage1. Public mobile screenshots suggest retained footholds and final two-drop sequence; Poki source was checked directly.",
        "revision": "Use leftmost refuge in1; use retained footholds, pit lip position and final retreat in2. Stop treating the purple-eye transition as death.",
        "second_round": "Uninterrupted source routes and independent visible successor states confirm2-6-2 and2-6-3. Frozen hashes and PNG row runs verify evidence and geometry, not a replica.",
    },
    "remaining": "Rebuild2-6-1/2 from the frozen source; browser main/counterexample/R/continuous and source pixel/motion comparison, then incremental six-Wiki registration. Continue2-6-3 onward and all remaining mainline. Fifth single capture, Balls1,16-1 continuous source, exact dynamics/HUD/map counts/phone remain pending.",
}
write(BASE / "poki-part-two-sixth-checkpoint.json", checkpoint)
for filename, expected in files.items():
    assert hashlib.sha256((RAW / filename).read_bytes()).hexdigest() == expected
print(json.dumps({"source_passed": manifest["source_passed"], "active": "2-6-3",
                  "frozen_files": len(files), "replica_rebuilt": False,
                  "geometry_foothold_rectangles": [len(q["pixels"]) for q in geometry["footholds"]]}))
