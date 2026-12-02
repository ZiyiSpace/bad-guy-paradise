"""Preserve the actual sixth-door input observations before rebuilding the replica."""
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
archive = research / "poki-live" / "sixth-door-raw"
archive.mkdir(exist_ok=True)
for source in sorted(Path("/tmp").glob("poki6*")):
    if source.is_file() and source.suffix in {".png", ".json", ".mjs"}:
        shutil.copyfile(source, archive / source.name)
helpers = archive / "helpers"
helpers.mkdir(exist_ok=True)
for name in ["poki-fast.mjs", "poki-fast-canvas.mjs", "poki-pixels.mjs",
             "poki-batch.mjs", "poki-right-walk.mjs", "poki-gap-jump.mjs",
             "poki-stack-pixel-controller.mjs", "poki-plank-pixel-controller.mjs",
             "poki-stairs-pixel-controller.mjs"]:
    shutil.copyfile(Path("/tmp") / name, helpers / name)

definitions = [
    {
        "id": "1-6-1", "name": "走上薄舌后向右载人",
        "room": {"walls": [66, 894], "ceiling": 144, "floor": 360,
                 "left_floor": [66, 174], "right_floor": [786, 894],
                 "initial_bridge": [174, 360, 108, 36]},
        "spawn": {"x": 114, "y": 331}, "door": {"x": 822, "y": 324, "w": 36, "h": 36},
        "mechanic": "初始左台伸出108宽薄舌。走上去后薄舌右移、携带玩家，松开方向键仍移动；最终左边缘到750，与右台接合。",
        "solution": "站在薄舌较靠中部的位置随它右移，接近右台后向右进门。",
        "failure": "第一轮将人物移到薄舌前端后长等，出现PRESS ANY KEY；失败的具体承载边界仍待进一步分辨。旧文字攻略的前后块掉落还未由这次连续画面独立确认。",
        "evidence": ["poki6-1-first-probe.json", "poki6-1-second-probe.json", "poki6-1-ride-trace.json",
                     "poki6-1-arrived.png", "poki6-1-end-trace.json", "poki6-2-actual-spawn.png"],
    },
    {
        "id": "1-6-2", "name": "先向左载人，折返时向左跳",
        "room": {"walls": [66, 894], "ceiling": 144, "floor": 360,
                 "left_floor": [66, 174], "bridges_x": [246, 426, 606, 786],
                 "bridge_size": [108, 36]},
        "spawn": {"x": 834, "y": 331}, "door": {"x": 102, "y": 324, "w": 36, "h": 36},
        "mechanic": "出生后静置不移动。开始方向操作后整组薄台先向左运动并载人，随后折返向右；折返阶段薄台逐渐变窄。连续画面中间隙随整列位移周期变化。",
        "solution": "初期沿台向左走少许后停住，乘台到左侧折返点；向右折返时向左跳到前台，走到其左沿再次向左跳，进入左门。",
        "failure": "跟随左移阶段提前跳会掉进缝里；一直被动乘坐，在折返、变窄及回到右侧后掉落。",
        "evidence": ["poki6-2-oscillation.json", "poki6-2-motion.json", "poki6-2-safe-first.json",
                     "poki6-2-passive-full.json", "poki6-2-complete-route.json", "poki6-3-spawn-check.png"],
    },
    {
        "id": "1-6-3", "name": "两侧轮流叠台，末层立即离开",
        "room": {"walls": [174, 786], "ceiling": 144, "floor": 252,
                 "left_floor": [174, 354], "right_floor": [606, 786],
                 "base_bridge": [426, 432, 108, 36], "stack_tops": [396, 360, 324, 288, 252]},
        "spawn": {"x": 223, "y": 223}, "door": {"x": 714, "y": 216, "w": 36, "h": 36},
        "mechanic": "跳落中间低台后，新薄台从右、左、右、左、右轮流横移进来，叠高五层，每层36。新台侧面会把人物挤下去；最高层到252后整个叠台下沉。",
        "solution": "落到低台后在每块薄台接近时跳上新层，保持在台上；最后一次跳向右侧落脚，随后立即向右再跳，进入右门。",
        "failure": "不跳被新台挤落；起跳早于新台到脚下会落回旧层；上到最高层后继续等待，塔下沉后无法跳到门台。",
        "evidence": ["poki6-3-first-route.json", "poki6-3-stack-arrival-route.json",
                     "poki6-3-stack-verified-route.json", "poki6-3-controller-route.json",
                     "poki6-3-controller-035.png", "poki6-4-actual-spawn.png"],
    },
    {
        "id": "1-6-4", "name": "窄台依次重现，后方台再消失",
        "room": {"walls": [102, 858], "ceiling": 36, "floor": 252,
                 "left_floor": [102, 282], "right_floor": [678, 858],
                 "bridges_x": [318, 390, 462, 534, 606], "bridge_size": [36, 36]},
        "spawn": {"x": 114, "y": 223}, "door": {"x": 786, "y": 216, "w": 36, "h": 36},
        "mechanic": "开始操作后五块窄台消失，然后从左向右依次重现，后方用过的台还会消失。台的重现有宽度变化。当前过门路线中在第四台及末台分别停留，末台保持可见。",
        "solution": "等第一块台出现再起跳；每到一块台就等待下一块重现，跨过五块台后跳到右门台。",
        "failure": "在台仍未重现时直接跨越没有落脚点。早期跨台失败还受到浏览器长帧停顿影响，不能将所有失败归于机关。",
        "version_correction": "旧文字攻略称末台会第二次消失；本次在第四台长等及在末台落脚、停留后直接到门，没有观察到该第二次消失，不据文字攻略添加机关。",
        "evidence": ["poki6-4-actual-spawn.png", "poki6-4-disappearance.json", "poki6-4-after-timeout.png",
                     "poki6-4-last-edge-probe.json", "poki6-4-last-land-observed.json",
                     "poki6-4-door-route.json", "poki6-5-actual-spawn.png"],
    },
    {
        "id": "1-6-5", "name": "阶梯下沉，留在升台上跳到门",
        "room": {"walls": [102, 858], "ceiling": 36, "spawn_floor": 432,
                 "left_floor": [102, 282], "stairs": [[282, 396], [354, 360], [426, 324],
                 [498, 288], [570, 252], [642, 216], [714, 180]],
                 "step_width": 72, "exit_floor": [786, 144]},
        "spawn": {"x": 223, "y": 403}, "door": {"x": 786, "y": 108, "w": 36, "h": 36},
        "mechanic": "逐级上跳时已经过的阶梯下沉。642..714的倒数第二台向上升至144，714..786的末台下沉；按常规继续跳到末台会掉下去。",
        "solution": "依次跳到642..714平台后停止横移，等平台升至门台高度144；从平台右侧向右跳，跳过已下沉的末台，进入门。",
        "failure": "未停在上升台上，继续按阶梯节奏跳向714..786会下坠；已保存原作失败连续画面。",
        "evidence": ["poki6-5-actual-spawn.png", "poki6-5-controller-route.json",
                     "poki6-5-controller-026.png", "poki6-5-controller-030.png", "poki6-completed-map-check.png"],
        "pixel_controller_note": "连续画面controller.done=false、tag=failure是像素识别误判：门动画时人物消失早于x>785。最终图为门动画，随后截图为完成地图，不能把controller标记当作原作死亡。",
    },
]
for definition in definitions:
    for name in definition["evidence"]:
        assert (archive / name).is_file(), name
    definition.update({
        "original_success_observed": True,
        "replica_rebuilt": False,
        "geometry_status": "visible screen coordinates rounded to 960x540",
        "parameter_status": "exact timing, collision and player physics not calibrated",
    })
payload = {
    "target_url": "https://poki.com/zh/g/level-devil",
    "build_id": "1cadebb3-d6cc-49ba-872b-a78291c7b895",
    "observed_at": "2026-11-24",
    "input": "Original game keyboard / DOM KeyboardEvent to visible canvas; only rendered pixels observed, original runtime not modified.",
    "levels": definitions,
    "next": "Rebuild sixth-door levels and required platform behavior; two verification rounds, original comparison and visible replica browser checks. Then continue all remaining mainline doors.",
}
(research / "poki-platform-observations.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
print(f"Saved sixth-door raw captures and {len(definitions)} original-success observations.")
