"""Compare source airborne paths by position, avoiding unreliable wall-clock time."""
import json
from pathlib import Path
import numpy as np

research = Path(__file__).resolve().parent
source = research / "poki-live/seventh-door-raw/poki7-observation-1795516097903.json"
records = json.loads(source.read_text())
fits = []
for start, end in [(11, 15), (21, 26)]:
    tags = [f"poki7-1-run-{n}" for n in range(start, end + 1)]
    points = []
    for r in records:
        if r["tag"] in tags:
            assert len(r["players"]) == 1
            player = r["players"][0]
            # The airborne drawing is ~24 pixels high, separate from the collider.
            points.append([player["x"], player["y"] + 24])
    assert len(points) == len(tags)
    x, y = zip(*points)
    coefficients = np.polyfit(x, y, 2)
    peak_x = -coefficients[1] / (2 * coefficients[0])
    residual = max(abs(np.polyval(coefficients, px) - py) for px, py in points)
    fits.append({
        "tags": tags, "points": points, "quadratic_coefficients": coefficients.tolist(),
        "rendered_apex": [peak_x, float(np.polyval(coefficients, peak_x))],
        "maximum_pixel_residual": float(residual),
        "gravity_if_run_speed_is_360": float(2 * coefficients[0] * 360**2),
    })
assert all(0.023 < fit["quadratic_coefficients"][0] < 0.029 for fit in fits)
output = {
    "method": "Least-squares parabola of visible airborne foot Y against player X. Second spring is a separate check.",
    "source": str(source.relative_to(research)),
    "comparison": {
        "previous_physics": {"run_speed": 400, "gravity": 3200, "curvature_g_over_2v2": 0.01},
        "current_spring_door_physics": {"run_speed": 360, "gravity": 7000, "jump_speed": 800,
            "spring_power": 1440, "curvature_g_over_2v2": 7000 / (2 * 360**2)},
    },
    "fits": fits,
    "limits": "Relative curvature is source-measured. Absolute speed, game-time step, sprite collider, compression and trigger windows are not calibrated. This does not prove a separate spring gravity formula.",
}
(research / "poki-spring-flight-comparison.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
print("Both source spring flights contradict the earlier g/(2v²)=0.01 curvature; current door physics is closer, exact parity unverified.")
