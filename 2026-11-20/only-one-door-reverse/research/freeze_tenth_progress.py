"""Freeze visible-only successful source traces; do not promote exactness."""
import hashlib
import json
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "poki-live/part-two-tenth-door-raw"
CONFIG = Path("/tmp/poki-tenth-freeze.json")
config = json.loads(CONFIG.read_text())
RAW.mkdir(parents=True, exist_ok=True)
files = []
for tag in config["tags"]:
    trace = Path("/tmp/poki-tenth-raw") / f"{tag}.json"
    data = json.loads(trace.read_text())
    assert not data.get("actionError"), tag
    sources = [trace, trace.with_name(f"{tag}-action.js")]
    sources += [trace.parent / item["file"] for item in data["images"]]
    for source in sources:
        target = RAW / source.name
        shutil.copy2(source, target)
        files.append({"file": str(target.relative_to(ROOT)),
                      "sha256": hashlib.sha256(target.read_bytes()).hexdigest()})
for path in config.get("provenance_files", []):
    source = Path(path)
    target = RAW / source.name
    shutil.copy2(source, target)
    files.append({"file": str(target.relative_to(ROOT)),
                  "sha256": hashlib.sha256(target.read_bytes()).hexdigest()})
suffix = "-" + config["evidence_suffix"] if config.get("evidence_suffix") else ""
native = RAW / f"poki2-tenth{config['stage']}{suffix}-independent-successor-native.png"
shutil.copy2("/tmp/poki-current-restored.png", native)
with Image.open(native) as image:
    size = image.size
    image.resize((960, 540), Image.Resampling.NEAREST).save(
        native.with_name(native.name.replace("-native", "-960")))
for target in [native, native.with_name(native.name.replace("-native", "-960"))]:
    files.append({"file": str(target.relative_to(ROOT)),
                  "sha256": hashlib.sha256(target.read_bytes()).hexdigest()})
record = {
    "id": f"2-10-{config['stage']}",
    "source_passed": True,
    "replica_passed": False,
    "ready_for_1_to_1": False,
    "recording_complete": config.get("recording_complete", False),
    "method": "Ordinary keyboard/mouse and visible canvas pixels only; independent successor PNG.",
    "observed": config["observed"],
    "route": config["route"],
    "successor": config["successor"],
    "native_size": size,
    "files": files,
    "limits": config["limits"],
}
out = ROOT / f"poki-part-two-tenth-{config['stage']}-source-pass.json"
if out.exists() and config.get("retain_previous_evidence"):
    previous = json.loads(out.read_text())
    combined = {item["file"]: item for item in previous.get("files", [])}
    combined.update({item["file"]: item for item in files})
    record["files"] = list(combined.values())
    record["previous_recording_complete"] = previous.get("recording_complete", False)
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
checkpoint_path = ROOT / "poki-part-two-tenth-checkpoint.json"
checkpoint = json.loads(checkpoint_path.read_text()) if checkpoint_path.exists() else {
    "source_passed": [], "replica_passed": [], "ready_for_1_to_1": False}
if record["id"] not in checkpoint["source_passed"]:
    checkpoint["source_passed"].append(record["id"])
checkpoint.update({
    "active": config["successor"],
    "phase": "tenth-source-play",
    "current_original": {"task_space": 11, "page": "p1",
                         "state": config["successor_observed"]},
    "latest_source_evidence": out.name,
    "pending": "Continue original tenth-room full captures and local rebuild; exact timing/collision, dynamic RGB, HUD and phone remain open.",
})
complete = []
segmented = []
for stage in range(1, 6):
    path = ROOT / f"poki-part-two-tenth-{stage}-source-pass.json"
    if path.exists():
        item = json.loads(path.read_text())
        (complete if item.get("recording_complete") else segmented).append(item["id"])
checkpoint.setdefault("verification", {}).update({
    "full_single_captures": complete, "segmented_captures": segmented,
    "exact_1_to_1_passed": False})
checkpoint_path.write_text(json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n")
assert all(hashlib.sha256((ROOT / f["file"]).read_bytes()).hexdigest() ==
           f["sha256"] for f in record["files"])
print(json.dumps({"record": str(out), "frozen_files": len(files),
                  "source_passed": checkpoint["source_passed"],
                  "successor": checkpoint["active"]}, ensure_ascii=False))
