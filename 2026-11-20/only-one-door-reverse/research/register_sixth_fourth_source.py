"""Freeze the successful fourth source run and its independent fifth successor."""
import hashlib
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
raw = research / "poki-live/part-two-sixth-door-raw"
temporary = Path("/tmp/poki-part-two-sixth-door-raw")
manifest_path = research / "poki-part-two-sixth-source-manifest.json"
read = lambda p: json.loads(p.read_text())
def write(p, value):
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

tags = ["poki2-sixth4-fourth-column-clear", "poki2-sixth5-independent-arrival"]
run, successor = [read(temporary / (tag + ".json")) for tag in tags]
assert run["state"] == "success-watch" and run["actionError"] is None
assert run["records"][-1]["progress"] == [True] * 5
assert "door-transition" in [q["state"] for q in run["images"]]
assert not any("retry" in q.get("input", []) for q in run["records"]
               if q.get("state") not in ["start", "reset", "ready"])
assert all(q["progress"] == [True] * 5 and q["input"] == []
           for q in successor["records"] if not q.get("blank"))
assert successor["records"][-1]["player"] == {"x": 474, "y": 78, "w": 12, "h": 30}
assert successor["records"][-1]["door"] == {"x": 180, "y": 366, "w": 27, "h": 30}

manifest = read(manifest_path)
old_files = dict(manifest["files"])
for name, digest in old_files.items():
    assert hashlib.sha256((raw / name).read_bytes()).hexdigest() == digest
for tag, record in zip(tags, [run, successor]):
    names = [tag + ".json", tag + "-action.js"] + [q["file"] for q in record["images"]]
    for name in names:
        assert name not in old_files
        shutil.copy2(temporary / name, raw / name)
        manifest["files"][name] = hashlib.sha256((raw / name).read_bytes()).hexdigest()
    if tag not in manifest["runs"]:
        manifest["runs"].append(tag)
manifest.update(source_passed=["2-6-1", "2-6-2", "2-6-3", "2-6-4"],
                active="2-6-5", ready_for_1_to_1=False)
write(manifest_path, manifest)

source = {
    "id": "2-6-4", "name": "双按钮改向加速，第四轮后抢先跳过出口挡块",
    "source_url": "https://poki.com/zh/g/level-devil", "observed_at": "2026-11-25",
    "method": "Ordinary keyboard events and visible canvas pixels only; no engine or storage inspection.",
    "original_success_observed": True, "original_success_recording_complete": True,
    "single_capture_complete": True, "replica_rebuilt": False,
    "replica_browser_success": False, "ready_for_1_to_1": False,
    "source_captures": tags, "successor": "2-6-5",
    "geometry": {
        "coordinate_system": "960x540 visible canvas pixels; screen shake must be normalized.",
        "spawn_visible": [906, 366, 12, 30],
        "door_outer": [30, 360, 36, 36], "door_grey": [36, 366, 27, 30],
        "floor": [30, 396, 900, 144],
        "first_button_bands": [[684,393,24,3], [687,384,18,9], [690,381,12,3]],
        "first_button_pressed": [684,393,24,3],
        "second_button_bands": [[648,393,24,3], [651,384,18,9], [654,381,12,3]],
        "second_button_pressed": [648,393,24,3],
        "exit_wall": [102,360,36,36],
        "rain_teal_lefts": [
            [180,252,324,396,468,648,720,792,864],
            [72,144,216,288,468,540,612,684,756,828,900],
            [72,144,216,288,360,432,612,684,756,828,900],
            [108,180,252,324,396,468,720,792,864],
            [72,144,216,288,360,432,504,576,648,720,792,864]],
        "rain_sprite_bounds": [27,36],
        "diagonal_adjacent_y_difference": 18
    },
    "observations": [
        "The first floor button is initially raised at x684..708; after activation its visible top depresses to y393.",
        "Initial left input moves left around190px/s. Following first activation left moves right around66px/s and right moves left around66px/s.",
        "Four horizontal falling rows precede a fifth staggered full row. Fifth right-side pots land first.",
        "The second raised button appears at x648..672 during the later rows. Contact depresses it, restores leftward left input and gives about270px/s movement.",
        "Premature movement after a row hits the still expanding fragments. Wall time alone is unreliable when browser sampling stalls.",
        "A solid36px-high,36px-wide obstruction rises at x102..138 near the exit. Running left without the final jump stops on its right side and eventually dies.",
        "A successful single run waits for the fourth row's visible fragments to clear, runs left at the restored speed, jumps the obstruction, enters the door before the diagonal front arrives, and automatically reaches fifth progress.",
        "Independent no-input observation confirms fifth spawn474,78,12,30 and door grey180,366,27,30."
    ],
    "original_solution": [
        "Move from the right spawn toward the first button; the selected run jumps near x750, but still activates the button.",
        "After inversion use right input to reach the first gap aroundx588, then the second gap aroundx390.",
        "Use left input to move right into the third gap aroundx534 after second-row descent.",
        "Let third-row fragments settle; move right toward the second button using the inverted left input.",
        "When the same left input begins moving rapidly left after second-button contact, release nearx588..570.",
        "Observe the fourth row'sx108 pot reaching the floor and wait until the large connected and detached fragments have cleared.",
        "Hold left to run toward the door; jump nearx190 to clear the raisedx102..138 obstruction and continue into the door."
    ],
    "timing_limit": "Rates are visible-motion estimates, not native timing or exact collision proof.",
    "pending": "Rebuild fourth, compare terrain/button/pot masks, play main and counterexamples, R resets and continuous1→2→3→4→5. Fifth source route still pending. Exact1:1 remains unverified."
}
write(research / "poki-part-two-sixth-4-source.json", source)

checkpoint_path = research / "poki-part-two-sixth-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint.update(active="2-6-5", source_passed=manifest["source_passed"],
                  replica_pending=["2-6-4"], phase="fourth-source-frozen-build-fourth-then-play-fifth",
                  ready_for_1_to_1=False)
checkpoint["current_original"].update(id="2-6-5", state="Independent no-input fifth terrain confirmed.",
                                     visible_spawn=[474,78,12,30],
                                     visible_door_grey=[180,366,27,30])
checkpoint["remaining"] = source["pending"]
checkpoint["quality"]["source_fourth"] = {
    "first_round": "Standing and stationary/directional jumps fail against the fifth staggered row.",
    "comparison": "Visible platform rows reveal a second raised button at648; pressing it restores normal direction and boosts movement. Wall-only running stalls against the raised exit block.",
    "revision": "Wait out third fragments, press second button, release after reversal, distinguish fourth108-column from fifth diagonal pots, leave after visible debris clears, jump near190.",
    "second_round": "Uninterrupted source fourth run passes; independent no-input fifth progress/terrain confirms the successor. Frozen source hashes retain all259 prior files unchanged."
}
write(checkpoint_path, checkpoint)
exploration_path = research / "poki-part-two-sixth-fourth-exploration.json"
exploration = read(exploration_path)
exploration.update(status="source_passed_replica_pending", original_success_observed=True,
                   success_capture=tags[0], independent_successor_capture=tags[1],
                   source_file="poki-part-two-sixth-4-source.json",
                   remaining=source["pending"])
exploration["corrections"] = [
    "The initial bump is a button, and a second button appears at648. Its successful contact changes controls and speed.",
    "Trying to survive the fifth row in the middle misses the button-assisted exit route.",
    "Some narrow black death fragments resemble actor bounds; isolated motion alone is insufficient. Success is confirmed by door entry and independent fifth progress.",
    "Row4 must be tracked by its108 column; using the globally lowest pot after it clears accidentally waits for row5."
]
write(exploration_path, exploration)
wiki = research.parents[2] / "code-wiki"
current = ("第六门前三关原作与本地实玩通过；第四关原作完整通关并独立确认第五关，第四关本地待重建。"
           "双按钮改向加速、四轮碎裂后抢先离开和门前挡块已实玩确认；107条已核来源、108个reference、222条本地路线。精确1:1未通过。")
link = "[第六门证据与进度](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-checkpoint.json)"
heading = "### 2026-11-25 · 第六门第四关原作通过"
for path in wiki.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n"
    path.write_text(text)
assert len(list(wiki.glob("*.md"))) == 6
print(json.dumps({"source_passed": manifest["source_passed"], "frozen_files": len(manifest["files"]),
                  "previous_files_unchanged": len(old_files), "active": "2-6-5",
                  "replica_pending": ["2-6-4"], "wiki_pages": 6}, ensure_ascii=False))
