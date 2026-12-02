"""Persist observed Poki door-two evidence; never mark reconstructed timing as exact."""
import json
import re
import shutil
from pathlib import Path

root = Path(__file__).resolve().parents[3]
reverse = root / "2026-11-20/only-one-door-reverse"
replica = root / "2026-11-20/only-one-door-replica"
shots = reverse / "research/poki-live"
shots.mkdir(exist_ok=True)

copies = {
    "1-2-1-first-spike-failure.png": "poki2-cross-first-result.png",
    "1-2-1-second-spike-moved.png": "poki2-second-trigger.png",
    "1-2-1-exit.png": "poki2-stage1-success.png",
    "1-2-2-initial.png": "poki2-stage2-initial.png",
    "1-2-2-retreat.png": "poki2-stage2-retreat-observed.png",
    "1-2-2-last-spike-moved.png": "poki2-stage2-last-trigger.png",
    "1-2-2-exit.png": "poki2-stage2-exit.png",
    "1-2-3-initial.png": "poki2-stage3-initial.png",
    "1-2-3-follow-spikes.png": "poki3-trace-sheet.png",
    "1-2-3-jump-passed.png": "poki3-adaptive-jump-end.png",
    "1-2-3-exit.png": "poki2-stage3-original-exit.png",
    "1-2-4-initial.png": "poki2-stage4-initial.png",
    "1-2-4-wave-and-first-riser.png": "poki2-stage4-blind-run.png",
    "1-2-4-wait-failure.png": "poki2-stage4-wait-death.png",
    "1-2-4-exit.png": "poki2-stage4-jump-route.png",
    "1-2-5-initial.png": "poki2-stage5-initial.png",
    "1-2-5-moving-spike.png": "poki2-stage5-real-trigger.png",
    "1-2-5-refuge.png": "poki2-stage5-after-first-wave.png",
    "1-2-5-exit.png": "poki2-stage5-original-exit.png",
    "door2-complete-map.png": "poki-door2-complete-map.png",
    "replica-1-2-5-refuge.png": "poki-replica-spike5-real-refuge.png",
    "replica-1-2-5-native-exit.png": "poki-replica-spike5-native-exit.png",
}
for dest, source in copies.items():
    path = Path("/tmp") / source
    if not path.is_file():
        raise FileNotFoundError(path)
    shutil.copyfile(path, shots / dest)

records = [
    {
        "id": "1-2-1", "name": "落台后地刺向左挪",
        "room": {"left": 174, "right": 750, "ceiling": 144, "floor": 360},
        "spawn": {"x": 582, "y": 187},
        "door": {"x": 246, "y": 324, "w": 36, "h": 36},
        "geometry": "右上短平台 x498..642、顶面216；左侧实心顶面压到252；下层地面360，左门246。",
        "mechanic": "下到右侧后向左走。第一组刺606..642固定，第二组426..462在接近时向左挪一格到390..426。",
        "solution": ["向右离开上平台，落到右侧下层。", "向左靠近并跨过第一组刺。", "触发第二组左移，留好距离再跨过去，走进左门。"],
        "old_error": "旧稿是右起点的单层平地，第二组刺仅隐藏后升起，没有上平台和左移。",
        "failure": True,
        "evidence": ["1-2-1-initial.png", "1-2-1-second-spike-moved.png", "1-2-1-exit.png", "1-2-2-initial.png"],
    },
    {
        "id": "1-2-2", "name": "中刺退来末刺挪走",
        "room": {"left": 66, "right": 894, "ceiling": 216, "floor": 324},
        "spawn": {"x": 114, "y": 295},
        "door": {"x": 822, "y": 288, "w": 36, "h": 36},
        "geometry": "低顶长房间，三组初始地刺246、462、678，各宽36；地面324，右门822。",
        "mechanic": "中间刺向左退到426，逼近玩家；末刺则向右移到714。按原位置贸然起跳或贴住后退刺会死亡。",
        "solution": ["跨过固定的第一组刺。", "触发中刺后退，退开并观察它的位置，再跳过去。", "触发末刺向右挪动，调整起跳距离，跨过去进右门。"],
        "old_error": "旧稿宽刺、自动往返中刺及末刺坐标均为近似，未重建原作房间。",
        "failure": True,
        "evidence": ["1-2-2-initial.png", "1-2-2-retreat.png", "1-2-2-last-spike-moved.png", "1-2-2-exit.png", "1-2-3-initial.png"],
    },
    {
        "id": "1-2-3", "name": "退到柱外跨过追刺",
        "room": {"left": 0, "right": 714, "ceiling": 36, "floor": 396},
        "spawn": {"x": 474, "y": 43},
        "door": {"x": 642, "y": 360, "w": 36, "h": 36},
        "geometry": "出生在中间高柱顶。三柱位于390、462、534，各宽36、底面360，柱底通道到地面396仅36高；左侧有开阔处，右门在低顶凹位。",
        "mechanic": "从中柱右边落下，首刺从498向左移，第二组随后从右侧追来；柱底无法正常跳过刺，必须退到柱外开阔处。",
        "solution": ["从中柱右侧落到下层。", "向左沿柱底跟随前方刺，赶在后方刺到达前离开柱区。", "在开阔处等后刺靠近，短向右跳后留在柱外，让刺过去，再向右进门。"],
        "old_error": "旧稿从左侧地面出发，三组刺和柱位近似，没有从柱顶下落、撤退和反向绕刺。",
        "failure": True,
        "evidence": ["1-2-3-initial.png", "1-2-3-follow-spikes.png", "1-2-3-jump-passed.png", "1-2-3-exit.png", "1-2-4-initial.png"],
    },
    {
        "id": "1-2-4", "name": "下谷后追刺爬上阶梯",
        "room": {"left": 0, "right": 960, "ceiling": 144, "floor_lowest": 432},
        "spawn": {"x": 150, "y": 223},
        "door": {"x": 786, "y": 216, "w": 36, "h": 36},
        "geometry": "两侧地面252；五级各36高的阶梯通向432深的谷底，谷底354..606，右阶梯606..750。",
        "mechanic": "从左侧开始的连续长刺沿下坡、谷底和右阶梯追来；直走会卡在第一上升台阶，等待会被后刺赶上。",
        "solution": ["向右下到谷底。", "连续跳上右侧五级阶梯，不能卡在台阶前等待。", "在刺波追到前进右门。"],
        "old_error": "旧稿只有三层谷底、五段分开触发的刺，没有原作五级阶梯和连续追刺。",
        "failure": True,
        "evidence": ["1-2-4-initial.png", "1-2-4-wave-and-first-riser.png", "1-2-4-wait-failure.png", "1-2-4-exit.png", "1-2-5-initial.png"],
    },
    {
        "id": "1-2-5", "name": "回凹槽避刺再冲左门",
        "room": {"left": 30, "right": 960, "ceiling_main": 288, "floor_main": 324},
        "spawn": {"x": 866, "y": 295},
        "door": {"x": 66, "y": 288, "w": 36, "h": 36},
        "geometry": "主通道288..324仅36高，左门在较高凹位；右侧894..930有36宽、地面360的下凹避险槽。",
        "mechanic": "靠左推进后短刺带向右扫过，低顶阻止直接跳过；回头躲进右侧凹槽，等它经过后出槽向左跑，随后另有刺波从右向左追来。",
        "solution": ["向左触发短刺带，立刻反向回右侧。", "落入凹槽，等第一条刺带从头顶经过。", "向左跳出凹槽并持续跑到左门，赶在第二条追刺填满通道前过门。"],
        "old_error": "旧稿是单层平地、四段隐藏刺和连续左跳，缺少低顶、凹槽、反向避险及两个不同刺波。",
        "failure": False,
        "evidence": ["1-2-5-initial.png", "1-2-5-moving-spike.png", "1-2-5-refuge.png", "1-2-5-exit.png", "door2-complete-map.png"],
    },
]
obs_path = reverse / "research/poki-live-observations.json"
obs = json.loads(obs_path.read_text())
obs["levels"] = [r for r in obs["levels"] if not r["id"].startswith("1-2-")]
for record in records:
    obs["levels"].append({
        "id": record["id"],
        "original_success_observed": True,
        "original_failure_observed": record["failure"],
        "room": record["room"], "spawn": record["spawn"], "door": record["door"],
        "geometry_observation": record["geometry"],
        "mechanic": record["mechanic"], "solution_observation": record["solution"],
        "old_replica_error": record["old_error"], "replica_browser_success": True,
        "evidence": ["poki-live/" + e for e in record["evidence"]],
        "independent_comparison": "2026录像47–94秒及2024光环助手第2大关文字攻略；版本仅逐关对照。",
        "conformity_status": "可见布局、机关顺序和原作路线已核对；触发窗口、刺速和物理参数仍为重建值。",
    })
obs["remaining_work"][0] = "Continue with original door three and individually reconstruct every pillar trap."
obs["replica_verification"] = {
    "routes": "../../only-one-door-replica/tests/poki-spikes-routes.log",
    "fidelity": "../../only-one-door-replica/tests/poki-spikes-fidelity.log",
    "browser": "../../only-one-door-replica/tests/poki-spikes-browser.json",
    "native_fifth": {"refuge": "playing; x918 y331; first wave triggered and passed",
                     "exit": "won; completed[1-2-5] = true",
                     "screenshots": ["poki-live/replica-1-2-5-refuge.png",
                                     "poki-live/replica-1-2-5-native-exit.png"]},
}
obs_path.write_text(json.dumps(obs, ensure_ascii=False, indent=2) + "\n")

raw_path = reverse / "outputs/levels.json"
raw = json.loads(raw_path.read_text())
by_id = {r["id"]: r for r in records}
for level in raw["levels"]:
    if level["id"] not in by_id:
        continue
    r = by_id[level["id"]]
    level["source_version"] = "指定Poki构建1cadebb3-d6cc-49ba-872b-a78291c7b895实玩；录像和文字攻略作逐关辅助。"
    level["layout"].update({
        "coordinate_system": "960x540截图归一化取整；不是原作碰撞数据。",
        "spawn": r["spawn"], "door": r["door"],
        "geometry": r["room"], "relative_description": r["geometry"],
    })
    level["mechanics"] = [{"description": r["mechanic"], "basis": "Poki连续实玩、原作失败/过门及录像对照", "trigger": None, "timing": None}]
    level["solution_steps"] = r["solution"]
    level["win_condition"] = "原作进门转场已观察；第二道门末关返回主线地图。"
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
    level["evidence"].append({
        "source_id": "POKI-LIVE", "url": obs["target_url"],
        "kind": "native_keyboard_play_and_screenshots", "retrieved_at": "2026-11-24",
        "build_id": obs["build_id"],
        "screenshots": ["research/poki-live/" + e for e in r["evidence"]],
        "original_success_observed": True, "original_failure_observed": r["failure"],
    })
    level["unverified"] = [
        "原作精确碰撞坐标、触发区域、刺速与物理数值未提取；截图值仅归一化测量",
        "精确时序、按键宽容窗口、音效、广告与跳过流程未逐关标定",
        "辅助录像与移动端攻略不证明整个版本或工作索引数量一致",
    ]
    level["ready_for_1_to_1"] = False
raw["meta"]["revision_notes"].append("2026-11-24：第二道门五关按指定Poki构建实玩重建；纠正上平台、后退刺、柱顶撤退、五级阶梯和凹槽避刺，仍未标定精确物理与时序。")
raw_path.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n")

spec_path = reverse / "outputs/level-spec.md"
spec = spec_path.read_text()
for r in records:
    raw_level = next(l for l in raw["levels"] if l["id"] == r["id"])
    text = "#### " + r["id"] + "：" + r["name"] + "\n\n"
    text += "指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，2026-11-24 构建 `" + obs["build_id"] + "`。"
    text += "辅助录像与原文字攻略仅作逐关对照，不据此推定整包一致。\n\n"
    text += "**可见布局**：" + r["geometry"] + " 坐标按960×540截图取整，非原作碰撞数据。\n\n"
    text += "**原作机关**：" + r["mechanic"] + "\n\n**实玩路线**：\n"
    text += "\n".join(f"{i + 1}. {step}" for i, step in enumerate(r["solution"])) + "\n\n"
    text += "**文字攻略对照（S16原文）**：" + raw_level["source_solution_quote"] + "\n\n"
    text += "**过门证据**：原作正常按方向键与W过门，后继关或地图已观察。"
    text += " 截图见 " + "、".join(f"[{e}](../research/poki-live/{e})" for e in r["evidence"]) + "。\n\n"
    text += "**复刻修正**：" + r["old_error"] + " 已替换为上述布局和机关路线。\n\n"
    text += "**核验边界**：原作失败" + ("已观察" if r["failure"] else "本轮未专门验证") + "；复刻错误路线、正确路线与重开已检查。"
    text += "触发范围、速度、物理和精确碰撞仍为复刻调校值，`ready_for_1_to_1=false`。\n\n"
    pattern = r"(?ms)^#### " + re.escape(r["id"]) + r"：.*?(?=^#### |\Z)"
    spec, count = re.subn(pattern, lambda _: text, spec, count=1)
    if count != 1:
        raise RuntimeError("missing spec section " + r["id"])
spec_path.write_text(spec)
print("Persisted 22 screenshots and five source/spec records; exact fidelity remains unverified.")
