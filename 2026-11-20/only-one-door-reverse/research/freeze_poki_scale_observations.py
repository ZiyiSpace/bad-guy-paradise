"""Freeze visible original scale-door evidence before replacing local templates."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "poki-live" / "ninth-door-raw"

def files(*names):
    for name in names:
        if not (RAW / name).is_file():
            raise FileNotFoundError(RAW / name)
    return [f"poki-live/ninth-door-raw/{name}" for name in names]

stages = [
    {
        "id": "1-9-1",
        "mechanic": "左下按钮逐渐拉长角色。须立即回身穿过低顶刺区，在中段跳碰顶按钮变矮，穿过柱下窄道；末段按钮再拉长并变窄，须在头部碰右上侧刺以前抵达出口。",
        "geometry": {
            "spawn_visible": [115, 259], "door": [894, 360, 36, 36],
            "left_wall": 30, "right_wall": 930,
            "left_ceiling": [30, 0, 252, 180],
            "middle_ceiling": [282, 0, 144, 144],
            "hanging_column": [426, 0, 72, 360],
            "left_floor_top": [30, 390, 288],
            "right_floor_top": [390, 930, 396],
            "buttons": [
                {"center": [48, 288], "face": "up"},
                {"center": [354, 144], "face": "down"},
                {"center": [552, 396], "face": "up"},
            ],
            "spikes": [
                {"span": [138, 282], "top": 180, "height": 12, "face": "down"},
                {"span": [390, 426], "top": 384, "height": 12, "face": "up"},
                {"span": [426, 498], "top": 360, "height": 12, "face": "down"},
                {"rect": [882, 36, 48, 36], "face": "left"},
            ],
        },
        "shape_observations": [
            {"pose": "normal standing", "visible_bbox": [11, 29]},
            {"pose": "fully tall standing", "visible_bbox": [11, 100]},
            {"pose": "short standing", "visible_bbox": [11, 15]},
            {"pose": "late giant standing", "visible_bbox": [5, 351]},
            {"note": "Running frames widen/squash the drawn sprite. Visible bounds are not measured collision bounds."},
        ],
        "solution": "先向左触碰48按钮，立刻向右；在337附近开始跳碰354顶按钮，变矮后向右连续走至门。完整成功trace在full-solution；下一关画面证明过门。",
        "failure": "等第一次拉长完全后再向右，在顶刺起点附近死亡；末段等巨人长满再向右也死亡。",
        "evidence": files("poki9-1-entry-final.png", "poki9-1-full-solution.json",
                          "poki9-1-full-solution-final.png",
                          "poki9-1-waiting-tall-failure-repeat-key.json",
                          "poki9-1-waiting-tall-failure-repeat-key-final.png",
                          "poki9-1-giant-continue.json", "poki9-1-giant-continue-final.png",
                          "poki9-2-entry-final.png"),
    },
    {
        "id": "1-9-2",
        "mechanic": "左下按钮整体放大，跳碰左顶按钮后缩成极小角色并改写地面。跨两条窄坑到右按钮，变大过程中立即回跳到新出现的中间按钮，恢复普通尺寸，再跨末坑过门。",
        "geometry": {
            "spawn_visible": [151, 403], "door": [894, 396, 36, 36],
            "left_wall": 30, "right_wall": 930,
            "upper_ceiling_spikes": [66, 858, 72, 12],
            "left_overhang": [30, 180, 108, 36],
            "right_overhang": [858, 0, 72, 360],
            "initial_floor_spans": [[30, 246, 432], [678, 930, 432]],
            "after_ceiling_button_floor_spans": [
                [30, 102, 432], [138, 246, 432], [282, 642, 432], [678, 930, 432]
            ],
            "buttons": [
                {"center": [48, 432], "face": "up"},
                {"center": [120, 216], "face": "down"},
                {"center": [696, 432], "face": "up"},
                {"center": [462, 432], "face": "up", "initially_hidden": True},
            ],
        },
        "shape_observations": [
            {"pose": "first enlargement standing", "visible_bbox": [67, 175]},
            {"pose": "tiny standing after ceiling button", "visible_bbox": [2, 7]},
            {"pose": "right enlargement", "note": "Transition reached width/height 94/246 before return button began shrinking; final target requires calibration."},
        ],
        "solution": "在左按钮后对准顶按钮并保持跳至真实碰到；tiny-gap-return含小人跨坑、触右按钮后回跳、踩中间按钮的连续记录。normal-exit为最终跨坑过门，随后第3关画面确认。",
        "failure": "没有真正碰到左顶按钮就向右跳，旧宽坑保持开放；落入坑后触右按钮放大并撞顶刺。该失败不是完整正确前缀下的右按钮反例。",
        "evidence": files("poki9-2-entry-final.png", "poki9-2-ceiling-button-correct.json",
                          "poki9-2-ceiling-button-correct-final.png",
                          "poki9-2-tiny-gap-return.json", "poki9-2-tiny-gap-return-final.png",
                          "poki9-2-normal-exit.json", "poki9-2-normal-exit-final.png",
                          "poki9-2-ceiling-and-pit-first.json",
                          "poki9-2-ceiling-and-pit-first-final.png",
                          "poki9-3-entry-final.png"),
    },
    {
        "id": "1-9-3",
        "mechanic": "先变窄爬阶梯，从侧刺与立墙之间下降。落到下地面后马上向左跳，避开回程突然开的坑；踩左下按钮变宽，继续按跳跃穿过三根弹跳横线，末台按钮恢复宽度再过门。",
        "geometry": {
            "spawn_visible": [115, 187], "door": [858, 72, 36, 36],
            "left_wall": 30, "right_wall": 930,
            "upper_left_ceiling": [30, 0, 252, 72],
            "upper_left_floor": [30, 216, 252, 72],
            "stairs": [[174, 180, 36, 36], [210, 144, 36, 72], [246, 108, 36, 108]],
            "shaft_wall": [318, 0, 36, 288],
            "shaft_side_spikes": [282, 144, 22, 36],
            "right_ceiling": [354, 0, 576, 36],
            "lower_floor": [30, 396, 756, 72],
            "left_base": [0, 468, 246, 72],
            "return_pit": [246, 390, 396],
            "exit_ledge": [786, 108, 144, 36],
            "buttons": [
                {"center": [48, 216], "face": "up"},
                {"center": [48, 396], "face": "up"},
                {"center": [804, 108], "face": "up"},
                {"center": [930, 342], "face": "left", "effect": "not observed"},
            ],
            "springs": [
                {"bar": [498, 390, 36, 2], "initially_hidden": True},
                {"bar": [606, 282, 36, 2], "base": [606, 288, 36, 36]},
                {"bar": [714, 174, 36, 2], "base": [714, 180, 36, 36]},
            ],
            "note": "Hidden first spring is centered516, not at516 as its left edge.",
        },
        "shape_observations": [
            {"pose": "narrow standing", "visible_bbox": [2, 29]},
            {"pose": "wide standing", "visible_bbox": [112, 29]},
            {"pose": "wide running", "visible_bbox": [202, 24]},
        ],
        "solution": "第三阶跳越侧刺，x299左右松右键后惯性落在314附近；到下地面即向左跳。下方按钮后向右持续跳，需在弹跳横线接触期间保留跳跃输入。最终恢复普通宽度，门动画及第4关画面确认。",
        "failure": "过早在288/296停下会撞侧刺；在窄井内反向纠正也会撞刺。回到下地面直接向左走会掉进246..390新坑。停止跳跃的横移在弹跳横线间坠回底层；连续跳跃通过。",
        "evidence": files("poki9-3-entry-final.png", "poki9-3-back-jump-opening-gap.json",
                          "poki9-3-wide-to-spring.json", "poki9-3-wide-to-spring-final.png",
                          "poki9-3-continuous-spring-jumps.json",
                          "poki9-3-continuous-spring-jumps-final.png",
                          "poki9-3-narrow-shaft-correct.json",
                          "poki9-3-narrow-shaft-brake.json",
                          "poki9-3-springs-to-exit.json",
                          "poki9-3-spring-transfer-timing.json",
                          "poki9-4-entry-final.png"),
    },
    {
        "id": "1-9-4",
        "mechanic": "左下按钮慢慢加宽，向右连续跳阶梯；右端按钮再加宽到可跨回左侧长台。须继续跳上左长台，然后一直向左进入门；下地面和阶梯随后长刺。",
        "geometry": {
            "spawn_visible": [510, 403], "door": [66, 216, 36, 36],
            "left_wall": 30, "right_wall": 930, "ceiling_bottom": 216,
            "left_exit_ledge": [30, 252, 432, 36],
            "lower_floor": [30, 432, 540, 108],
            "stairs": [[534, 396, 36, 36], [642, 360, 36, 36],
                       [750, 324, 36, 36], [858, 288, 36, 36]],
            "buttons": [{"center": [444, 432], "face": "up"},
                        {"center": [876, 288], "face": "up"}],
            "late_spikes": "从左下地面向右铺开，最后四个阶梯也有向上刺；精确铺开时序待标定。",
        },
        "shape_observations": [
            {"pose": "first widening late running", "visible_bbox": [181, 24]},
            {"pose": "second widening standing", "visible_bbox": [315, 29]},
            {"pose": "second widening running", "visible_bbox": [566, 24]},
        ],
        "solution": "jump-back-to-ledge记录完整成功路线；接触右端按钮后仍保持向左跳，登上252长台后释放跳键并一直向左。第五关画面独立确认过门。",
        "failure": "停止跳跃后只向左会卡在左长台的侧面，最终阶梯全部长刺并死亡。长等右端按钮后再操作也死亡。",
        "evidence": files("poki9-4-entry-final.png", "poki9-4-jump-back-to-ledge.json",
                          "poki9-4-jump-back-to-ledge-final.png",
                          "poki9-4-full-timed-left.json", "poki9-4-full-timed-left-final.png",
                          "poki9-4-huge-left-exit-final.png", "poki9-5-entry-final.png"),
    },
    {
        "id": "1-9-5",
        "mechanic": "左按钮缩小后开18宽的下降井。下房间中、左、右三个顶按钮逐次出现并改变宽高；中按钮之后两侧长刺，不能跑到墙边。右按钮恢复普通尺寸、打开另一口上升井并出现弹跳横线，跳回上层门。",
        "geometry": {
            "spawn_visible": [331, 259], "door": [606, 252, 36, 36],
            "upper_left_room": [282, 252, 108, 36],
            "upper_middle_room": [390, 216, 216, 72],
            "upper_right_room": [606, 252, 72, 36],
            "upper_floor_top": 288, "lower_ceiling_bottom": 324,
            "lower_room": [354, 324, 252, 72],
            "floor_top": 396, "entry_shaft": [408, 288, 18, 36],
            "exit_shaft": [534, 288, 36, 36],
            "upper_spikes": [354, 252, 36, 12],
            "buttons": [
                {"center": [300, 288], "face": "up"},
                {"center": [480, 324], "face": "down", "initially_hidden": True},
                {"center": [444, 324], "face": "down", "initially_hidden": True},
                {"center": [516, 324], "face": "down", "initially_hidden": True},
            ],
            "side_spikes": [[354, 360, 12, 36], [594, 360, 12, 36]],
            "final_spring": [534, 390, 36, 2],
        },
        "shape_observations": [
            {"pose": "small standing", "visible_bbox": [6, 15]},
            {"pose": "middle expansion transition", "visible_bbox": [24, 10]},
            {"pose": "left expansion transition", "visible_bbox": [180, 18]},
            {"pose": "after third ceiling button", "visible_bbox": [20, 25], "note": "ordinary running frame"},
        ],
        "solution": "continuous-three-buttons记录左缩小、落井、中480、左444、右516的连续真实接触。final-spring-exit记录对准552弹跳横线，身体升到上层台面以上再向右进门。随后换门过渡与第十门第一关画面确认。",
        "failure": "把“左”误作左墙会死亡；一部分no-player/death标签来自空白帧或门动画，不能直接当死亡证据。",
        "evidence": files("poki9-5-entry-final.png", "poki9-5-continuous-three-buttons.json",
                          "poki9-5-continuous-three-buttons-final.png",
                          "poki9-5-final-spring-exit.json", "poki9-5-final-spring-exit-final.png",
                          "poki9-5-left-wall-change-final.png",
                          "poki9-completion-screen-final.png"),
    },
]

out = {
    "url": "https://poki.com/zh/g/level-devil",
    "build": "1cadebb3-d6cc-49ba-872b-a78291c7b895",
    "observed_at": "2026-11-24",
    "method": "Normal visible keyboard inputs; screenshots and frame-wise visible canvas pixel observations. Original engine state/source not read or changed.",
    "status": "Original solutions observed for five scale stages; local ninth-door templates have not yet been replaced.",
    "geometry": "Screen-measured; collision bounds and animation/trigger parameters are not fully calibrated.",
    "ready_for_1_to_1": False,
    "stages": stages,
    "raw_label_corrections": [
        "poki9-5-final-spring-exit controller state death is door disappearance during completion. Visible door closure and subsequent tenth-door entry establish success.",
        "poki9-completed-map.png showed tenth-door stage one after an eye transition, not a selection map; moved into tenth-door-raw/poki10-1-entry-final.png.",
        "Single no-player frames do not establish death. Some canvases briefly draw completely black; controller now filters these before steering.",
        "Oversize sprite/death particles caused old size-filter labels to be wrong. PRESS ANY KEY, actual death particles, next-stage geometry and door animation are checked separately.",
    ],
    "remaining": [
        "Replace all five ninth-door templates and implement independent width/height tweening plus original spring-jump behavior; run two verification rounds and visible/native regression.",
        "Freeze collision bounds, size-change targets/durations/anchors, spike schedules and spring input boundaries.",
        "Observe unused third-stage right-wall button and a correct-prefix second-stage enlargement failure.",
        "Recheck controller labels before merging into canonical evidence and six Code Wiki files.",
        "Continue tenth door and all remaining Poki mainline; retain previous outstanding calibration and mobile checks.",
    ],
}

for stage in stages:
    stage["original_solution_verified"] = True
    stage["local_reconstruction_verified"] = False
    stage["ready_for_1_to_1"] = False
path = ROOT / "poki-scale-observations.json"
path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"path": str(path), "original_solutions": len(stages), "local_reconstructed": 0}))
