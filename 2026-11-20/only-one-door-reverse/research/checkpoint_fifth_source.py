"""Preserve verified fifth-room source inputs and rendered pixels."""
from pathlib import Path
import json
import shutil

RESEARCH = Path(__file__).resolve().parent
RAW = RESEARCH / "poki-live/part-two-fourth-door-raw"
SOURCE = Path("/tmp/poki-part-two-fourth-door-raw")
TAGS = [
    "poki4-stage5-straight-focused",
    "poki4-stage5-ride",
    "poki4-stage5-ride-hop",
    "poki4-stage5-late-hop",
    "poki4-stage5-center-ride",
    "poki4-stage5-upper-route",
    "poki4-stage5-moving-gears",
    "poki4-stage5-position-timed-hops",
    "poki4-stage5-return-dodge",
    "poki4-stage5-peak-tracked-return",
    "poki4-stage5-short-return-dodge",
    "poki4-stage5-final-crossing",
    "poki4-stage5-post-win-map",
]

copied = []
RAW.mkdir(parents=True, exist_ok=True)
for tag in TAGS:
    data = json.loads((SOURCE / (tag + ".json")).read_text())
    for name in [tag + ".json", tag + "-action.js"] + [i["file"] for i in data["images"]]:
        shutil.copy2(SOURCE / name, RAW / name)
        copied.append(str((RAW / name).relative_to(RESEARCH)))

approach = json.loads((RAW / "poki4-stage5-short-return-dodge.json").read_text())
finish = json.loads((RAW / "poki4-stage5-final-crossing.json").read_text())
last = approach["records"][-1]["player"]
first = finish["records"][0]["player"]
assert last["x"] == first["x"] == 330
assert last["y"] == first["y"] == 159
assert approach["state"] == "return-recenter"
assert finish["state"] == "door-result"
assert finish["records"][-1]["door"] is None
assert finish["records"][-1]["progress"] == [False] * 5

checkpoint = {
    "id": "2-4-5",
    "name": "移动长板绕行，齿轮移位反追与放大消失",
    "source_url": "https://poki.com/zh/g/level-devil",
    "observed_at": "2026-11-25",
    "method": "Ordinary keyboard input and visible canvas pixels only.",
    "original_success_observed": True,
    "original_success_recording_complete": True,
    "success_recording_segments": [
        "poki4-stage5-short-return-dodge.json",
        "poki4-stage5-final-crossing.json",
        "poki4-stage5-post-win-map.json",
    ],
    "segment_continuity": {
        "previous_end_player": last,
        "next_start_player": first,
        "state": "Plank and moving upper gear have stopped; no input between captures.",
    },
    "success_confirmation": {
        "victory_transition": "poki4-stage5-final-crossing-14-stable-successor.png",
        "stable_chapter_map": "poki4-stage5-post-win-map-1-focused-room.png",
        "visually_inspected": True,
    },
    "initial_geometry": {
        "spawn": [78, 375, 12, 30],
        "door": [30, 144, 36, 36],
        "door_base": [30, 180, 36, 36],
        "visible_initial_plank": [0, 405, 210, 18],
        "plank_size_candidate": [252, 18],
        "plank_initial_center_candidate": [84, 414],
        "gears": [
            [228, 198, 18], [480, 198, 18], [732, 198, 18],
            [480, 342, 18], [264, 450, 18], [696, 450, 18],
        ],
        "measurement_resolution": 3,
    },
    "mechanic": [
        "Walking right starts the plank translating right and rotating downward.",
        "Standing on it carries the player; lower-right gear requires a jump.",
        "Centering after that jump avoids being carried beyond the right boundary.",
        "Plank rotates upward and rises, then translates slowly left near upper gear height.",
        "Middle upper gear moves right from 480 to about 552, then moves left to about 264.",
        "Left upper gear grows substantially and disappears before the plank reaches it.",
        "The middle gear's leftward return overtakes a passive rider; another jump can dodge it.",
        "Plank stops with visible bounds about 102..354; stationary gear at about 264 remains.",
        "Final jump over that gear and a separate jump across the door gap lead to victory.",
    ],
    "successful_visible_input_route": [
        "R; walk right to about x120 and release.",
        "Ride to x651; jump right until x738.",
        "Steer to the visible plank center while it travels right and rises.",
        "On the leftward upper return, jump left near x771 to pass the right upper gear.",
        "Recenter after the plank center has passed to the left of that gear.",
        "Jump left near x588 to pass the shifted middle gear at about x552.",
        "Recenter, then jump right as the reversing middle gear catches up from the right.",
        "Stop the rightward jump once the current gear is about 39px to the player's left.",
        "Ride until the plank stops and player is at about x330.",
        "Walk left to x303, jump left to x219, then land.",
        "Walk left to x114 and jump left to x48; release and observe victory and map.",
    ],
    "source_failure_routes": [
        {"record": "poki4-stage5-straight-focused.json", "cause": "Walk off the plank and fall."},
        {"record": "poki4-stage5-ride.json", "cause": "Passive ride contacts the lower-right gear."},
        {"record": "poki4-stage5-ride-hop.json", "cause": "Jump at x615 lands on the lower-right gear."},
        {"record": "poki4-stage5-late-hop.json", "cause": "Uncentered rider travels outside right boundary."},
        {"record": "poki4-stage5-upper-route.json", "cause": "Treating middle gear as stationary misses its rightward displacement."},
        {"record": "poki4-stage5-return-dodge.json", "cause": "Passive upper return is caught by reversing middle gear."},
        {"record": "poki4-stage5-peak-tracked-return.json", "cause": "Overlong rightward dodge leaves the supporting plank."},
    ],
    "replica_rebuilt": False,
    "replica_browser_success": False,
    "ready_for_1_to_1": False,
    "pending": "Replace existing fifth-stage template; measure current PNG plank trajectory and gear timings; verify local success, failures and R; compare PNG geometry; register six Wikis. Exact dynamics, HUD and phone remain unverified.",
    "evidence": copied,
}
path = RESEARCH / "poki-part-two-fourth-fifth-source-checkpoint.json"
path.write_text(json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"checkpoint": str(path), "copied_files": len(copied),
                  "original_passage": True, "replica_rebuilt": False}, ensure_ascii=False))
