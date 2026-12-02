"""Register actual original passage; keep raw loss detector labels unchanged."""
import hashlib
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
target = research / "poki-live/twelfth-fifth"
raw = Path("/tmp/poki-twelfth5-raw")
for tag in ("poki2-twelfth5-native-maze-switch-r26",
            "poki2-twelfth5-native-maze-climb-r25",
            "poki2-twelfth5-native-upper-continuation-r23",
            "poki2-twelfth5-native-deep-wait-r17"):
    for path in raw.glob(tag+"*"):
        shutil.copy2(path, target / path.name)
for source, name in (
    ("/tmp/poki-maze-result.png", "fifth-success-map-native.png"),
    ("/tmp/poki2-twelfth5-play.js", "source-controller.js"),
    ("/tmp/poki2-native-capture.mjs", "source-capture.mjs"),
    ("/tmp/poki-twelfth5-source.mjs", "source-config.mjs"),
):
    shutil.copy2(source, target / name)
shutil.copy2("/tmp/poki2-twelfth5-play.js", research / "poki-twelfth-fifth-controller-current.js")
shutil.copy2("/tmp/poki2-native-capture.mjs", research / "poki-twelfth-fifth-capture-current.mjs")
shutil.copy2("/tmp/poki-twelfth5-source.mjs", research / "poki-twelfth-fifth-config-current.mjs")
success = json.loads((target / "poki2-twelfth5-native-maze-switch-r26.json").read_text())
assert success["actionError"] is None
assert any(i["state"] == "final-door-chamber" for i in success["images"])
entry_path = research / "poki-part-two-twelfth-fifth-entry.json"
entry = json.loads(entry_path.read_text())
entry.update(source_passed=True, ready_for_1_to_1=False,
             state="Uninterrupted native R26 reaches final door; separate native screenshot shows returned main map.")
entry["geometry_estimates"].update(
    middle_teeth_y=240,
    maze_side_walls=[426, 534],
    maze_baffles=[[426, -1080, 72, 36], [462, -1188, 72, 36],
                  [426, -1296, 72, 36], [462, -1404, 72, 36]],
    maze_entrance_gate=[498, -1080, 36, 36],
    second_maze_baffle_after_trigger=[462, -1296, 72, 36],
    final_chamber=[354, -1476, 180, 72],
    final_door=[390, -1440, 36, 36],
    camera_max_observed=1512,
    maze_chaser={"x": 480, "radius_estimate": 72, "vertical_speed_estimate": 90},
)
entry["observed"].extend([
    "Second floating button opens the central maze entrance at x498..534.",
    "A large saw rises behind the actor at fixed x480.",
    "The second maze baffle initially blocks the left lane, then shifts right after a brief rightward approach.",
    "R25 blindly alternating lanes is blocked by the shifted baffle and caught by the saw.",
    "R26 baits the baffle, returns to the left lane and flies past the two upper right baffles to the left door.",
    "Original camera stops at approximately1512 world-to-screen offset.",
    "R26 terminal actor-lost occurs at door contact. The independently captured native map establishes passage; it is not a gameplay death."
])
entry_path.write_text(json.dumps(entry, indent=2)+"\n")
record = {
    "id": "2-12-5", "source_passed": True, "single_capture_passage": True,
    "ready_for_1_to_1": False, "replica_reconstructed": False,
    "recording": "poki-live/twelfth-fifth/poki2-twelfth5-native-maze-switch-r26.json",
    "postcondition": "poki-live/twelfth-fifth/fifth-success-map-native.png",
    "method": "Ordinary trusted ArrowUp/direction input and visible canvas pixels; no source engine, storage, resource or Skip access.",
    "geometry": entry["geometry_estimates"],
    "milestones": [i for i in success["images"] if not i["state"].startswith("frame-")],
    "raw_label_correction": "Actor-lost at1278 follows contact with the visible grey door. A later independent native screenshot shows the main map.",
    "first_round": "Direct corridor flight hits two shots. Baiting then dropping below their lane permits crossing.",
    "comparison": "R25 alternating baffles fails; R26 observes the second baffle moving right, then returns left and passes.",
    "second_round": "Uninterrupted native R26 door contact and independently captured returned map.",
    "pending": "Local browser verification; exact timings/motion/collisions, all remaining mainline and prior fidelity/HUD/phone gaps."
}
(research / "poki-part-two-twelfth-fifth-source.json").write_text(json.dumps(record, indent=2)+"\n")
checkpoint_path = research / "poki-part-two-twelfth-checkpoint.json"
checkpoint = json.loads(checkpoint_path.read_text())
checkpoint.update(active="2-12-5", phase="fifth-source-passed-local-verification",
                  source_passed=[f"2-12-{i}" for i in range(1, 6)],
                  latest_source_evidence="poki-part-two-twelfth-fifth-source.json",
                  source_state="Original main map after fifth passage; next selected mainline door still to inspect.",
                  next="Verify current local fifth and five-room continuous route, then play next mainline door.")
checkpoint_path.write_text(json.dumps(checkpoint, indent=2)+"\n")
hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
          for p in target.iterdir() if p.is_file() and p.name != "SHA256.json"}
(target / "SHA256.json").write_text(json.dumps(hashes, indent=2)+"\n")
print({"source_passed": True, "single_capture_passage": True, "frozen_files": len(hashes)})
