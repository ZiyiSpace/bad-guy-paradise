"""Preserve seventh-door rendered-pixel evidence without claiming completed parity."""
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
archive = research / "poki-live" / "seventh-door-raw"
archive.mkdir(parents=True, exist_ok=True)
for source in sorted(Path("/tmp").glob("poki7*")):
    if source.is_file() and source.suffix in {".png", ".json", ".mjs", ".inc"}:
        shutil.copyfile(source, archive / source.name)
helpers = archive / "helpers"
helpers.mkdir(exist_ok=True)
for name in ["poki-fast-canvas.mjs", "poki-batch.mjs", "poki-pixels.mjs"]:
    shutil.copyfile(Path("/tmp") / name, helpers / name)

definitions = [
    {
        "id": "1-7-1", "name": "弹簧后冒刺，最后一块弹簧要跳过",
        "room": {"walls": [30, 930], "ceiling": 36, "floor": 432,
                 "upper_cavity": [30, 354], "upper_floor": [66, 216, 864, 36],
                 "springs": [[138, 216, 36], [246, 432, 36],
                             [462, 432, 36], [678, 432, 36]]},
        "spawn": {"x": 331, "y": 187},
        "door": {"x": 822, "y": 396, "w": 36, "h": 36},
        "mechanic": "向左经过上层弹簧后，上层左侧冒刺；下层前两块弹簧弹起时，前方地刺出现。第三块下层弹簧上方出现顶刺，照前两块的方式直接跑过去会被顶刺杀死。",
        "solution": "向左下到地面，向右踩前两块弹簧跨刺；到第三块前普通起跳，越过弹簧后进门。",
        "failure": "第二次下层弹起后停止横移会落在新刺上；连续向右跑过三块弹簧会撞顶刺。",
        "evidence": ["poki7-1-current.png", "poki7-1-stop-on-spikes.png",
                     "poki7-2-spawn.png", "poki7-1-run-23.png", "poki7-1-skip-last-2.png",
                     "poki7-1-after-solution.png", "poki7-2-actual-spawn.png"],
        "original_success_observed": True,
    },
    {
        "id": "1-7-2", "name": "第一槽救人，第二槽空，第三槽要弹回",
        "room": {"walls": [30, 930], "ceiling": 72, "floor": 324,
                 "pits_x": [246, 426, 606], "pit_width": 36,
                 "initial_spikes": [[282, 72], [462, 72], [642, 72]],
                 "saving_springs": [[246, 396, 36], [606, 396, 36]],
                 "new_raised_spring": [570, 288, 36]},
        "spawn": {"x": 79, "y": 295},
        "door": {"x": 822, "y": 288, "w": 36, "h": 36},
        "mechanic": "第一槽出现弹簧托起玩家。第二槽没有救命弹簧，接近时槽后地刺消失。第三槽也有弹簧，但右侧刺变宽，左侧另升起一块弹簧；从槽直接向右弹会落刺。",
        "solution": "第一槽直接落下随弹簧向右；普通跳过第二槽。落入第三槽后，在弹起高处向左回落到新升起弹簧；压到它之前开始向右，借更高位置越刺进门。",
        "failure": "套用第一槽经验直接跑过第二槽会摔死；第三槽直接向右会落刺。左返后加速过晚也会落到末刺。",
        "evidence": ["poki7-2-actual-spawn.png", "poki7-2-blind-result.png",
                     "poki7-2-after-third.png", "poki7-2-controller-1795516472541.json",
                     "poki7-2-controller-1795516472541-19.png", "poki7-3-actual-spawn.png"],
        "original_success_observed": True,
        "controller_note": "控制器done=false/failure记录的是过门后的全屏眼睛动画，后继第三关画面确认成功。保留原始标记。",
    },
    {
        "id": "1-7-3", "name": "跟随移动弹簧反复落脚",
        "room": {"walls": [30, 930], "ceiling": 72, "floor": 432,
                 "left_floor": [30, 180, 288], "right_floor": [750, 180, 288],
                 "spike_floor": [210, 750], "initial_spring": [246, 396, 36],
                 "visible_spring_bar_width": 54},
        "spawn": {"x": 115, "y": 259},
        "door": {"x": 822, "y": 252, "w": 36, "h": 36},
        "mechanic": "落入刺坑时有弹簧接住。弹簧随进程向右移动；人物全速向右会跑过下一次落脚点。画面中基座和弹簧横线可以分离，追踪旧基座也会失去弹簧。",
        "solution": "下到弹簧后，空中左右微调，保持跟住弹簧横线；弹簧移到右台边时随一次弹起向右登台进门。",
        "failure": "盲目持续向右会落在弹簧前方的刺上；仅跟旧基座也会掉下去。",
        "evidence": ["poki7-3-actual-spawn.png", "poki7-3-blind-14.png",
                     "poki7-3-blind-result.png", "poki7-3-controller-1795516747536.json",
                     "poki7-3-controller-1795516826578.json", "poki7-3-final-right-5.png",
                     "poki7-3-after-exit.png", "poki7-4-actual-spawn.png"],
        "original_success_observed": True,
    },
    {
        "id": "1-7-4", "name": "出生弹簧左退，出口突然冒弹簧顶刺",
        "room": {"walls": [30, 930], "ceiling": 36,
                 "spawn_floor": [66, 72, 36, 36], "column": [138, 36, 36, 180],
                 "first_spring": [102, 396, 36], "shifted_first_spring_x": 66,
                 "stairs": [[174, 288, 216], [390, 216, 216], [606, 144, 216]],
                 "other_initial_springs": [[318, 288, 36], [534, 216, 36]],
                 "hidden_final_spring": [750, 144, 36],
                 "hidden_ceiling_spikes": [714, 36, 108, 12],
                 "exit_floor": [822, 468, 108]},
        "spawn": {"x": 79, "y": 43},
        "door": {"x": 858, "y": 432, "w": 36, "h": 36},
        "mechanic": "出生点下方的第一弹簧由102退到66。下落时向左追上，弹簧压下时及时向右可上第一阶；中间两块弹簧送上第二、第三阶。最高阶初始没有弹簧，走近末端才出现750位置弹簧和714..822顶刺，盲走被弹起撞死。",
        "solution": "下落向左追第一弹簧，压到它前及时向右，经中间弹簧上阶。第三弹簧若提前向右而落在高阶侧墙下，返回弹簧再向右跳可登高阶。716附近普通起跳跳过新冒出的末弹簧，再从右侧落到低处门台；过门实玩从右边缘往左回到门内。",
        "failure": "出生后持续向右会错过左退弹簧；追上后向右加速过晚仍无法登上第一阶。高阶末端普通走直接接触新弹簧会撞顶刺。",
        "evidence": ["poki7-4-actual-spawn.png", "poki7-4-first-outcome.png",
                     "poki7-4-controller-1795517042302.json",
                     "poki7-4-controller-1795517069872.json",
                     "poki7-4-controller-1795517401163.json",
                     "poki7-4-high-last-reveal-b.png",
                     "poki7-4-end-controller-1795517610057.json",
                     "poki7-4-actual-door.png", "poki7-5-verified-spawn.png"],
        "original_success_observed": True,
        "parameter_gap": "弹簧自然反弹与主动跳跃如何叠加仍未精确标定；第三弹簧首次离开和返回离开的高度存在差异，不能用墙钟录像推定引擎公式。",
    },
    {
        "id": "1-7-5", "name": "四弹簧整组错位，稳定后再换落点",
        "room": {"walls": [30, 930], "ceiling": 108,
                 "left_floor": [30, 216, 324], "right_floor": [714, 216, 324],
                 "initial_springs": [[282, 396, 36], [390, 396, 36],
                                     [498, 396, 36], [606, 396, 36]],
                 "base_height": 36, "visible_spring_bar_width": 54,
                 "observed_group_offsets_in_order": [36, 0, 36, 72]},
        "spawn": {"x": 115, "y": 295},
        "door": {"x": 858, "y": 288, "w": 36, "h": 36},
        "mechanic": "起步跨入大坑时四弹簧整体右挪36；往后的路线中整组又左挪、右挪、右挪。过早追下一块会落空。当前轨迹末尾四基座从初始位置各右移72，最后基座678..714接到右台。",
        "solution": "左台212附近起跳瞄准右移后的第一弹簧。每到一块保持跟住，等整组移动稳定后利用下一次弹起向下一块移动。经过四块，末次向右落到右门台进门。",
        "failure": "从左台直接跑下去会错过右移后的第一弹簧；在位移过程中急着换落点也会掉进大坑。早期控制器还因末弹簧横线与右墙连在一起而漏识别，属于观测方法错误，保留记录。",
        "evidence": ["poki7-5-verified-spawn.png", "poki7-5-blind-0.png",
                     "poki7-5-blind-1.png", "poki7-5-controller-1795517779742.json",
                     "poki7-5-controller-1795517834444.json",
                     "poki7-5-controller-1795517886484.json",
                     "poki7-5-controller-1795517935137.json", "poki7-completed-map.png"],
        "original_success_observed": True,
        "controller_note": "done=false/failure发生在门动画人物消失以后；随后完成地图确认过门。",
    },
]
for definition in definitions:
    for name in definition["evidence"]:
        assert (archive / name).is_file(), name
    definition.update(replica_rebuilt=False, geometry_status="visible 960x540 screen coordinates rounded",
                      parameter_status="timing, bounce law, collision windows and physics not calibrated")
payload = {"target_url": "https://poki.com/zh/g/level-devil",
           "build_id": "1cadebb3-d6cc-49ba-872b-a78291c7b895", "observed_at": "2026-11-24",
           "input": "Normal keyboard events and visible canvas pixels; no original game runtime modified.",
           "levels": definitions, "next": "逐关重建第七门并两轮运行核验；继续所有剩余主线及参数标定。"}
(research / "poki-spring-observations.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
print(f"Preserved {len(list(archive.glob('*')))} raw files; all five original exits confirmed; replica not yet rebuilt.")
