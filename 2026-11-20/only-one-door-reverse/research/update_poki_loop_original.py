"""Freeze observed original chapter-15 routes; no local fidelity promotion."""
import json
from pathlib import Path

research = Path(__file__).resolve().parent
raw = research / "poki-live/fifteenth-door-raw"
path = research / "poki-loop-live-observations.json"
source = json.loads(path.read_text())
assert all(s["original_success_observed"] for s in source["stages"][:3])
fourth = source["stages"][3]
fourth.update(
    original_success_observed=True,
    status="original-main-route-and-independent-fifth-successor-confirmed; local-pending",
    success=[
        "poki15-4-continuous-four-button-maze.json",
        "poki15-4-final-door-align-success.json",
    ],
    independent_successor="poki15-5-observed-original-initial-0-initial.png",
)
fourth["mechanic"] = [
    "Leave the first support, align left and wrap vertically to press the first button.",
    "Cross the opened first column's lower gap, then wrap vertically to the second room's top.",
    "Walk off the top ledge to the right, return left over the middle ledge's button, and leave that ledge on its left to reach the lower ledge before crossing column two.",
    "In room three, leave the top to the right, return left off the middle ledge and land on the lower ledge; walk right across the third button, then descend through column three.",
    "In room four, leave the top to the right, return left across the fourth middle-ledged button, descend off its left edge onto the lower ledge, and cross column four.",
    "Align with the right door after a vertical wrap. Stopping at the far right misses the door because horizontal drift remains; a final left correction entered it.",
    "A growing wave of bottom saws kills slow or paused traversals. The interrupted first full traversal died; the uninterrupted retry reached the exit support.",
]
maze_failure = "poki15-4-fourth-gap-to-door-success.json"
if maze_failure not in fourth["failures"]:
    fourth["failures"].append(maze_failure)
fourth["pending"] = [
    "Exact button hitboxes, animated gap endpoints/speed, bottom-wave onset/motion, wrap/collider/physics calibration and local reconstruction.",
]
fifth = source["stages"][4]
fifth.update(
    name="双层单向跳口、前后锯夹行、诱巨锯后绕屏回门",
    original_success_observed=True,
    original_failure_observed=True,
    status="original-main-route-and-independent-completed-map-confirmed; local-pending",
    geometry={
        "idle_black_player_approximately": [476, 404, 8, 28],
        "door_outer": [210, 72, 36, 36],
        "start_support": [426, 432, 108, 72],
        "solid_rows": [
            [0, 108, 714, 36], [822, 108, 138, 36],
            [0, 180, 426, 36], [534, 180, 426, 36],
            [0, 252, 210, 36], [318, 252, 642, 36],
            [0, 324, 642, 36], [750, 324, 210, 36],
            [0, 396, 426, 36], [534, 396, 426, 36],
        ],
        "dashed_hatches_bottom_to_top": [
            [426, 396, 108, 36], [642, 324, 108, 36],
            [210, 252, 108, 36], [426, 180, 108, 36],
            [714, 108, 108, 36],
        ],
        "hatch_support_observation": "Four upper hatches catch the player at their bottom line after the first jump and at their top after a second jump. Settled visible player tops: second332/296, third260/224, fourth188/152, fifth116/80. Exact line thickness/collider remains unknown.",
        "observed_small_saw_rows_approximately": [306, 234, 162],
        "third_corridor_saws": {
            "count_observed": 2, "row_y": 162,
            "radius_approximately": 18,
            "front_wait_center_approximately": 480,
            "front_path_observed": "Enters from right, moves left to480, waits, then moves right.",
            "rear_path_observed": "Enters from left later and moves right; faster than the running player in these sampled traces.",
        },
        "top_giant_saw": {
            "center_y_approximately": 0,
            "radius_approximately": 108,
            "path_observed": "Emerges/grows near the left and rolls right through the top corridor.",
            "trigger": "Uncalibrated; turning at visible682 was too early to yield a safe route, waiting for a wide visible footprint was too late; turning near590 succeeded.",
        },
    },
    mechanic=[
        "Jump out of the starting notch onto the bottom corridor, run left and wrap to the right, then align over the hatch at642..750.",
        "Jump onto that hatch's lower dashed line, release and jump again to its upper line.",
        "Approach left to about402 before retreating right, wrap into the left side, and reach the next hatch at210..318; the direct left route meets a revealed saw.",
        "Use two jumps through the third hatch, run right to the middle hatch at426..534, and use two jumps again.",
        "On the next corridor, run left to about216. The front saw retreats to480 and waits while the rear saw enters from the left.",
        "The successful sampled route starts right as the rear saw becomes visible near the left boundary, passes between the two saws and begins the final two jumps around730. Waiting until the rear saw reaches70 loses too much lead and dies before the hatch.",
        "On the top corridor, approach left to about590, reverse right before the growing giant saw catches up, wrap into the left boundary and run right into the210 door.",
        "The successful fifth-stage input trace returned to the map with the completed fifteenth door. A separate later capture confirmed that map and normal Space input subsequently entered the distinct sixteenth-stage layout.",
    ],
    success="poki15-5-earlier-giant-trigger-retreat.json",
    independent_successor=[
        "poki15-5-independent-completed-map-and-sixteenth-successor-0-completed-fifteenth-door-map.png",
        "poki15-5-independent-sixteenth-layout.png",
    ],
    failures=[
        "poki15-5-double-jump-hatches-and-saws.json",
        "poki15-5-wrapped-hatch-route-first.json",
        "poki15-5-two-saw-baits-and-top-exit.json",
        "poki15-5-rear-saw-synchronized-return.json",
        "poki15-5-earlier-gap-and-fifth-hatch.json",
        "poki15-5-giant-bait-right-wrap-door-route.json",
        "poki15-5-visible-giant-trigger-right-wrap.json",
    ],
    pending=[
        "Calibrate exact saw count/activation conditions, trajectories, waits/endpoints, giant trigger/growth/motion, hatch collision lines, physics and all alternative branches; rebuild and verify locally.",
    ],
)
for stage in source["stages"]:
    stage["local_reconstruction_verified"] = False
    stage["ready_for_1_to_1"] = False
source["status"] = "all-five-original-main-routes-confirmed; local-rebuild-pending"
source["original_main_routes_confirmed"] = 5
source["local_reconstruction_verified"] = False
source["ready_for_1_to_1"] = False
source["quality"].update(
    first_round="Observed all five original layouts, route-changing events and source failures, including delayed maze saws and two-step hatch landings.",
    comparison="Independent walkthrough disagreed with direct third-stage door access, direct fifth-stage left traversal, early saw return and direct top-door return; normal original input distinguished those routes.",
    revisions="Restored rAF-only Canvas sampling, corrected maze HUD crop/alternating descents/final drift, added visible saw tracking, synchronized the final hatch return, and moved giant retreat earlier.",
    second_round="Fourth-stage entry yielded a distinct fifth layout; fifth-stage entry yielded a completed map, then an independent normal-input sixteenth-stage layout. Local reconstruction remains pending.",
)
source["independent_walkthrough"]["interval_seconds"] = [932, 1030]
source["independent_walkthrough"]["scope"] = (
    "Different build and no input log. Visible sequence confirms the third-stage cage return, fourth-stage alternating ledges, fifth-stage two-step hatches, two-saw timing and giant-saw retreat. Exact source parameters still require calibration."
)
for file in [
    "independent-bilibili-15-1006-1030.jpg",
    "independent-bilibili-15-1011-two-saws.jpg",
    "independent-bilibili-15-1015-giant-retreat.jpg",
]:
    assert (raw / file).is_file()
    if file not in source["independent_walkthrough"]["contact_sheets"]:
        source["independent_walkthrough"]["contact_sheets"].append(file)
capture_note = "Recovered rAF-only Canvas sampling after the visible viewport resized to640x360. Later traces were usable but GPU readback/image encoding still caused uneven wall-clock delays; sampled wall time must not be treated as exact source physics."
if capture_note not in source["capture_limitations"]:
    source["capture_limitations"].append(capture_note)
source["next"] = (
    "Replace all five local1-15 levels from this frozen source evidence; compare geometry and physics, test source wrong routes, verify current browser/restart/regressions, then promote canonical count70 to75 only after local verification. Continue16 and all remaining specified Poki content."
)
evidence = [
    "poki15-4-continuous-four-button-maze.json",
    "poki15-4-final-door-align-success.json",
    "poki15-5-observed-original-initial-0-initial.png",
    "poki15-5-earlier-giant-trigger-retreat.json",
    "poki15-5-earlier-giant-trigger-retreat-final.png",
    *fifth["independent_successor"], *fifth["failures"],
]
assert all((raw / name).is_file() for name in evidence)
source["frozen_original_evidence"] = evidence
path.write_text(json.dumps(source, ensure_ascii=False, indent=2) + "\n")
wiki = research.parents[2] / "code-wiki"
notes = {
    "README.md": "第十五门原作五关已逐关过门，最后独立确认完成地图并进入第十六门；本地仍未重建，累计原作+本地验证数保持70。[冻结来源](../2026-11-20/only-one-door-reverse/research/poki-loop-live-observations.json)。",
    "01-architecture.md": "第十五门来源阶段完成：双轴循环/换门、右笼横锯、最后安全台折返、四柱洞按钮迷宫、双层虚线跳口与前后锯/巨锯。五套旧本地平地模板必须整体替换；不能以过门主线证明精确1:1。",
    "02-runtime.md": "来源15-5的四个上层虚线跳口均有下沿和上沿两次承载，需两次独立起跳；原作还实测水平松键滑移与垂直循环。本地oneWay已有单向承载，但虚线绘制、双轴循环物理及参数仍需据原作验证。",
    "03-level-data.md": "第十五门新数据仍待写入levels.js，原作15-4/5现已完成。四柱开洞为324..432；15-5五跳口依次426/642/210/426/714，各宽108、厚36，每个上层跳口上下沿两次落地。顶层巨锯前约590折返再右绕屏是已成功路线，精确触发仍未知。[来源数据](../2026-11-20/only-one-door-reverse/research/poki-loop-live-observations.json)。",
    "04-running-and-testing.md": "第十五门原作完整路线已确认：[迷宫最终进门](../2026-11-20/only-one-door-reverse/research/poki-live/fifteenth-door-raw/poki15-4-final-door-align-success.json)、[第五关成功与完成地图](../2026-11-20/only-one-door-reverse/research/poki-live/fifteenth-door-raw/poki15-5-earlier-giant-trigger-retreat.json)、[独立第十六关后继](../2026-11-20/only-one-door-reverse/research/poki-live/fifteenth-door-raw/poki15-5-independent-sixteenth-layout.png)。rAF-only采样已恢复；墙钟延迟不能用于精确物理拟合。本地15门尚无新验收。",
    "05-research-and-release.md": "第十五门已冻结原作五条成功主线及错误路线，15-5完成地图和第十六关后继是独立二轮确认；旧模板未替换，canonical仍70、ready仍false。下一步重建15门并做地形/物理对照、错路、当前浏览器/重开/回归，随后继续16及剩余内容。",
}
assert len(notes) == 6 and wiki.is_dir()
for name, note in notes.items():
    file = wiki / name
    value = file.read_text()
    if note not in value:
        file.write_text(value + "\n" + note + "\n")
print(json.dumps({
    "original_routes": 5, "local_rebuilt": False,
    "canonical_count_unchanged": 70, "evidence_checked": len(evidence),
    "wiki_files_updated": len(notes), "ready_for_1_to_1": False,
}, ensure_ascii=False))
