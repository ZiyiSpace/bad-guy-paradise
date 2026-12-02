"""Preserve visible-input probes; none establishes fifth-room passage."""
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
raw = Path("/tmp/poki-twelfth5-raw")
destination = research / "poki-live/twelfth-fifth"
destination.mkdir(exist_ok=True)
for path in raw.glob("poki2-twelfth5-*"):
    if path.is_file():
        shutil.copy2(path, destination / path.name)
entry_path = research / "poki-part-two-twelfth-fifth-entry.json"
entry = json.loads(entry_path.read_text())
entry.update(
    state="Top floating button pressed; right upper-bar opening confirmed. Low return hits delayed wall hazards; fifth passage pending.",
    stable_entry="poki-live/twelfth-fifth/poki2-twelfth5-native-gap-r1-0-fifth-entry.png",
    observed=[
        "Scene scrolls upward as the player rises; the ledge, middle bar and saws shift down together on screen.",
        "First nine-saw row has two outer bypass lanes.",
        "A second row above has four left and four right saws, with a wide central opening.",
        "Continuing to climb at x108 reaches the upper left saws and dies.",
        "Approaching the upper central opening moves both upper saw groups inward; the opening closes and the outer lanes become clear.",
        "The upper purple silhouette is a button above a floating block, not an exit. Sustained thrust underneath is blocked.",
        "Landing on the floating block depresses the button and opens a right-side gap in the spiked upper bar.",
        "After pressing the button, delayed purple wall hazards appear at the floating-block height; R9 low rightward flight dies.",
        "R10 immediate sustained thrust reaches the chamber above the opened right bar and a live pause is visibly confirmed.",
        "The next bar opens on the left. R11 resumes and flies left along its underside, then dies near x500 as two fast purple shots cross from the left.",
        "The upper shot spans approximately world y -678..-651 and the lower -642..-615; successive frames show approximately405 horizontal speed.",
        "R12 improves actor sampling with visible black connected components, but the world -630 crossing still hits the lower shot.",
        "Black death particles can produce actor-sized boxes; loss labels do not alone prove passage."
    ],
    failed_recordings=[f"poki-live/twelfth-fifth/poki2-twelfth5-native-{name}.json"
                       for name in ["gap-r1", "left-r2", "left-r3", "upper-r4",
                                    "full-upper-r9", "second-button-r11", "under-block-r12"]],
    source_passed=False,
    ready_for_1_to_1=False,
)
entry["capture_notes"] = [
    "R7 ends over a narrow block with possible residual horizontal velocity; a later continuation began at death/spawn, not at that block.",
    "R8 is an invalid upper continuation and must not establish upper-room motion or passage.",
    "Pause clicks after a dead run do not confirm a saved live checkpoint.",
    "Optical camera estimates use the original middle bar, first/second saw rows and opened upper bar; they are not engine reads."
    , "A purple block appears only near the R11 death. Pre-impact frame80 shows no hanging block and two moving shots; do not assume a live ceiling trap."
]
entry["geometry_estimates"].update(
    second_saw_row_world_y=-234,
    second_saw_centers=[66, 138, 210, 282, 678, 750, 822, 894],
    second_row_gap=[318, 642],
    second_row_closed_centers=[228, 300, 372, 444, 516, 588, 660, 732],
    upper_button_block=[462, -432, 36, 36],
    upper_button_cap=[468, -447, 24, 15],
    upper_bar=[0, -576, 960, 36],
    upper_bar_after_button_right_edge=858,
    upper_bar_teeth=[30, -588, 900, 12],
    upper_roof=[0, -720, 960, 36],
    second_bar_left_opening=[30, 102],
    second_floating_button_block=[462, -828, 36, 36],
    upper_corridor_two_shot_bands=[[-678, -651], [-642, -615]],
    upper_corridor_floor_teeth_top=-588,
    estimated_camera_focus_y=255,
    estimated_camera_follow_rate=3.6,
    camera="Visible scene movement; world y estimates use the middle bar and saw row as markers.",
)
entry_path.write_text(json.dumps(entry, indent=2)+"\n")
print({"fifth_probe_files": len(list(destination.glob("poki2-twelfth5-*"))),
       "source_passed": False})
checkpoint_path = research / "poki-part-two-twelfth-checkpoint.json"
checkpoint = json.loads(checkpoint_path.read_text())
checkpoint.update(
    active="2-12-5", phase="fifth-upper-corridor-two-shots-pending",
    source_state="R12 dead in upper leftward corridor. First floating button and right gap established; fifth exit not reached.",
    next="Play upper two-shot corridor and remaining fifth tower, then reconstruct/verify local fifth and all remaining mainline.",
    geometry_room="2-12-5",
    latest_source_evidence="poki-part-two-twelfth-fifth-entry.json"
)
checkpoint_path.write_text(json.dumps(checkpoint, indent=2)+"\n")
