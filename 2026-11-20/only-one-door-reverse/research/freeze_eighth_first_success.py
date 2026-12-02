"""Preserve original input and independently visible successor without rewriting detector."""
import hashlib
import json
import shutil
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
TEMP = Path("/tmp/poki-eighth-raw")
DEST = ROOT / "poki-live/part-two-eighth-door-raw"
TAGS = ["poki2-eighth1-pretrigger-bounce", "poki2-eighth2-independent-entry",
        "poki2-eighth1-neutral-released", "poki2-eighth1-direct-right",
        "poki2-eighth1-low-cross", "poki2-eighth1-jump-key-probe"]
route, successor = [json.loads((TEMP / (tag + ".json")).read_text()) for tag in TAGS[:2]]
assert not route["actionError"] and not successor["actionError"]
assert route["records"][0]["player"]["x"] == 78
assert any(r.get("player") and r["player"]["x"] >= 849 and r["player"]["y"] >= 315 for r in route["records"])
assert successor["records"][0]["progress"] == [True, True, False, False, False]
first = Image.open(TEMP / route["images"][0]["file"]).convert("RGB")
entry = Image.open(TEMP / successor["images"][0]["file"]).convert("RGB")
assert first.getpixel((480, 450)) == (40, 75, 140)
assert entry.getpixel((480, 450)) != (40, 75, 140)
assert entry.getpixel((435, 15)) == entry.getpixel((456, 15)) == (0, 0, 0)
manifest = []
DEST.mkdir(parents=True, exist_ok=True)
for tag in TAGS:
    data = json.loads((TEMP / (tag + ".json")).read_text())
    files = [TEMP / (tag + ".json"), TEMP / (tag + "-action.js")]
    files += [TEMP / q["file"] for q in data["images"]]
    for source in files:
        target = DEST / source.name
        shutil.copy2(source, target)
        manifest.append({"file": str(target.relative_to(ROOT)),
                         "sha256": hashlib.sha256(target.read_bytes()).hexdigest()})
evidence = {
    "id": "2-8-1", "source_passed": True, "replica_passed": False,
    "ready_for_1_to_1": False, "single_capture_complete": False,
    "method": "Ordinary keyboard, visible canvas trajectory and independent successor; no engine inspection.",
    "continuous_route": TAGS[0] + ".json", "successor": TAGS[1] + ".json",
    "capture_detector_note": "Raw detector calls entry animation dead. Retained unchanged. Separate two-box successor establishes passage.",
    "observed": [
        "With all jump keys released, repeated floor bounces reach y174 from y330.",
        "Holding jump leaves the observed y174..330 range unchanged.",
        "Straight approach dies at the first ceiling tip; early last crossing falls into expanding pit.",
        "Stop before the last trigger, move on the final descending frame, then rebound before the pit wave reaches the feet.",
        "Last head contact clamps actor top around183; pit width shrinks to0 and door animation begins.",
        "Independent successor has two progress boxes, central ceiling door and stepped ceiling."
    ], "files": manifest,
}
(ROOT / "poki-part-two-eighth-1-source.json").write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
checkpoint = {
    "active": "2-8-2", "phase": "first-source-passed-second-visible",
    "source_passed": ["2-8-1"], "replica_passed": [],
    "ready_for_1_to_1": False,
    "current_original": {"task_space": 4, "page": "p1", "url": "https://poki.com/zh/g/level-devil",
                         "state": "Second room, two progress boxes, ceiling door at462,36 and floor468."},
    "palette": {"background": [228, 171, 72], "solid": [40, 75, 140]},
    "remaining": "Continue original rooms, reconstruct source-passed eighth levels, local browser and negative/R/chain/pixel checks. Exact1:1 remains unverified."
}
(ROOT / "poki-part-two-eighth-checkpoint.json").write_text(json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"source_passes": 1, "retained_files": len(manifest), "exact": False}))
