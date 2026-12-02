"""Persist door-three observations only after current replica verification passes."""
import json
import re
import shutil
from pathlib import Path

root = Path(__file__).resolve().parents[3]
reverse = root / "2026-11-20/only-one-door-reverse"
replica = root / "2026-11-20/only-one-door-replica"
browser = json.loads((replica / "tests/poki-pillars-browser.json").read_text())
assert all(r["ok"] for r in browser["results"]) and not browser["errors"]
route_lines = (replica / "tests/poki-pillars-routes.log").read_text().splitlines()
assert route_lines[-1] == "passed 222 / 222"
assert all(json.loads(line)["ok"] for line in route_lines if line.startswith("{"))
assert "fidelity checks passed" in (replica / "tests/poki-pillars-fidelity.log").read_text()
native = json.loads((replica / "tests/poki-pillars-live-browser.json").read_text())
assert native["nativeFinal"]["exit"] == {"status": "won", "id": "1-3-5", "completed": True}
assert native["spikePixels"]["peak"] != native["spikePixels"]["besidePeak"]

copies = {
    "1-3-1-initial.png": "poki3-door-stage1-initial.png",
    "1-3-1-column-emerged.png": "poki3-door1-reveal.png",
    "1-3-1-wait-failure.png": "poki3-door1-wait-outcome.png",
    "1-3-1-retreated.png": "poki3-door1-retreated.png",
    "1-3-1-column-down.png": "poki3-door1-pillar-settled.png",
    "1-3-1-exit.png": "poki3-door1-original-exit.png",
    "1-3-2-initial.png": "poki3-door2-initial.png",
    "1-3-2-column-and-pit.png": "poki3-door2-approach-6.png",
    "1-3-2-wait-failure.png": "poki3-door2-wait-result.png",
    "1-3-2-pit-crossed.png": "poki3-door2-original-exit.png",
    "1-3-2-exit-transition.png": "poki3-door2-exit-confirmed.png",
    "1-3-3-initial.png": "poki3-door3-spawn.png",
    "1-3-3-left-pit-failure.png": "poki3-door3-approach-2.png",
    "1-3-3-sweep-cleared.png": "poki3-door3-jumped-start-column.png",
    "1-3-3-standing-on-column.png": "poki3-door3-on-column.png",
    "1-3-3-exit.png": "poki3-door3-original-exit.png",
    "1-3-4-initial.png": "poki3-door4-spawn.png",
    "1-3-4-wait-failure.png": "poki3-door4-wait-result.png",
    "1-3-4-boarded.png": "poki3-door4-boarded.png",
    "1-3-4-riding.png": "poki3-door4-ride-0.png",
    "1-3-4-exit-approach.png": "poki3-door4-ride-1.png",
    "1-3-4-exit.png": "poki3-door4-original-exit.png",
    "1-3-5-initial.png": "poki3-door5-initial.png",
    "1-3-5-raised-column-and-fall.png": "poki3-door5-blind-run.png",
    "1-3-5-rear-wall-moving.png": "poki3-door5-moving-rear-wall.png",
    "1-3-5-refuge.png": "poki3-door5-blocking-column.png",
    "1-3-5-column-down.png": "poki3-door5-column-down.png",
    "1-3-5-final-pit-crossed.png": "poki3-door5-near-edge-jump.png",
    "1-3-5-exit.png": "poki3-door5-final-exit.png",
    "door3-complete-map.png": "poki3-door-complete-final-map.png",
    "replica-spikes-visible.png": "poki-replica-spikes-visible.png",
    "replica-1-3-5-native-refuge.png": "poki-replica-pillar5-native-refuge.png",
    "replica-1-3-5-native-exit.png": "poki-replica-pillar5-native-exit.png",
}
assert all((Path("/tmp") / path).is_file() for path in copies.values())
shots = reverse / "research/poki-live"
shots.mkdir(exist_ok=True)
for dest, source in copies.items():
    shutil.copyfile(Path("/tmp") / source, shots / dest)

first_door_shots = {
    "1-1-1": ["1-1-1-spawn.png", "1-1-1-fall.png", "1-1-2-second-pit.png"],
    "1-1-2": ["1-1-2-second-pit.png", "1-1-3-before.png", "1-1-3-after.png"],
    "1-1-3": ["1-1-3-before.png", "1-1-3-after.png", "1-1-4-small-pit.png"],
    "1-1-4": ["1-1-4-small-pit.png", "1-1-4-expanded.png", "1-1-4-success-next-stage.png"],
    "1-1-5": ["1-1-5-two-pits.png", "1-1-5-exit.png", "door1-complete-map.png"],
}
assert all((shots / name).is_file() for names in first_door_shots.values() for name in names)

records = [
    {
        "id": "1-3-1", "name": "退过窄坑让柱子过去",
        "room": {"left": 174, "right": 786, "ceiling": 180, "floor": 360},
        "spawn": {"x": 223, "y": 331}, "door": {"x": 714, "y": 324, "w": 36, "h": 36},
        "geometry": "开局仅有462..498的36宽窄坑。柱初始埋在570处，出现后顶面约288、宽36；右門714。",
        "mechanic": "越坑后走近右侧，柱子从地面出现，再往坑的方向移动并沉下。停在坑右边等待会被柱子赶回坑内。",
        "solution": ["从坑左侧跳到右侧，触发柱子。", "退回坑边并向左跳过坑，留在左侧等柱子沉下。", "再次向右跨坑，走进右门。"],
        "old_error": "旧稿初始就摆放致死柱，坑宽80、地面450，并用柱右移代替埋柱的出现、左扫和沉下。",
        "evidence": ["1-3-1-initial.png", "1-3-1-column-emerged.png", "1-3-1-wait-failure.png", "1-3-1-retreated.png", "1-3-1-column-down.png", "1-3-1-exit.png", "1-3-2-initial.png"],
    },
    {
        "id": "1-3-2", "name": "跑赢后柱跨过新坑",
        "room": {"left": 174, "right": 786, "ceiling": 180, "floor": 360},
        "spawn": {"x": 223, "y": 331}, "door": {"x": 714, "y": 324, "w": 36, "h": 36},
        "geometry": "开局平地，后来门前570..642开72宽坑；462附近出现36宽、约36高的柱。",
        "mechanic": "靠近后柱从身后升起并向右追来，门前另开坑。停在坑前会被追柱赶入坑；正确方向是持续向右。",
        "solution": ["持续向右前进，越过追柱最初的位置。", "赶在柱子到达前从新坑左沿起跳。", "落到坑右侧，再走进右门。"],
        "old_error": "旧稿只有一段塌落地板，没有从身后出现并前进的柱，也没有原作72宽坑。",
        "evidence": ["1-3-2-initial.png", "1-3-2-column-and-pit.png", "1-3-2-wait-failure.png", "1-3-2-pit-crossed.png", "1-3-2-exit-transition.png", "1-3-3-initial.png"],
    },
    {
        "id": "1-3-3", "name": "越过扫柱再借柱跨坑",
        "room": {"left": 174, "right": 786, "ceiling": 180, "floor": 360},
        "spawn": {"x": 223, "y": 331}, "door": {"x": 714, "y": 324, "w": 36, "h": 36},
        "geometry": "左沿174..210为窄坑，门前642..714为72宽坑。一根36宽柱从210出发，停在606处，柱顶324。",
        "mechanic": "出生附近的柱突然升起并横扫到右坑边；原地走会被赶回左坑。柱子停下后可站立，作为跨过末坑的起跳台。",
        "solution": ["从出生点立刻向右跳，让扫柱从下方经过。", "跟进到末坑前，跳上已停止的柱。", "再从柱顶向右跳过72宽坑，落地进门。"],
        "old_error": "旧稿把单根横扫柱拆成多个升降平台和一个门前塌落地板，缺少左侧坠落陷阱与借柱二次起跳。",
        "evidence": ["1-3-3-initial.png", "1-3-3-left-pit-failure.png", "1-3-3-sweep-cleared.png", "1-3-3-standing-on-column.png", "1-3-3-exit.png", "1-3-4-initial.png"],
    },
    {
        "id": "1-3-4", "name": "跳回移动柱上再换乘门台",
        "room": {"left": 174, "right": 822, "ceiling": 180, "start_floor": 432, "exit_floor": 360},
        "spawn": {"x": 223, "y": 403}, "door": {"x": 750, "y": 324, "w": 36, "h": 36},
        "geometry": "出生地174..354、顶面432；埋柱210处，露出后宽72、顶面396。右门台起初714处，之后伸到642，顶面360。",
        "mechanic": "靠近坑边后，身后短柱升起并向右移动，起点地板消失。向左跳回柱顶，柱会携带玩家渡过大坑；快到右台时必须跳离柱子。",
        "solution": ["走到起点平台右边，触发身后短柱。", "短向左跳回柱上，停止方向输入并随柱向右移动。", "在柱进入门台下方之前向右跳，落在门台后进门。"],
        "old_error": "旧稿用独立升降柱和接板连续三跳，缺少跳回身后载人柱、起点消失和右台左伸。",
        "evidence": ["1-3-4-initial.png", "1-3-4-wait-failure.png", "1-3-4-boarded.png", "1-3-4-riding.png", "1-3-4-exit-approach.png", "1-3-4-exit.png", "1-3-5-initial.png"],
    },
    {
        "id": "1-3-5", "name": "停在窄地等挡柱沉下",
        "room": {"left": 30, "right_initial": 894, "right_final": 318, "ceiling": 180, "floor": 360},
        "spawn": {"x": 834, "y": 331}, "door": {"x": 66, "y": 324, "w": 36, "h": 36},
        "geometry": "从右侧834起跑，左门66；210..282是72宽坑。左坑沿174..210的柱升到288，右墙最后停在318，留下282..318的36宽落脚地。",
        "mechanic": "向左推进时身后整面墙向左压缩房间，坑左柱同时升起挡路。先在坑右窄地停住，待柱沉下后再靠近坑沿向左跳。",
        "solution": ["快速向左到坑右侧的窄地，避免直接走进坑。", "停止移动，等挡柱沉下；墙会停在身后并留下落脚地。", "靠近坑沿向左跳，落到左平台后进门，完成整道门。"],
        "old_error": "旧稿为六段塌落地面和一个100宽坑，缺少升沉挡柱、压来的右墙与窄地等待。",
        "evidence": ["1-3-5-initial.png", "1-3-5-raised-column-and-fall.png", "1-3-5-rear-wall-moving.png", "1-3-5-refuge.png", "1-3-5-column-down.png", "1-3-5-final-pit-crossed.png", "1-3-5-exit.png", "door3-complete-map.png"],
    },
]

obs_path = reverse / "research/poki-live-observations.json"
obs = json.loads(obs_path.read_text())
obs["levels"] = [r for r in obs["levels"] if not r["id"].startswith("1-3-")]
for observation in obs["levels"]:
    if observation["id"] in first_door_shots:
        observation["evidence"] = ["poki-live/" + name for name in first_door_shots[observation["id"]]]
for r in records:
    obs["levels"].append({
        "id": r["id"], "original_success_observed": True, "original_failure_observed": True,
        "room": r["room"], "spawn": r["spawn"], "door": r["door"],
        "geometry_observation": r["geometry"], "mechanic": r["mechanic"],
        "solution_observation": r["solution"], "old_replica_error": r["old_error"],
        "replica_browser_success": True,
        "evidence": ["poki-live/" + name for name in r["evidence"]],
        "independent_comparison": "连续录像约94–143秒；S16第三大关原文字和第一小关GIF。第5关网页观察到整面墙推进，未用攻略的“钉子”称谓补画未见地刺。",
        "conformity_status": "可见机关及原作路线已核对；速度、触发区域、精确轨迹和物理仍为重建值，未作1:1完成判定。",
    })
obs["remaining_work"][0] = "Continue with original door four and individually reconstruct every circle/collection trap."
obs["measurement"]["palette"] = {
    "method": "Display P3 screenshot converted with embedded ICC profile to sRGB",
    "wall": "#cc8405", "background": "#f7c64f", "player": "#000000", "door": "#c8c8c8",
    "limit": "dominant screenshot colors; not original asset or shader extraction",
}
obs["replica_verification"].update({
    "routes": "../../only-one-door-replica/tests/poki-pillars-routes.log",
    "fidelity": "../../only-one-door-replica/tests/poki-pillars-fidelity.log",
    "browser": "../../only-one-door-replica/tests/poki-pillars-browser.json",
    "live_browser": "../../only-one-door-replica/tests/poki-pillars-live-browser.json",
    "native_pillar_fifth": {
        "refuge": "playing; x306 y331; wall318; column360",
        "exit": "won; completed[1-3-5] = true",
        "screenshots": ["poki-live/replica-1-3-5-native-refuge.png", "poki-live/replica-1-3-5-native-exit.png"],
    },
})
obs_path.write_text(json.dumps(obs, ensure_ascii=False, indent=2) + "\n")

raw_path = reverse / "outputs/levels.json"
raw = json.loads(raw_path.read_text())
observations = {r["id"]: r for r in obs["levels"]}
for level in raw["levels"]:
    if level["id"] not in first_door_shots:
        continue
    observation = observations[level["id"]]
    assert observation["original_success_observed"]
    level["source_version"] = "首门既有Poki实玩截图补入统一清单；构建1cadebb3-d6cc-49ba-872b-a78291c7b895。"
    level["layout"]["geometry"] = observation["room"]
    level["layout"]["coordinate_system"] = "960x540截图归一化取整；不是原作碰撞数据。"
    level["mechanics"] = [{"description": observation["mechanic"], "basis": "既有Poki正常按键实玩和截图；S16及录像作辅助", "trigger": None, "timing": None}]
    level["win_condition"] = "原作过门及后继关已观察；首门末关返回主线地图。"
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
    level["evidence"].append({
        "source_id": "POKI-LIVE", "url": obs["target_url"], "kind": "native_keyboard_play_and_screenshots",
        "retrieved_at": "2026-11-24", "build_id": obs["build_id"],
        "screenshots": ["research/poki-live/" + name for name in first_door_shots[level["id"]]],
        "original_success_observed": True, "original_failure_observed": observation["original_failure_observed"],
    })
    level["unverified"] = [
        "原作精确碰撞、触发窗口、运动速度与物理未标定",
        "重开时序、按键容错、音效、广告和跳过流程未逐关精确还原",
        "首门既有实玩过门不证明辅助录像或整个工作索引与本Poki构建一致",
    ]
    level["ready_for_1_to_1"] = False
by_id = {r["id"]: r for r in records}
for level in raw["levels"]:
    if level["id"] not in by_id:
        continue
    r = by_id[level["id"]]
    level["source_version"] = "指定Poki构建1cadebb3-d6cc-49ba-872b-a78291c7b895实玩；录像及文字攻略仅作逐关辅助。"
    level["layout"].update({
        "coordinate_system": "960x540截图归一化取整；不是原作碰撞数据。",
        "spawn": r["spawn"], "door": r["door"], "geometry": r["room"], "relative_description": r["geometry"],
    })
    level["mechanics"] = [{"description": r["mechanic"], "basis": "Poki正常按键实玩、连续录像及S16攻略逐关对照", "trigger": None, "timing": None}]
    level["solution_steps"] = r["solution"]
    level["win_condition"] = "原作进门转场和后继关已观察；第三道门末关返回主线地图。"
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
    level["evidence"].append({
        "source_id": "POKI-LIVE", "url": obs["target_url"], "kind": "native_keyboard_play_and_screenshots",
        "retrieved_at": "2026-11-24", "build_id": obs["build_id"],
        "screenshots": ["research/poki-live/" + name for name in r["evidence"]],
        "original_success_observed": True, "original_failure_observed": True,
    })
    level["unverified"] = [
        "原作精确碰撞、触发区域、运动速度、加速和完整轨迹未标定；画面坐标仅为测量取整",
        "重开时序、按键容错、音效、广告和跳过流程未逐关精确还原",
        "逐关相似不能证明辅助录像、移动端攻略与本Poki构建全包一致",
    ]
    level["ready_for_1_to_1"] = False
note = "2026-11-24：第三道门五关按指定Poki实玩重建埋柱、横扫、借柱起跳、移动柱载人及压墙等待；修复参考绘制分支漏画地刺，物理与时序仍未标定。"
if note not in raw["meta"]["revision_notes"]:
    raw["meta"]["revision_notes"].append(note)
first_note = "2026-11-24：补入首门既有Poki过门/后继关截图到统一证据清单，不以新增声明代替原有实玩。"
if first_note not in raw["meta"]["revision_notes"]:
    raw["meta"]["revision_notes"].append(first_note)
raw_path.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n")

spec_path = reverse / "outputs/level-spec.md"
spec = spec_path.read_text()
for r in records:
    raw_level = next(l for l in raw["levels"] if l["id"] == r["id"])
    text = f"#### {r['id']}：{r['name']}\n\n"
    text += f"指定基准：[Poki Level Devil]({obs['target_url']})，2026-11-24构建`{obs['build_id']}`。辅助录像与攻略仅作逐关对照。\n\n"
    text += f"**可见布局**：{r['geometry']} 坐标按960×540截图取整，非碰撞数据。\n\n"
    text += f"**原作机关**：{r['mechanic']}\n\n**实玩路线**：\n"
    text += "\n".join(f"{i + 1}. {step}" for i, step in enumerate(r["solution"])) + "\n\n"
    text += f"**文字攻略对照（S16原文）**：{raw_level['source_solution_quote']}\n\n"
    if r["id"] == "1-3-5":
        text += "网页本轮可见推进物是整面墙；没有依据攻略文字的“钉子”另加未观察到的刺波。\n\n"
    text += "**过门及失败证据**：原作以方向键与W正常操作，错误路线、过门和后继关/地图均已观察。"
    text += "、".join(f"[{name}](../research/poki-live/{name})" for name in r["evidence"]) + "。\n\n"
    text += f"**复刻修正**：{r['old_error']} 当前按上述机关和路线重建。\n\n"
    text += "**核验边界**：复刻错误路线、正确路线、载人、等待和重开已检查；原作精确物理、轨迹及触发窗口未标定，`ready_for_1_to_1=false`。\n\n"
    pattern = r"(?ms)^#### " + re.escape(r["id"]) + r"：.*?(?=^#{1,4} |\Z)"
    spec, count = re.subn(pattern, lambda _: text, spec, count=1)
    assert count == 1, r["id"]
spec_path.write_text(spec)
print(f"Persisted {len(copies)} screenshots and five measured source/spec records; exact fidelity remains unverified.")
