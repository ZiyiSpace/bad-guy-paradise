"""Compare body speeds using only previously measured rendered guide pixels."""
import json
from pathlib import Path
import numpy as np

root = Path(__file__).parent
# Unoccluded bodies across three independently captured frames. These are
# visible glyph X positions, not engine bodies, and may vary by a few pixels.
paths = {
    "fastest": [(781, 329), (781.1, 365), (781.2, 406), (781.5, 514), (782, 689)],
    "next": [(781, 266), (781.1, 294), (781.2, 321), (781.5, 406), (782, 536)],
    "normal": [(781, 202), (781.1, 220), (781.5, 294), (782, 386)],
    "slow": [(781, 154), (781.1, 165), (781.2, 177), (781.3, 188), (781.4, 200)],
    "higher_jump": [(781, 170), (781.1, 184), (781.2, 197), (781.3, 211)],
}
fits = {}
for name, points in paths.items():
    t, x = np.array(points).T
    matrix = np.column_stack([t - 781, np.ones(len(t))])
    speed, origin = np.linalg.lstsq(matrix, x, rcond=None)[0]
    predicted = matrix @ [speed, origin]
    fits[name] = {
        "points": points,
        "speed": float(speed),
        "x_at_781": float(origin),
        "max_residual_px": float(np.max(np.abs(predicted - x))),
    }

# At the same instant six separate fragments are present. The two 180px/s
# candidates have the same X but very different Y, requiring a second motion
# difference beyond horizontal delay alone.
at_781_1 = [
    {"x": 165, "y": 50, "speed_candidate": 108},
    {"x": 184, "y": 17, "speed_candidate": 135},
    {"x": 220, "y": 71, "speed_candidate": 180},
    {"x": 220, "y": 116, "speed_candidate": 180},
    {"x": 294, "y": 86, "speed_candidate": 270},
    {"x": 365, "y": 116, "speed_candidate": 360},
]
for actor in at_781_1:
    actor["predicted_x"] = 78 + actor["speed_candidate"] * .8
    actor["residual_px"] = actor["x"] - actor["predicted_x"]

# The original equal-speed/delayed-input alternative predicts equal slopes
# after each body starts moving. Fit it to the exact same three upper paths.
names = ["fastest", "next", "normal"]
common = np.mean([fits[name]["speed"] for name in names])
equal_speed_errors = {}
for name in names:
    t, x = np.array(paths[name]).T
    intercept = np.mean(x - common * (t - 781))
    errors = x - (common * (t - 781) + intercept)
    equal_speed_errors[name] = float(np.max(np.abs(errors)))

report = {
    "scope": "Rendered guide pixels only; no native source state/input inspection.",
    "fits": fits,
    "candidate_profiles": at_781_1,
    "comparison": {
        "equal_speed_with_different_start_times": {
            "best_common_speed": float(common),
            "max_residual_px": equal_speed_errors,
            "conclusion": "The leading three bodies require different slopes, rather than different start times of identical movement.",
        },
        "different_speed_candidates": "108/135/180/180/270/360 predict all six X positions at781.1 within3px using common starting78 and onset780.3.",
    },
    "remaining": [
        "Entry overlap explains missing visible components, but exact initial count/spawn is not native verified.",
        "Distinct vertical trajectories could arise from per-body jump/gravity or different jump delays; guide frames do not establish the native input rule.",
        "Physics candidates need current runtime and native source validation, including collisions, death and completion.",
    ],
}
assert max(abs(actor["residual_px"]) for actor in at_781_1) < 3
assert max(fit["max_residual_px"] for fit in fits.values()) < 4
assert max(equal_speed_errors.values()) > 40
path = root / "poki-tenth-fourth-physics-fit.json"
path.write_text(json.dumps(report, indent=2))
print(path)
print(json.dumps({"fits": fits, "comparison": report["comparison"]}, indent=2))
