"""Freeze the successful fifth play across two continued captures and its successor."""
import hashlib
import json
import shutil
from pathlib import Path
from PIL import Image

research = Path(__file__).resolve().parent
raw = research / "poki-live/part-two-sixth-door-raw"
temporary = Path("/tmp/poki-part-two-sixth-door-raw")
read = lambda p: json.loads(p.read_text())

def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

tags = ["poki2-sixth5-left-cover", "poki2-sixth5-fourth-follow",
        "poki2-sixth5-four-trigger", "poki2-sixth5-final-right-cover",
        "poki2-sixth5-map-replay", "poki2-sixth-replay-settle"]
captures = {tag: read(temporary / (tag + ".json")) for tag in tags}
assert all(x["actionError"] is None for x in captures.values())
four = captures["poki2-sixth5-four-trigger"]
final = captures["poki2-sixth5-final-right-cover"]
assert four["state"] == "fourth-wait"
assert four["records"][-1]["player"]["y"] == 294
assert final["records"][0]["player"] == four["records"][-1]["player"]
assert not any("retry" in r["input"] for r in final["records"] if "input" in r)
assert final["records"][-1]["player"] is None
assert final["records"][-1]["door"] is None
assert final["records"][-1]["progress"] == [False] * 5
independent = captures["poki2-sixth5-map-replay"]
stable = next(im for im in independent["images"] if im["state"] == "map-independent-stable")
assert all(r.get("input", []) == [] and r.get("player") is None
           for r in independent["records"] if r["frame"] <= stable["frame"])
seventh = captures["poki2-sixth-replay-settle"]
assert seventh["records"][-1]["player"] == {"x": 42, "y": 222, "w": 12, "h": 30}
assert seventh["records"][-1]["progress"] == [True, False, False, False, False]

solid = (36, 113, 126)
hole = Image.open(temporary / "poki2-sixth5-four-trigger-24-frame-1100.png").convert("RGB")
assert hole.getpixel((804, 330)) != solid
assert hole.getpixel((780, 330)) == solid
last = Image.open(temporary / "poki2-sixth5-final-right-cover-16-frame-325.png").convert("RGB")
assert last.getpixel((72, 300)) != solid and last.getpixel((60, 300)) == solid
assert last.getpixel((108, 369)) == (200, 200, 200)
assert last.getpixel((300, 399)) == solid

manifest_path = research / "poki-part-two-sixth-source-manifest.json"
manifest = read(manifest_path)
old_files = dict(manifest["files"])
for name, digest in old_files.items():
    assert hashlib.sha256((raw / name).read_bytes()).hexdigest() == digest, name
for tag, record in captures.items():
    names = [tag + ".json", tag + "-action.js"] + [im["file"] for im in record["images"]]
    for name in names:
        digest = hashlib.sha256((temporary / name).read_bytes()).hexdigest()
        if (raw / name).exists():
            assert hashlib.sha256((raw / name).read_bytes()).hexdigest() == digest
        else:
            shutil.copy2(temporary / name, raw / name)
        manifest["files"][name] = digest
    if tag not in manifest["runs"]:
        manifest["runs"].append(tag)
manifest.update(source_passed=[f"2-6-{n}" for n in range(1, 6)],
                active="2-6-5", ready_for_1_to_1=False)
manifest["fifth_success_sequence"] = ["poki2-sixth5-four-trigger", "poki2-sixth5-final-right-cover"]
write(manifest_path, manifest)

source = {
    "id": "2-6-5", "name": "交替缺口、移位掩护和退开的出口",
    "source_url": "https://poki.com/zh/g/level-devil", "observed_at": "2026-11-25",
    "method": "Ordinary keyboard events and visible canvas pixels; map recovery used visible browser touch input.",
    "original_success_observed": True, "original_success_recording_complete": True,
    "single_capture_complete": False, "replica_rebuilt": False,
    "replica_browser_success": False, "ready_for_1_to_1": False,
    "source_captures": manifest["fifth_success_sequence"],
    "postcondition": "The first capture resets fifth and survives its first four corridors; the next continues without R and exits. A separate no-input map observation and subsequent seventh entry confirm success.",
    "independent_map_capture": "poki2-sixth5-map-replay",
    "successor": "2-7-1", "successor_capture": "poki2-sixth-replay-settle",
    "geometry": {
        "coordinate_system": "960x540 visible pixels; shake must be normalized",
        "spawn_visible": [474, 78, 12, 30],
        "door_outer_initial": [174, 360, 36, 36],
        "door_grey_initial": [180, 366, 27, 30],
        "door_grey_final": [108, 366, 24, 30],
        "initial_walls": [[0, 0, 138, 540], [822, 0, 138, 540]],
        "initial_bands": [[138, y, 684, 36] for y in [36, 108, 180, 252, 324, 396]],
        "holes": [[138, 108, 36, 36], [786, 180, 36, 36],
                  [138, 252, 36, 36], [786, 324, 36, 36]],
        "retained_covers": [[426, 36, 108, 36], [462, 108, 108, 36],
                            [390, 180, 108, 36], [318, 180, 108, 36],
                            [318, 252, 108, 36], [516, 324, 144, 36]],
        "cleared_left_wall_region": [66, 288, 72, 108]
    },
    "observations": [
        "Movement starts ceiling retraction and a pot tracks player horizontal position.",
        "A small first-corridor move followed by waiting survives beneath the central108px cover.",
        "The next hole alternates left, right, left, right across the four upper floors.",
        "Second cover is shifted right to462..570, though the selected near-center position remains safe.",
        "Third cover initially retains390..498, then moves left to318..426. Remaining at480 dies; waiting near360 survives.",
        "Fourth ceiling retracts completely, then a108px block grows at318..426. Moving only to378 fails to trigger it; advancing to486 and retreating to354 survives and opens the right hole.",
        "Final ceiling retracts, briefly leaves a small left segment, then grows a144px cover at516..660. Waiting near576 survives.",
        "The door retreats72px and the left wall recedes during the final hazard while the player is still near576; this is not confirmed as a proximity trigger.",
        "Running directly to the old door position and stopping dies. After the final tracking pot shatters, running left into the relocated door returns to the chapter map.",
        "The separately observed map leads to the seventh door's first stage."
    ],
    "original_solution": [
        "Move slightly right at the initial center, release and wait for the first pot and left hole.",
        "Descend left, run right to the second center and wait for the right hole.",
        "Descend right, run left to about360 and wait beneath the moving left cover.",
        "Descend left, advance to486 to trigger the fourth ceiling, then retreat to about354 and wait.",
        "Descend right, run left to about576, wait beneath the regrowing right cover, then run left into the relocated door."
    ],
    "timing_limit": "Recorded wall times depend on browser sampling; exact native rates, trajectories, trigger boundaries, shards and collision remain unverified.",
    "pending": "Rebuild fifth and verify browser main/counterexample/R/full-sixth chain, independent PNG comparisons and222-route regression. Supplement a single R-to-success fifth capture; continue seventh and the remaining mainline."
}
write(research / "poki-part-two-sixth-5-source.json", source)
exploration_path = research / "poki-part-two-sixth-5-exploration.json"
exploration = read(exploration_path)
exploration.update(status="source_cleared_continued_captures_replica_pending",
                   original_success_observed=True, single_capture_complete=False,
                   partial_survival_only=False, source_file="poki-part-two-sixth-5-source.json")
exploration["confirmed_observations"] = source["observations"]
exploration["hypotheses"] = []
exploration["successful_partial_captures"] += tags[:4]
exploration["temporary_failures"] += ["poki2-sixth5-third-cover", "poki2-sixth5-exit-probe",
    "poki2-sixth5-static-four", "poki2-sixth5-final-cover"]
exploration["current_original"] = {
    "task_space": 4, "page": "p1", "id": "2-6-2",
    "state": "Second-stage replay is covered by a visible advertisement. A45s normal wait did not restore the page; gameplay must remain visible before further source input."
}
exploration["replay_diagnostics"] = {
    "visibility": "Later replay attempts were not guarded against ad occlusion; they cannot independently establish native timing or reliable input behavior.",
    "last_visible_page": "/tmp/poki2-current-ad-visible.png",
    "ad_wait": "Visible normal ad completion timed out after45000ms.",
    "popup": "Accidental ad popup p6 was agent-owned and closed.",
    "capture_guard": "/tmp/poki2-run-capture.mjs now rejects a visible ad before source capture.",
    "map_recovery": "Ordinary CDP touchStart/touchEnd on the visible chapter arrow worked where mouse events did not. No storage or engine state was used."
}
exploration["next"] = source["pending"]
exploration["quality"] = {
    "first_round": "Repeating central cover fails on third; direct final-door running and stopping fail.",
    "comparison": "Left refuge succeeds on third and fourth; final right refuge succeeds. Fourth stationary378 is untriggered and must not count as a trap-survival test.",
    "revision": "Trigger fourth before retreating, wait at final right cover, and follow the relocated door after the pot shatters.",
    "second_round": "A reset-to-fourth capture and uninterrupted continued final exit return to the map; independent no-input map and seventh entry confirm completion. Single-capture and replica evidence remain pending."
}
write(exploration_path, exploration)
checkpoint_path = research / "poki-part-two-sixth-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint.update(source_passed=manifest["source_passed"], replica_pending=["2-6-5"],
                  phase="fifth-source-frozen-build-and-single-replay-pending")
checkpoint["current_original"].update(exploration["current_original"])
for name in ["visible_player", "visible_spawn", "visible_door_grey"]:
    checkpoint["current_original"].pop(name, None)
checkpoint["quality"]["source_fifth"] = exploration["quality"]
checkpoint["remaining"] = source["pending"] + " Exact1:1, native dynamics, HUD, map faces/counts and phones remain unverified."
write(checkpoint_path, checkpoint)
audit_path = research / "poki-live-observations.json"
audit = read(audit_path)
audit["active_audit"] = {"id": "2-6-5", "status": exploration["status"],
                         "evidence": "poki-part-two-sixth-5-source.json"}
write(audit_path, audit)
wiki = research.parents[2] / "code-wiki"
heading = "### 2026-11-25 · 第六门第五关原作通关"
note = ("第五关通过连续两段原作采集通关，并独立确认地图和第七门第一关。"
        "第三、四层使用左侧掩护，最后一层使用右侧再生掩护；出口与左墙在最后机关期间退开。"
        "单段完整来源、本地第五关重建及验证待完成；精确1:1未通过。")
link = "[第五关原作证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-5-source.json)"
for path in wiki.glob("*.md"):
    text = path.read_text()
    if heading not in text:
        path.write_text(text.rstrip() + "\n\n" + heading + "\n\n" + note + " " + link + "\n")
assert len(list(wiki.glob("*.md"))) == 6
assert all(manifest["files"][k] == v for k, v in old_files.items())
print(json.dumps({"source_fifth_cleared": True, "single_capture_complete": False,
                  "frozen_files": len(manifest["files"]), "old_files_unchanged": len(old_files),
                  "replica_pending": ["2-6-5"], "wiki_pages": 6}, ensure_ascii=False))
