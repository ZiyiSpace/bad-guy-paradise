"""Save the observed next-door entry without claiming a passage or implementation."""
import json
import shutil
from pathlib import Path

base = Path(__file__).resolve().parent
raw = base / "poki-live/part-two-fifth-door-raw"
raw.mkdir(exist_ok=True)
for path in Path("/tmp/poki-part-two-next-door-raw").glob("poki2-next-door-entry*"):
    shutil.copyfile(path, raw / path.name)
run = json.loads((raw / "poki2-next-door-entry.json").read_text())
assert run["actionError"] is None
assert run["records"][-1]["player"] == {"x": 330, "y": 402, "w": 12, "h": 30}
assert run["records"][-1]["progress"] == [True, False, False, False, False]
active = {
    "id": "2-5-1", "name": "下层单块与右侧锯齿竖廊",
    "source_url": "https://poki.com/zh/g/level-devil", "observed_at": "2026-11-25",
    "method": "Ordinary Space input from the map after completing the fourth door; visible canvas pixels only.",
    "original_success_observed": False, "replica_rebuilt": False, "replica_browser_success": False,
    "ready_for_1_to_1": False, "initial_spawn": [330, 402, 12, 30],
    "initial_block": [318, 432, 36, 36], "initial_door_candidate": [246, 72, 36, 36],
    "reference_colors": {"background": "#c7d98e", "solid": "#308176"},
    "initial_room_observation": "Lower chamber y360..540, upper chamber y0..108, right zigzag passage x534..678 with three spiked horizontal ends; large spiked horizontal obstacle near606,450. Dynamic behavior unobserved.",
    "stable_image": "poki-live/part-two-fifth-door-raw/poki2-next-door-entry-6-stable-initial.png",
    "latest_source": "poki-live/part-two-fifth-door-raw/poki2-next-door-entry.json",
    "evidence": ["poki-live/part-two-fifth-door-raw/" + p.name for p in sorted(raw.iterdir())
                 if p.name.startswith("poki2-next-door-entry")],
    "remaining": "实玩第五门首关和全部后续主线；之后补Balls首关、16-1连续来源、动态参数、地图脸/真实总数、HUD和手机。"
}
(base / "poki-part-two-fifth-door-checkpoint.json").write_text(
    json.dumps(active, ensure_ascii=False, indent=2) + "\n")
for name, key in [("poki-part-two-fourth-door-checkpoint.json", "active_entry"),
                  ("poki-second-door-continuation-checkpoint.json", "next_source_entry"),
                  ("poki-live-observations.json", "active_audit")]:
    path = base / name
    data = json.loads(path.read_text())
    data[key] = active
    if name == "poki-second-door-continuation-checkpoint.json":
        data["remaining"][0] = active["remaining"]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"active": active["id"], "evidence_files": len(active["evidence"]),
                  "source_success": False, "replica_success": False}))
