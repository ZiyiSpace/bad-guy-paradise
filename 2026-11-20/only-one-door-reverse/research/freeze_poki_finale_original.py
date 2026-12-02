"""Freeze visible original finale evidence without promoting local fidelity."""
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
raw = research / "poki-live/sixteenth-door-raw"
path = research / "poki-finale-live-observations.json"
source = json.loads(path.read_text())
if source.get("local_reconstruction_verified"):
    raise SystemExit("Finale evidence is already merged with local verification; use update_poki_finale_evidence.py.")
assert len(source["stages"]) >= 3
assert all(s["original_success_observed"] for s in source["stages"][:3])

fourth = {
    "id": "1-16-4",
    "name": "反转重力绕横梁、六按钮连锁、折返新刺和门槽追锯",
    "original_success_observed": True,
    "original_failure_observed": True,
    "local_reconstruction_verified": False,
    "ready_for_1_to_1": False,
    "geometry": {
        "idle_black_player_approximately": [42, 222, 12, 30],
        "left_wall": [0, 0, 30, 540],
        "beam_top_and_bottom": [252, 288],
        "initial_right_inner_column": [858, 36, 36, 252],
        "initial_right_outer_column": [894, 0, 36, 324],
        "revealed_door_outer": [894, 216, 36, 36],
        "door_shaft_visible_top_in_successful_route": 108,
        "button_centers_in_activation_order": [
            [228, 288], [336, 252], [840, 288],
            [228, 252], [444, 288], [606, 252],
        ],
        "unpressed_button_visible_width_and_height_approximately": [24, 12],
        "top_spikes_revealed_on_return": [246, 240, 36, 12],
        "lower_spikes_left_of_fifth_button": [390, 288, 36, 12],
        "lower_spikes_right_of_fifth_button": [462, 288, 36, 12],
        "saw_center_rows": [252, 288],
        "saw_radius_initial_approximately": 24,
        "saw_radius_late_approximately": 42,
    },
    "mechanic": [
        "A grounded jump reverses gravity. The body accelerates upward, wraps through the top to the bottom, and settles against the beam underside. The reverse jump falls through the bottom, wraps to the top, and lands on the beam.",
        "Airborne jump presses can be ignored. Several failed recordings issued the next press before contact had settled; later routes distinguish arrival pixels from grounded idle frames.",
        "Upper and lower saws repeatedly travel along opposite sides of the beam. Their visible size increases during the button sequence. Exact trigger, growth increments and physical constants are not measured.",
        "The first underside bump at228 is a button. A flip at150 followed by immediate right movement misses it, leaves the exit hidden and can reach the far-right wall without solving the stage.",
        "Contact at228 exposes the right door and the next top button at336. The route flips down immediately after settling on the first button, aligns with336 in the air, lands, then leaves vertically before moving right to avoid the upper saw.",
        "Before the returning lower saw intercepts the player, a flip near540 returns to the top; a later flip near822 reaches the underside button at840.",
        "The third contact reveals a new top button at228 and the adjacent246..282 spikes. Returning directly on the top meets a saw. The observed route flips near666, travels left below the beam, then flips near354 while moving left to land at the new228 top button without walking through those spikes.",
        "The next lower button at444 is flanked by390..426 and462..498 spikes. Running right below the beam dies before reaching it. A stationary wrap from228, a return wrap while moving right to the safe top at444, and a stationary upward wrap land directly on that button.",
        "A sixth top button at606 is then reached. The complete recording also avoids the final returning lower saw through a stationary underside landing and another downward wrap toward the right wall.",
        "Immediate final doorway descent meets a large saw. The successful route waits24 sampled frames on the safe top near834, wraps upward in place to the beam underside, then wraps down while moving right into the door shaft.",
        "The successful recording ends with the distinct fifth-stage floor at288, six initial bumps and right door. A separate later recording confirms that geometry and five filled progress marks.",
    ],
    "success": "poki16-4-delayed-last-wall-wrap.json",
    "independent_successor": "poki16-4-independent-successor-16-5-0-next-stage-initial.png",
    "failures": [
        "poki16-4-beam-up-probe.json",
        "poki16-4-wrap-past-right-wall.json",
        "poki16-4-three-buttons-route.json",
        "poki16-4-grounded-sequential-buttons.json",
        "poki16-4-fourth-button-early-air-alignment.json",
        "poki16-4-six-buttons-last-saw-avoidance.json",
        "poki16-4-door-shaft-wait-for-upper-saw.json",
    ],
    "comparison_source": {
        "url": "https://www.bilibili.com/video/BV1gzGA64EvM/?t=1090",
        "range_seconds": [1090, 1116],
        "contact_sheets": [
            "independent-bilibili-16-1090-1113.jpg",
            "independent-bilibili-16-1114-1137.jpg",
        ],
        "scope": "Different build; visible gravity wraps, sequential bumps, new spikes and final door descent support the mechanism sequence, not exact current-build parameters.",
    },
    "pending": [
        "Repeat the complete route with an independent normal browser-keyboard recording; synthetic canvas keyboard events were used in the current capture.",
        "Calibrate saw activation, travel endpoints, growth, button contact bounds and door-shaft animation.24 sampled frames are an observed route input, not a source physics constant.",
        "Reconstruct and verify locally, including meaningful wrong routes, restart and affected regressions.",
    ],
}

fifth = {
    "id": "1-16-5",
    "name": "六凸钮逐次减速抖屏、左移出口和右侧巨型锯齿压墙",
    "original_success_observed": True,
    "original_failure_observed": True,
    "local_reconstruction_verified": False,
    "ready_for_1_to_1": False,
    "geometry": {
        "idle_black_player_approximately": [78, 258, 12, 30],
        "floor": [0, 288, 960, 252],
        "initial_door_outer": [858, 252, 36, 36],
        "shifted_left_door_outer": [30, 252, 36, 36],
        "initial_button_centers": [228, 336, 444, 552, 660, 768],
        "initial_button_visible_top": 276,
        "initial_button_visible_width_approximately": 24,
    },
    "mechanic": [
        "Ordinary continuous right movement walks across the six raised bumps. Each contacted bump shrinks toward a thin tab; increasing visible camera shake and decreasing travel pace are recorded.",
        "The early walking sample advances about60 pixels per10 sampled frames before the first contact, roughly45 after the first, and progressively less after later contacts. This is visible displacement evidence, not an exact time-scale or speed-multiplier measurement.",
        "Near the last part of the platform, the door suddenly moves to the far left and the six raised buttons disappear.",
        "Continuing right after that move reaches a real death prompt while a giant jagged shape advances from the right.",
        "A complete fresh-spawn recording instead releases right and holds left as soon as the moved door is visible, runs back across the flat floor and enters the left exit before the advancing shape catches up.",
        "That recording continues into the dark eye transition. A separate later capture shows a distinct324-high floor with a landscape door, proving a successor rather than treating disappearance or particles as success.",
    ],
    "success": "poki16-5-walk-buttons-and-left-door-return.json",
    "independent_successor": "poki16-5-independent-completed-successor-0-next-stage-initial.png",
    "failures": ["poki16-5-continue-right-after-six-buttons.json"],
    "evidence": ["poki16-5-direct-right-buttons.json"],
    "comparison_source": {
        "url": "https://www.bilibili.com/video/BV1gzGA64EvM/?t=1118",
        "scope": "Independent footage shows jumping across bumps, the leftward door move, return path and advancing right shape. The directly observed walking route also succeeds.",
    },
    "pending": [
        "Compare a complete jumping route with the observed walking route and measure whether slowdown affects the whole simulation or only movement.",
        "Measure each contact trigger, shake amplitude, door relocation trigger and advancing shape trajectory; reconstruct and verify locally.",
    ],
}

source["stages"] = source["stages"][:3] + [fourth, fifth]
source.update(
    status="all-five-original-main-routes-observed; local-reconstruction-pending",
    original_main_routes_confirmed=5,
    local_reconstruction_verified=False,
    ready_for_1_to_1=False,
    active_stage="post-finale-map; Part-II-stage-not-entered",
)
source["post_finale"] = {
    "counted_as_numbered_stage": False,
    "geometry": {
        "floor": [0, 324, 960, 216],
        "idle_black_player_approximately": [150, 294, 12, 30],
        "landscape_door_outer": [858, 288, 36, 36],
        "later_purple_part_two_door_center_approximately": [90, 306],
    },
    "observed_behavior": [
        "Approaching the landscape door around800 repeatedly scatters the player into particles and returns a narrow body near270 above the floor; no death prompt is shown.",
        "Angry red eyes appear and a purple Part2! doorway rises at the left.",
        "Walking left into that doorway returns a visible map with a PartII Levels banner, completed finale and purple doorway. The first PartII stage has not been entered.",
    ],
    "evidence": [
        "poki16-post-finale-landscape-gateway.json",
        "poki16-post-finale-enter-landscape-door.json",
        "poki16-post-finale-enter-part-two-door.json",
        "poki16-post-finale-enter-part-two-door-10-part-two-successor.png",
    ],
    "pending": "Measure the ending-door rejection trigger and map/PartII transition; retain this sequence in local reconstruction rather than ending after the fifth exit.",
}
source["quality"].update(
    first_round="Checked original fourth/fifth layouts, button contacts, grounded input, wrong-side saw interceptions, newly revealed spike routes and fifth-stage left-door movement.",
    substantive_comparison="Compared immediate versus grounded flips, running through versus wrapping around the fifth-button spikes, immediate doorway descent versus delayed stationary wall wrap, and continuing right versus returning left after the fifth door moves. Recovered independent footage confirms the broad sequence.",
    revision="Aligned button centers while allowing visible horizontal drift, waited for stable contacts, added stationary wraps around spike groups and timed the final wall wrap before descending.",
    second_round="The current fourth-stage complete recording reaches fifth-stage terrain, confirmed separately with five progress marks. The current fifth-stage complete recording reaches the324-high ending scene, confirmed separately; subsequent normal input records repeated landscape rejection and the purple-door return to a completed map. No local fidelity promotion.",
)
source["next"] = "补16-1整段复验，重建并验收本地第十六门五关及结尾；随后继续PartII及指定Poki其余主线、前门支路/参数、全量清点和手机。"

for src, dst in [
    ("/tmp/poki16-4-independent-01.jpg", "independent-bilibili-16-1090-1113.jpg"),
    ("/tmp/poki16-4-independent-02.jpg", "independent-bilibili-16-1114-1137.jpg"),
]:
    if Path(src).is_file():
        shutil.copyfile(src, raw / dst)

evidence = [fourth["success"], fourth["independent_successor"], fifth["success"],
            fifth["independent_successor"], *fourth["failures"], *fifth["failures"],
            *fourth["comparison_source"]["contact_sheets"], *source["post_finale"]["evidence"]]
assert all((raw / file).is_file() for file in evidence)
assert len(json.loads((raw / fourth["success"]).read_text())["records"]) > 700
assert json.loads((raw / "poki16-4-independent-successor-16-5.json").read_text())["records"][-1]["progress"] == [True] * 5
assert json.loads((raw / "poki16-5-independent-completed-successor.json").read_text())["records"][0]["platforms"][0]["y"] == 324
source["frozen_original_evidence"] = evidence
path.write_text(json.dumps(source, ensure_ascii=False, indent=2) + "\n")

aggregate = research / "poki-live-observations.json"
audit = json.loads(aggregate.read_text())
assert len(audit["levels"]) == 75
audit["active_audit"].update(
    id="post-1-16-map",
    original_success_observed=True,
    replica_rebuilt=False,
    pending_source_stage="1-16-5",
    pending_source_success_observed=True,
    pending_source_main_routes=5,
    next=source["next"],
)
aggregate.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n")

wiki = research.parents[2] / "code-wiki"
notes = {
    "README.md": "第十六门原作五关主线现已过门，第四/五关均有完整录像及独立后继；结尾景色门会反复弹回，左侧Part2!紫门返回完成地图。本地16门未重建，累计原作+本地验证仍75，精确1:1未完成。[终门来源](../2026-11-20/only-one-door-reverse/research/poki-finale-live-observations.json)。",
    "01-architecture.md": "第十六门新增实测：第四关反转重力绕横梁、六按钮连锁、折返新刺和右侧门槽追锯；第五关六钮减速抖屏、左移门与右侧巨型压墙。第五关后仍有324高结尾场景、景色门弹回和Part2!紫门，不能直接结束。",
    "02-runtime.md": "原作16-4只有落稳后跳跃才能反转重力，空中按键可被忽略；上下循环并非普通短跳。六个按钮逐个揭露，锯轮后期半径约42可跨到横梁另一侧，最后门槽落下也会被扫到。16-5连续走可按六钮，逐次行进变慢并抖屏，精确倍数及是否全局时间缩放待测。",
    "03-level-data.md": "第十六门原作五条主线来源已冻结，但levels.js仍是旧稿、reference仍75。16-4按钮依次下228/上336/下840/上228/下444/上606；返程顶刺246..282，下444两侧刺390..426和462..498。16-5地面288、按钮228/336/444/552/660/768，门由858移到30；结尾另有地面324。",
    "04-running-and-testing.md": "2026-11-25原作使用TaskSpace1/p1，当前留在完成地图，输入已释放。[第四关完整成功](../2026-11-20/only-one-door-reverse/research/poki-live/sixteenth-door-raw/poki16-4-delayed-last-wall-wrap.json)、[第五关完整成功](../2026-11-20/only-one-door-reverse/research/poki-live/sixteenth-door-raw/poki16-5-walk-buttons-and-left-door-return.json)均有独立后继。仍需16-1整段复验、本地五关及结尾当前浏览器/错路/重开/回归；采样帧数和墙钟不能直接当源物理常数。",
    "05-research-and-release.md": "第十六门原作五关主线已确认，第五关后结尾的景色门反复散粒弹回、Part2!紫门和完成地图也已实测。原作第四关终槽立即落下会被大锯杀死；延迟在右墙顶换边的完整路线成功。本地旧稿尚未替换、canonical仍75、ready仍全false；来源通关与本地复刻验收分开记录，继续16重建及PartII。",
}
assert len(notes) == 6
for name, note in notes.items():
    file = wiki / name
    text = file.read_text()
    if note not in text:
        file.write_text(text + "\n" + note + "\n")
assert all(note in (wiki / name).read_text() for name, note in notes.items())
print(json.dumps({
    "original_main_routes": 5, "local_rebuilt": False,
    "canonical_count_unchanged": 75, "checked_evidence": len(evidence),
    "wiki_files_updated": 6, "ready_for_1_to_1": False,
}, ensure_ascii=False))
