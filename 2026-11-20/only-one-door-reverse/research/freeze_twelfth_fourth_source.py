from pathlib import Path
import hashlib
import json
import shutil

research = Path(__file__).resolve().parent
raw = Path("/tmp/poki-twelfth4-raw")
target = research / "poki-live/twelfth-fourth"
target.mkdir(parents=True, exist_ok=True)
for source in sorted(raw.iterdir()):
    if source.is_file():
        shutil.copy2(source, target / source.name)
for name in ["poki-twelfth4-source.mjs", "poki2-native-capture.mjs"]:
    shutil.copy2(Path("/tmp") / name, target / name)
fifth = research / "poki-live/twelfth-fifth"
fifth.mkdir(parents=True, exist_ok=True)
for source, name in [
    ("/tmp/poki-twelfth5-native-entry.png", "initial-native.png"),
    ("/tmp/poki-twelfth5-visible-entry.png", "initial-visible.png"),
]:
    shutil.copy2(source, fifth / name)
hashes = {
    path.name: hashlib.sha256(path.read_bytes()).hexdigest()
    for path in sorted(target.iterdir()) if path.is_file() and path.name != "SHA256.json"
}
(target / "SHA256.json").write_text(json.dumps(hashes, indent=2) + "\n")
success = json.loads((target / "poki2-twelfth4-native-return-dive-r13.json").read_text())
milestones = [
    {key: image[key] for key in ["state", "frame", "file"]}
    for image in success["images"] if not image["state"].startswith("frame-")
]
record = {
    "id": "2-12-4",
    "source_passed": True,
    "single_capture_passage": True,
    "ready_for_1_to_1": False,
    "replica_reconstructed": False,
    "verified_at": "2026-11-26",
    "method": "Original normal map selection and ordinary mouse/keyboard inputs; visible canvas pixels and native screenshots. No game Skip, engine state or storage access.",
    "geometry": {
        "spawn": [42, 186],
        "roof": [0, 0, 960, 36],
        "islands": [[0, 216, 66, 36], [174, 216, 36, 36], [318, 216, 36, 36],
                    [462, 216, 36, 36], [606, 216, 36, 36],
                    [750, 216, 36, 36], [894, 216, 66, 36]],
        "door": {"initial": "hidden", "revealed_from_left": [0, 180],
                 "settled": [30, 180, 36, 36]},
        "buttons": [
            {"island": 1, "face": "top", "center": [192, 210], "function": "first; reveals right-side button"},
            {"island": 2, "face": "right", "center": [360, 234], "function": "reveals fake left button and later underside button; delayed left projectile appears"},
            {"island": 3, "face": "left", "center": [456, 234], "function": "optional trap; dramatically slows horizontal and vertical movement"},
            {"island": 4, "face": "bottom", "center": [624, 258], "function": "next required button; reveals fifth right-side button"},
            {"island": 5, "face": "right", "center": [792, 234], "function": "reveals left-side exit"},
        ],
    },
    "observed": [
        "The third button is a decoy: it remains visibly raised when the fourth and fifth are pressed and the door appears.",
        "Pressing the decoy slows both horizontal movement and sustained thrust; native R8/R9/R10 corroborate DOM R7. Reset restores normal control.",
        "A purple projectile emerges from the left, moves toward the player and changes its vertical path. Staying above or below on a straight return is intercepted.",
        "Successful R13: first top, second right, bypass third below, fourth underside, fifth right, climb high on right, fly left, dive when the projectile approaches, climb near left gap and enter left door.",
        "The left door slides right from the left boundary to about x30; grey inner region settles x36..63/y186..216.",
    ],
    "recording": "poki-live/twelfth-fourth/poki2-twelfth4-native-return-dive-r13.json",
    "milestones": milestones,
    "postcondition": "R13 records the character inside the open left door and the mouth transition. A subsequent independent native screenshot shows fifth-room geometry and five filled HUD boxes.",
    "raw_label_correction": "R13 terminal actor-lost is false for passage: the script checked HUD during the mouth transition and then fell through its loss check. Preserve the raw labels; native fifth entry independently establishes passage.",
    "successor_native": "poki-live/twelfth-fifth/initial-native.png",
    "successor_visible": "poki-live/twelfth-fifth/initial-visible.png",
    "failure_recordings": [
        "poki2-twelfth4-dom-full-r7.json",
        "poki2-twelfth4-native-full-r8.json",
        "poki2-twelfth4-native-low-r9.json",
        "poki2-twelfth4-native-dodge-r10.json",
        "poki2-twelfth4-native-bypass-r11.json",
        "poki2-twelfth4-native-high-return-r12.json",
    ],
    "first_round": "Separate button probes and native/DOM comparison expose the optional slowdown trap.",
    "alternative_comparison": "Press-all versus bypass-third; straight and fixed-high return fail, whereas a timed dive passes.",
    "second_round": "Current native R13 door animation plus independently observed fifth entry.",
    "pending": "Local reconstruction and browser/native checks; exact delays, slowdown ratio, homing speed/turn/collision, door timing, actor/HUD/phone remain unverified.",
}
(research / "poki-part-two-twelfth-fourth-source.json").write_text(json.dumps(record, indent=2) + "\n")
entry = {
    "id": "2-12-5", "source_passed": False, "ready_for_1_to_1": False,
    "state": "Alive at fifth entry; five filled HUD boxes. No fifth-room play attempted.",
    "native": "poki-live/twelfth-fifth/initial-native.png",
    "visible": "poki-live/twelfth-fifth/initial-visible.png",
    "geometry_estimates": {
        "spawn": [42, 402], "left_wall": [0, 0, 30, 540],
        "right_wall": [930, 0, 30, 540], "spawn_ledge": [0, 432, 66, 36],
        "middle_left": [0, 252, 462, 72], "middle_right": [498, 252, 462, 72],
        "middle_gap": [462, 498], "top_saw_centers": [192, 264, 336, 408, 480, 552, 624, 696, 768],
        "top_saw_y": 18, "top_saw_radius_estimate": 36, "door": "hidden",
    },
}
(research / "poki-part-two-twelfth-fifth-entry.json").write_text(json.dumps(entry, indent=2) + "\n")
checkpoint_file = research / "poki-part-two-twelfth-checkpoint.json"
checkpoint = json.loads(checkpoint_file.read_text())
checkpoint.update({
    "active": "2-12-4", "phase": "fourth-source-verified-local-pending",
    "task_space": 13, "source_page": "p1", "local_page": None,
    "source_state": "Alive at fifth source entry; fourth native R13 passed with independent fifth HUD/geometry.",
    "latest_source_evidence": "poki-part-two-twelfth-fourth-source.json",
    "next": "Implement and verify local fourth against the frozen original, then normally play fifth and continue all remaining mainline.",
})
if "2-12-4" not in checkpoint["source_passed"]:
    checkpoint["source_passed"].append("2-12-4")
checkpoint_file.write_text(json.dumps(checkpoint, indent=2) + "\n")
print(json.dumps({"source_passed": True, "copied_files": len(hashes), "local_pending": True,
                  "successor": "2-12-5", "task_space": 13}))
