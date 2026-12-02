"""Freeze the next Part II door entry without claiming a source passage."""
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
raw = research / "poki-live/part-two-fourth-door-raw"
raw.mkdir(exist_ok=True)
temporary = Path("/tmp/poki-part-two-fourth-door-raw")
tag = "poki4-nextdoor-entry"
data = json.loads((temporary / (tag + ".json")).read_text())
assert not data["actionError"]
last = data["records"][-1]
assert last["player"]["x"] == 186 and last["player"]["y"] == 330
assert last["door"]["x"] == 753
files = []
for name in [tag + ".json", tag + "-action.js"] + [x["file"] for x in data["images"]]:
    shutil.copyfile(temporary / name, raw / name)
    files.append("poki-live/part-two-fourth-door-raw/" + name)
entry = {
    "id": "2-4-1", "original_success_observed": False, "replica_rebuilt": False,
    "initial_spawn": [186, 330, 12, 30], "initial_door": [750, 324, 36, 36],
    "geometry": {"left_wall": [0, 0, 138, 540], "right_wall": [822, 0, 138, 540],
                 "floor": [138, 360, 684, 72], "clear_space_below_floor": [138, 432, 684, 108],
                 "measurement_resolution": 3},
    "colors": {"solid_rgb": [58, 105, 85], "background_rgb": [176, 214, 99]},
    "initial_description": "大顶空房间，地面为360..432厚带，下方仍为空间，左右墙138/822。",
    "latest_source": "poki-live/part-two-fourth-door-raw/poki4-nextdoor-entry.json",
    "stable_image": "poki-live/part-two-fourth-door-raw/poki4-nextdoor-entry-5-stable-entry.png",
    "evidence": files,
    "capture_note": "Entry capture inherited the preceding green terrain color, so use the PNG measurement and corrected RGB for subsequent scans. HUD color samples alone do not prove room passage.",
    "remaining": "实玩第四门首关及全部后续主线；替换旧模板并核本地主路、错路与R。之后补Balls首关、16-1完整片段、动态参数、地图脸/真实总数、HUD和手机。",
}
counts = {"canonical_source_and_local_routes": 94, "reference_implementations": 95,
          "actual_runtime_routes": 222, "additional_original_only_routes": 0}
(research / "poki-part-two-fourth-door-checkpoint.json").write_text(
    json.dumps({"counts": counts, "stages": [], "active_entry": entry},
               ensure_ascii=False, indent=2) + "\n")
for filename in ["poki-part-two-tunnels-checkpoint.json", "poki-second-door-continuation-checkpoint.json"]:
    path = research / filename
    checkpoint = json.loads(path.read_text())
    checkpoint["next_source_entry"] = entry
    if filename.startswith("poki-second"):
        checkpoint["remaining"][0] = entry["remaining"]
    path.write_text(json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n")
path = research / "poki-live-observations.json"
audit = json.loads(path.read_text())
audit["active_audit"] = entry
path.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"next": entry["id"], "source_files": len(files),
                  "counts_unchanged": counts, "solid_rgb": entry["colors"]["solid_rgb"]}, ensure_ascii=False))
