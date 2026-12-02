"""Preserve unsuccessful ordinary-input probes without treating particles as wins."""
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
temp = Path("/tmp/poki-part-two-raw")
raw = research / "poki-live/part-two-shapes-raw"
evidence = []
for tag in ("poki4-stage5-down-probe", "poki4-stage5-rush-probe"):
    data = json.loads((temp / (tag + ".json")).read_text())
    assert data["actionError"] is None
    data["images"] = [x for x in data["images"] if not x["state"].startswith("frame-")]
    data["verification"] = {
        "original_success_observed": False,
        "method": "Normal keyboard inputs and visible canvas only.",
        "basis": "No completed map/successor; expanding animation followed by visible upward return toward the original spawn.",
        "limit": "Five HUD marks identify entry into stage5. Particles and state='outcome' are not success/death classifications.",
    }
    (raw / (tag + ".json")).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    shutil.copyfile(temp / (tag + "-action.js"), raw / (tag + "-action.js"))
    evidence.extend(["poki-live/part-two-shapes-raw/" + tag + ".json",
                     "poki-live/part-two-shapes-raw/" + tag + "-action.js"])
    for image in data["images"]:
        shutil.copyfile(temp / image["file"], raw / image["file"])
        evidence.append("poki-live/part-two-shapes-raw/" + image["file"])

probes = {
    "normal_down_input": "ArrowDown held250ms at795/402: visible height stays30. Advancing triggers expanding animation and upward return; no map.",
    "shorter_waits": "Retained500ms settling on second shelf; other350ms waits shortened80/150ms. Reached face-run at14.3s but same expanding/return response.",
    "next_hypothesis": "After the response, top block appears again and the pit still looks filled. Check a second continuous delivery without R; not yet verified as persistent world state, teleportation or a solution.",
}
for name, field in [
    ("poki-part-two-shapes-live-observations.json", "active_source_observations"),
    ("poki-part-two-source-third-fourth-checkpoint.json", "active_source_stage"),
    ("poki-second-door-continuation-checkpoint.json", "next_source_entry"),
    ("poki-live-observations.json", "active_audit"),
]:
    path = research / name
    data = json.loads(path.read_text())
    active = data[field]
    active["latest_source"] = "poki4-stage5-rush-probe.json"
    active["probes_down_and_rush"] = probes
    active["evidence"] = list(dict.fromkeys(active.get("evidence", []) + evidence))
    active["original_success_observed"] = False
    active["remaining"] = (
        "门前方形机关触发扩散动画并回到上方，没有过门回图；ArrowDown未改变高度，缩短等待也未通过。"
        "下一步在同一连续记录中不按R再运第二块，检查填坑状态和门前方块作用；其机制仍为假设。"
        "左侧竖列圆齿持续向右移动，不能在操作间长时间停留。")
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"frozen_files": len(evidence), "stage5_success": False, "probes": probes}, ensure_ascii=False))
