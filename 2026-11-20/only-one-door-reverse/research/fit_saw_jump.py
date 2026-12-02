"""Fit source jump shape against horizontal travel; sampling FPS is not physics time."""
import json
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parent
source = json.loads((root / "poki-live/eleventh-door-raw/poki11-3-continuous-top-route.json").read_text())
frames = [f for f in source["records"] if 94 <= f["frame"] <= 106]
dx = np.array([f["player"]["x"] - 430 for f in frames])
ys = np.array([f["player"]["y"] for f in frames])
quadratic, linear, constant = np.polyfit(dx, ys, 2)
speed = 400
result = {
    "method": "Least squares y(x) from visible player bounds; independent of elapsed sampler milliseconds.",
    "source": "poki-live/eleventh-door-raw/poki11-3-continuous-top-route.json",
    "frames": [94, 106], "fit": dict(quadratic=quadratic, linear=linear, constant=constant),
    "reconstructed_with_run_speed": speed,
    "candidate_jump_speed": -linear * speed,
    "candidate_gravity": quadratic * 2 * speed ** 2,
    "visible_peak_y": float(constant - linear ** 2 / (4 * quadratic)),
    "fall_terminal_candidate": {
        "source": "poki-live/eleventh-door-raw/poki11-5-upper-to-lower-transfer.json",
        "frames": [292, 299], "visible_dy_per_sample": 15,
        "source_running_dx_per_sample_about": 6, "fall_run_ratio": 2.5,
        "reconstructed_max_fall_with_run_speed_400": 1000,
        "caveat": "Ratio of visible per-frame steps; occasional skipped/repeated frames excluded. Original velocity is not read."
    },
    "caveat": "Pixel bounds include running squash and frame lag; fitted values are reconstruction candidates, not original constants.",
    "rmse_pixels": float(np.sqrt(np.mean((np.polyval([quadratic, linear, constant], dx) - ys) ** 2)))
}
(root / "poki-saws-jump-fit.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
