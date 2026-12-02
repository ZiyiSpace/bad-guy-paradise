"""Freeze the selected uninterrupted third-stage visible play and successor."""
import hashlib
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
temporary = Path("/tmp/poki-part-two-sixth-door-raw")
destination = research / "poki-live/part-two-sixth-door-raw"
manifest_path = research / "poki-part-two-sixth-source-manifest.json"
manifest = json.loads(manifest_path.read_text())
for name, digest in manifest["files"].items():
    assert hashlib.sha256((destination / name).read_bytes()).hexdigest() == digest
tags = ["poki2-sixth3-jump-rolling", "poki2-sixth3-successor-watch"]
captures = []
for tag in tags:
    result = json.loads((temporary / (tag + ".json")).read_text())
    assert not result["actionError"]
    assert result["records"][-1]["progress"] == [True, True, True, True, False]
    files = [tag + ".json", tag + "-action.js"] + [q["file"] for q in result["images"]]
    for name in files:
        shutil.copy2(temporary / name, destination / name)
        manifest["files"][name] = hashlib.sha256((destination / name).read_bytes()).hexdigest()
    captures.append(result)
main = captures[0]
states = [q["state"] for q in main["images"]]
assert all(q in states for q in ["first-gap", "second-gap", "third-gap", "fourth-gap", "roller-jump", "next-progress"])
records = main["records"]
last_reset = max(q["frame"] for q in records if "retry" in q.get("input", []))
assert not any("retry" in q.get("input", []) for q in records if q["frame"] > last_reset)
source = {
    "id": "2-6-3", "name": "四轮空缺，横移诱骗后跳过滚罐",
    "source_url": "https://poki.com/zh/g/level-devil", "observed_at": "2026-11-25",
    "method": "Only ordinary keyboard events and visible canvas pixels; no engine state or storage inspection.",
    "original_success_observed": True, "original_success_recording_complete": True,
    "single_capture_complete": True, "ready_for_1_to_1": False, "replica_rebuilt": True,
    "replica_browser_success": False, "replica_success_recording_complete": False,
    "observations": [
        "Initial floor spans x0..960 at y324..360, spawn visible bounds42,294,12,30, right door grey897,294,27,30.",
        "Four successive rows of falling pots shatter on the floor. First gap lies between x252 and432.",
        "Second row initially offers a right gap, but two pots at x360 and432 translate108px right during descent, relocating the gap to x324..468.",
        "Third row leaves the central-right gap; fourth row leaves the gap near x648..720.",
        "Fourth row's rightmost pot survives the landing and rolls left at floor height; waiting or walking into it kills.",
        "A jump and rightward movement over the rolling pot reaches the door; progress becomes four filled squares and the left-door fourth terrain is independently visible."
    ],
    "original_solution": [
        "Move from the left spawn into the first gap, stand around visible x366.",
        "Wait for the first row to shatter, then move slightly right to visible x399; let the second pair slide past overhead.",
        "After second-row shattering settles, move to visible x543 in the third gap.",
        "After third-row shattering settles, move to visible x654 in the fourth gap.",
        "When the surviving rolling pot approaches from the right, jump while running right and continue into the right door."
    ],
    "source_captures": tags, "successor": "2-6-4",
    "pending": "Native trigger boundary, fall acceleration, fragments, exact collisions, sprites, HUD and mobile require further comparison."
}
(research / "poki-part-two-sixth-3-source.json").write_text(json.dumps(source, ensure_ascii=False, indent=2) + "\n")
manifest.update(active="2-6-4", source_passed=["2-6-1", "2-6-2", "2-6-3"])
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"frozen_files": len(manifest["files"]), "source_passed": "2-6-3", "successor": "2-6-4"}))
