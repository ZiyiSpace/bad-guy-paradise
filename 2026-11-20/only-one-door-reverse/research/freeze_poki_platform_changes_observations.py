"""Freeze confirmed original routes without claiming the local rebuild is done."""
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
path = research / "poki-platform-changes-live-observations.json"
raw = research / "poki-live/fourteenth-door-raw"
data = json.loads(path.read_text())
stage = data["stages"][4]
stage.update(
    original_success_observed=True,
    original_failure_observed=True,
    local_reconstruction_verified=False,
    status="original-main-route-and-independent-completed-map-confirmed; local-rebuild-pending",
)
stage["geometry"].update(
    moving_platforms_observed=[
        {"label": "A lower right-to-left raft", "w": 108, "h": 36,
         "top_y": 396, "initial_x_approximately": 678,
         "motion": "travels left past x102 and continues out of the left side"},
        {"label": "B first left lift", "x": 102, "w": 108, "h": 36,
         "motion": "appears from below y540, rises through raft A, then continues above the top"},
        {"label": "C middle right-to-left raft", "w": 108, "h": 36,
         "top_y": 252, "initial_x_approximately": 786,
         "motion": "travels left across the room and out of the left side"},
        {"label": "D second left lift", "x": 102, "w": 108, "h": 36,
         "motion": "appears from below y540, rises and stops at y72"},
        {"label": "E final left-to-right raft", "w": 108, "h": 36,
         "top_y": 108,
         "motion": "enters through the left wall, passes beneath lift D, then travels to the doorway"},
    ],
    observed_changed_right_column=(
        "The first right column sinks while the lower left-going raft separates from it. "
        "The original stairs later descend, rather than remaining as an upward return route."
    ),
)
stage["mechanic"] = [
    "The apparent nearby exit cannot be reached by the observed early or edge short jumps.",
    "Five short leftward jumps down the stairs reach the leftmost block; sprite-center "
    "tracking avoids confusing the running animation's left edge with the physical position.",
    "The right starting column descends and the lower raft A moves left at y396. "
    "The stairs later sink, dropping the waiting player onto raft A.",
    "A separate lift B rises from below at x102, overtakes raft A and carries the player up. "
    "The lower raft does not itself turn upward.",
    "While riding lift B, jump right at approximately player y125 and stop around x244 "
    "to land on the approaching middle raft C at y252.",
    "Raft C keeps moving left out of the room. Leave its moving support and maintain "
    "approximately x164 so the player drops onto the second lift D coming from below.",
    "Lift D stops at y72. Wait until final raft E, entering from the left at y108, "
    "has exposed a right overhang beyond x210; jumping right earlier falls into empty space.",
    "Jump right onto raft E, ride without input, then move right at approximately "
    "player x762 and drop into the door. The original door visibly turns striped, "
    "and the independent map shows Movement completed and the next door selected.",
]
stage["solution"] = (
    "Five leftward short edge jumps to the leftmost stair; wait for raft A and lift B. "
    "Hop right from lift B near player y125 to x244 onto raft C. Before it carries the "
    "player into the left wall, maintain x164 and drop onto lift D. Ride D to y72 and "
    "wait until raft E exposes its right end beyond x210 at y108. Hop right onto E, "
    "ride to approximately player x762, then move right off it into the door."
)
stage["evidence"]["failure"] += [
    "poki14-5-full-automatic-platform-route-probe.json",
    "poki14-5-earlier-edge-full-platform-route.json",
    "poki14-5-second-platform-visible-transfer.json",
    "poki14-5-reloaded-third-high-platform-route.json",
]
stage["evidence"]["partial_progress"] += [
    "poki14-5-fast-pixel-supported-descent.json",
    "poki14-5-continuous-leftmost-platform-watch.json",
    "poki14-5-third-platform-neutral-drop-route.json",
]
stage["evidence"]["success"] = [
    "poki14-5-emerging-right-platform-complete-route.json",
    "poki14-5-emerging-right-platform-complete-route-action.js",
    "poki14-5-emerging-right-platform-complete-route-final.png",
]
stage["evidence"]["independent_successor"] = [
    "poki14-5-independent-completed-map.png",
]
for src, dest in [
    ("/tmp/only-door-ch1-906-932-1-0.jpg", "independent-bilibili-14-5-906-925.jpg"),
    ("/tmp/only-door-ch1-906-932-1-1.jpg", "independent-bilibili-14-5-926-931.jpg"),
]:
    shutil.copy2(src, raw / dest)
stage["evidence"]["independent_walkthrough"] = [
    "independent-bilibili-14-5-906-925.jpg",
    "independent-bilibili-14-5-926-931.jpg",
]
stage["independent_walkthrough"] = {
    "url": "https://www.bilibili.com/video/BV1gzGA64EvM/?t=906",
    "title": "《只有一道门》第一章 通关攻略",
    "interval_seconds": [906, 931],
    "retrieved_at": "2026-11-24",
    "scope": "Visual platform order and transfer comparison; different build, no visible input log.",
}
stage["observation_corrections"] = [
    "The old return-stair-power probe began without a visible grounded leftmost player; "
    "it did not demonstrate the jump power of an actual return from that stair.",
    "The label 'death' in sprite-center-full-platform-route was an observation false "
    "negative: the y>=70 scan excluded a living character above that height.",
    "The whole black frame in third-platform-neutral-drop-route was not accepted "
    "as a player death or win. Follow-up screenshot showed the living upper player; "
    "page input later stalled and normal page reload restored the unfinished fifth stage.",
    "Overlapping rafts/lifts produce merged terrain rectangles. They are separate "
    "moving platforms, not evidence that a single platform changes dimensions.",
    "HUD progress pixels during startup and fall animation are not used as proof "
    "of stage completion; the original completed map is the independent success check.",
]
stage["pending"] = [
    "Exact source physics, trigger regions, platform start times/speeds/endpoints, "
    "all alternative paths, current local implementation and browser validation.",
]
data.update(
    status="original-five-main-routes-and-independent-successors-confirmed; local-rebuild-pending",
    local_reconstruction_verified=False,
    ready_for_1_to_1=False,
    quality={
        "first_round": "Original keyboard-and-visible-pixel traversal and observed wrong routes.",
        "comparison": "Faster sprite-center sampling versus bounding-left-edge sampling; "
        "independent 906..931 second walkthrough versus the original platform sequence.",
        "revisions": "Corrected false missing/death readings and separated the five moving "
        "platforms; delayed the final hop until the right overhang becomes visible.",
        "second_round": "Original complete fifth-stage door entry and subsequent completed "
        "map independently observed. Local chapter has not yet been rebuilt or verified.",
    },
)
assert all(s["original_success_observed"] for s in data["stages"])
references = []
for s in data["stages"]:
    for names in s["evidence"].values():
        for name in names:
            assert (raw / name).is_file(), name
            references.append(name)
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({
    "original_routes_confirmed": 5,
    "evidence_references_checked": len(references),
    "local_chapter_rebuilt": False,
    "canonical_verified_local_count_unchanged": 65,
    "ready_for_1_to_1": False,
}, ensure_ascii=False))
