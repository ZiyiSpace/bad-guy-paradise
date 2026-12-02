"""Retain successful partial survival observations without marking fifth cleared."""
import hashlib
import json
import shutil
from pathlib import Path
from PIL import Image

research = Path(__file__).resolve().parent
raw = research / "poki-live/part-two-sixth-door-raw"
temporary = Path("/tmp/poki-part-two-sixth-door-raw")
read = lambda p: json.loads(p.read_text())

def write(p, value):
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2)+"\n")

manifest_path = research / "poki-part-two-sixth-source-manifest.json"
manifest = read(manifest_path)
for filename, digest in manifest["files"].items():
    assert hashlib.sha256((raw / filename).read_bytes()).hexdigest() == digest, filename
old = dict(manifest["files"])
tags = ["poki2-sixth5-center-cover", "poki2-sixth5-second-cover"]
for tag, y in zip(tags, [78,150]):
    result = read(temporary / f"{tag}.json")
    assert not result["actionError"]
    actor = next(r["player"] for r in reversed(result["records"]) if r.get("player"))
    assert actor["y"] == y and actor["w"] <= 24 and actor["h"] == 30, actor
    for filename in [f"{tag}.json", f"{tag}-action.js"] + [r["file"] for r in result["images"]]:
        data = (temporary / filename).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if (raw / filename).exists():
            assert hashlib.sha256((raw / filename).read_bytes()).hexdigest() == digest
        else:
            shutil.copy2(temporary / filename, raw / filename)
        manifest["files"][filename] = digest
assert all(manifest["files"][k] == v for k,v in old.items())
solid = (36,113,126)
a = Image.open(raw / "poki2-sixth5-center-cover-12-final.png").convert("RGB")
b = Image.open(raw / "poki2-sixth5-second-cover-17-final.png").convert("RGB")
assert a.getpixel((150,120)) != solid and a.getpixel((180,120)) == solid
assert b.getpixel((804,198)) != solid and b.getpixel((780,198)) == solid
manifest["fifth_partial_sources"] = tags
write(manifest_path, manifest)
path = research / "poki-part-two-sixth-5-exploration.json"
exploration = {
    "id": "2-6-5", "status": "partial_source_second_corridor_survival",
    "source_url": "https://poki.com/zh/g/level-devil",
    "method": "Ordinary keyboard events and visible canvas pixels only.",
    "original_success_observed": False, "single_capture_complete": False,
    "replica_rebuilt": False, "ready_for_1_to_1": False,
    "geometry": {"spawn_visible": [474,78,12,30], "door_grey": [180,366,27,30],
        "side_walls": [[0,0,138,540],[822,0,138,540]],
        "initial_bands": [[138,y,684,36] for y in [36,108,180,252,324,396]],
        "first_hole": [138,108,36,36], "second_hole": [786,180,36,36],
        "first_central_cover": [426,36,108,36]},
    "confirmed_observations": [
        "Initial no-input fifth terrain is static.",
        "First movement retracts the upper strip inward, leaving its central108px segment.",
        "A visible pot follows horizontal player position; sustained movement, stopping near the side, late reversal and the tested late jump fail outside central cover.",
        "A small movement within the central cover and6.5s waiting survives; the first floor then has a left36px hole.",
        "Walking left into that hole and running right toward the center while descending reaches the second corridor.",
        "The second center survives another6.5s waiting; its floor has a right36px hole.",
        "Connected pots beside a same-color wall are excluded by whole-component object scans; use a visible column when needed.",
        "Fixed-y gap scans during camera shake can report an entire floor missing; stable PNGs confirm actual bounded holes."
    ],
    "hypotheses": [
        "The central ceiling intercepts a tracking pot while a separate side pot opens the next hole.",
        "Remaining floors may alternate side holes and repeat the central-cover sequence; still requires original play."
    ],
    "successful_partial_captures": tags, "partial_survival_only": True,
    "temporary_failures": ["poki2-sixth5-left-probe","poki2-sixth5-retreat-first",
        "poki2-sixth5-moving-probe","poki2-sixth5-jump-pot","poki2-sixth5-jump-column","poki2-sixth5-late-juke"],
    "invalid_jump_probe": "jump-pot never dispatched jump because the wall-connected pot was not detected; jump-column did dispatch and failed.",
    "current_original": {"task_space":4,"page":"p1","player_visible":[489,150,12,30],
        "state":"Second central cover stable, right hole open; no reset needed to continue partial play."},
    "next": "Finish remaining original floors and door; then record a complete R-to-success capture and independent successor before rebuilding fifth.",
    "quality": {"first_round":"Stopping, sustained motion, late reversal and an actually dispatched jump fail against tracking.",
        "comparison":"Central-cover hypothesis succeeds where leaving its protection fails.",
        "second_round":"Separate continued capture reaches second corridor, survives in its center and independently shows the opposite-side hole. Fifth full clear remains unverified."}}
write(path, exploration)
checkpoint_path = research / "poki-part-two-sixth-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint.update(phase="fifth-source-second-cover-observed", fifth_exploration=path.name)
checkpoint["current_original"].update(id="2-6-5", visible_spawn=[474,78,12,30],
    visible_player=[489,150,12,30], state=exploration["current_original"]["state"])
write(checkpoint_path, checkpoint)
audit_path = research / "poki-live-observations.json"
audit = read(audit_path)
audit["active_audit"] = {"id":"2-6-5","status":exploration["status"],"evidence":path.name}
write(audit_path, audit)
wiki = research.parents[2] / "code-wiki"
assert len(list(wiki.glob("*.md"))) == 6
heading = "### 2026-11-25 · 第六落物门第五关实玩探索"
note = "第五关已实玩到第二层中央掩护：等待后左右交替缺口分别出现在138..174和786..822；站在中央可存活。后续层、整关通关及第五关重建仍待验证。"
link = "[第五关原作探索](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-5-exploration.json)"
for file in wiki.glob("*.md"):
    text = file.read_text()
    if heading not in text:
        file.write_text(text.rstrip()+"\n\n"+heading+"\n\n"+note+" "+link+"\n")
print(json.dumps({"frozen_files":len(manifest["files"]),"new_partial_files":len(manifest["files"])-len(old),
                  "source_fifth_clear":False,"replica_fifth_rebuilt":False,"wiki_pages":6}))
