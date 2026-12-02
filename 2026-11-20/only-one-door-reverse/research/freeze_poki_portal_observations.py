"""Freeze normal keyboard / visible canvas evidence from the eighth door."""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "poki-live/eighth-door-raw"
RAW.mkdir(parents=True, exist_ok=True)
copied = []
for file in sorted(Path("/tmp").glob("poki8-*.png")):
    dest = RAW / file.name
    shutil.copy2(file, dest)
    copied.append(str(dest.relative_to(ROOT)))
records = []
for file in sorted(Path("/tmp").glob("poki7-observation-*.json")):
    payload = json.loads(file.read_text())
    selected = [r for r in payload if str(r.get("tag", "")).startswith("poki8-")]
    if not selected:
        continue
    for record in selected:
        original = Path(record["file"])
        dest = RAW / original.name
        if not original.is_file():
            raise FileNotFoundError(original)
        if not dest.is_file():
            shutil.copy2(original, dest)
        record["file"] = str(dest)
    dest = RAW / (file.stem.replace("poki7-observation", "poki8-observation") + ".json")
    dest.write_text(json.dumps(selected, ensure_ascii=False, indent=2) + "\n")
    records.extend(selected)

cases = [
    {
        "id": "1-8-1",
        "spawn": [43, 223],
        "geometry": "walls x0..30 and930..960; ceiling y72 except left x30..210 extends to216; platforms x30..210,426..570,822..930 top252; spikes at y396 across pits210..426 and570..822",
        "portals": "entry192/234 to first center platform via air spawn around438/72; entry552/234 to air spawn around690/72; a new shaft606..642 removes spikes and exposes portal624/486",
        "solution": "Enter both upper portals. After the second air spawn steer left to x~618 and fall down the narrow shaft into624/486. It sends to the right platform. Enter door858/216.",
        "counterexample": "Keeping right after second spawn falls onto spikes before reaching right platform. Overshooting shaft x606 on its left also dies.",
        "success_evidence": ["poki8-1-original-win.png", "poki8-2-settled-spawn.png"],
        "gap": "Successful first controller reached right platform but threw in its result serializer; its detailed first-to-third trace was lost. Right-platform screenshot and subsequent door-enter/next-stage images are retained. Replaying full successful trace still needed."
    },
    {
        "id": "1-8-2",
        "spawn": [79, 79],
        "geometry": "ceiling72; platforms30..138,282..462,498..678 top108 height36; wall786..822 extends to360; right alcove822..930 floor324, shelf858..960 y216..252; door858/288",
        "portals": "first210/378 moves right after use, stops near506/378; first use -> spawn438/79 on second platform, second use ->654/79 on third; middle480/270 flees downward after approach; third695/378 moves forward to767/378 and sends870/187 onto right shelf",
        "solution": "Fall onto first portal. Wait on second platform until moving first portal reaches middle gap, follow its movement while dropping into it again. From third platform follow last portal's +72 shift. On right shelf step left past858, fall to324 and return right to door.",
        "counterexample": "Drop onto initial middle portal position: it flees downward faster than player and disappears below screen. Multiple grounded/late jump attempts cannot cross narrow gap under low ceiling.",
        "success_evidence": ["poki8-2-wait-controller.json", "poki8-2-third-controller.json", "poki8-2-original-win.png", "poki8-3-settled-spawn.png"],
        "gap": "Portal first motion speed and flee trigger/timing require fitting; wait threshold436 in observer is a successful control choice, not original game parameter."
    },
    {
        "id": "1-8-3",
        "spawn": [259, 367],
        "geometry": "lower floor30..462 y396..432; step462..498 y360..396; upper ledge30..462 y324..360 retracts end to426 on approach; upper room y252..324; fatal shaft534..606; middle shaft642..750 with ledge642..678 y108..144; right alcove822..930 floor396, shelf858..960 y288..324, door858/360",
        "portals": "lower156/378 -> air spawn in fatal left shaft~562/72; upper264/306 moves left to84/306; new pit138..174 cuts upper ledge; upper portal -> spawn656/79 on middle ledge; final695/378 shifts +36 to731/378 ->872/259 on right shelf",
        "solution": "Avoid lower portal. Run right, jump onto36-high step, release jump then jump left onto upper ledge. Follow shifted upper portal, jump late near x204 over newly opened138..174 gap, enter84/306. Step right off middle ledge and follow last portal's +36 shift. Drop off right shelf to left then enter door.",
        "counterexample": "Lower portal leads to shaft without a landing. Early jump from224 lands in upper pit and triggers lower portal. Holding jump across two steps does not produce second jump.",
        "success_evidence": ["poki8-3-route-controller.json", "poki8-3-last-controller.json", "poki8-3-original-win.png", "poki8-4-settled.png"],
        "gap": "Upper ledge shrink and pit-open exact trigger boundaries are reconstructed from screenshots, not calibrated."
    },
    {
        "id": "1-8-4",
        "spawn": [43, 223],
        "geometry": "initial corridor30..930 y180..252; main floor left edge retracts during portal sequence; after sixth it reaches462; final lower platform390..462 y432..468; lower portal354/414; door858/216",
        "portals": "single upper portal starts138/227, then advances by72 per use through210,282,354,426,498,570; successive air arrivals roughly43,115,187,259,331,403 at223; sixth falls onto lower pad; lower return portal sends~729/223",
        "solution": "Enter successive upper portals. Stop horizontal advance at sixth to fall onto lower pad. Jump left into354/414 and return to upper route, then go right to door.",
        "counterexample": "Continuous right across sixth has not yet been recorded to a final death; first blind trace was stopped during sixth transit and happened to land on pad.",
        "success_evidence": ["poki8-4-blind-controller.json", "poki8-4-sixth-transit-current.png", "poki8-4-lower-return-4.png", "poki8-4-return-arrival.png", "poki8-4-original-win.png", "poki8-5-spawn.png"],
        "gap": "Need full uninterrupted successful trace, true continuous-right death branch, and fit lower pad position/motion across earlier portal counts."
    },
    {
        "id": "1-8-5",
        "spawn": [43, 79],
        "geometry": "ceiling36; left wall0..66 y108..396; floating blocks390..426 and750..786 y72..108; right floor894..960 top180 with door894/144",
        "portals": "initial120/342,192/414,336/414,480/414,696/414,840/414; second192 sends405/43 to first block; right480 sends403/43 back to same block; left336 sends762/43 to second block; left696 sends player into final vertical840/414 path before exit; roaming upper portal changes positions across sequence",
        "solution": "Select second192 from start. First block: right480, then left336. Second block: left696. Release horizontal keys during invisible transit so high spawns remain over blocks; preserve final fall around834 into840/414, after which stage finishes and map returns.",
        "counterexample": "Observer missed high spawns and held left during portal animation, causing falls into roaming upper portal and death; this is observation/control failure, not evidence that correct order is wrong.",
        "success_evidence": ["poki8-5-second-controller.json", "poki8-5-right-controller.json", "poki8-5-left-controller.json", "poki8-5-full-controller.json", "poki8-5-final-portal-result.png"],
        "gap": "Final840 portal exit coordinates and wrong-order failure mechanics still need targeted recording; current full route records final descent and map completion but misses intermediate final warp."
    }
]
for case in cases:
    case["original_solution_observed"] = True
    case["ready_for_1_to_1"] = False
    for name in case["success_evidence"]:
        if not (RAW / name).is_file():
            raise FileNotFoundError(RAW / name)
result = {
    "url": "https://poki.com/zh/g/level-devil",
    "build": "1cadebb3-d6cc-49ba-872b-a78291c7b895",
    "date": "2026-11-24",
    "method": "normal keyboard input and visible canvas pixels; no game engine reads/modifications",
    "original_wins_observed": 5,
    "implementation_status": "not yet reconstructed",
    "cases": cases,
    "frozen_png_files": copied,
    "raw_frame_records": len(records),
    "current_browser_state": "completed eighth door; main map highlights ninth door; taskSpace6 p1",
    "observer_limitations": [
        "Control blur can clear game keyboard state. Resend desired arrow keydown; cached held state alone is insufficient.",
        "High spawns must be scanned from y35. Exclude left menu x<130 at y<75; right-side exclusion caused final high spawn loss.",
        "Images marked arrival can show teleport particles or transient pose; do not infer final destination from one frame.",
        "Screenshot call stalls are not elapsed game physics; use recorded pixel trajectory for fitting."
    ]
}
(ROOT / "poki-portal-observations.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"cases": len(cases), "copied_png": len(copied), "frame_records": len(records), "file": str(ROOT / "poki-portal-observations.json")}))
