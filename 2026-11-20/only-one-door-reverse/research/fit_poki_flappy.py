"""Fit visible first-flight y(x); no source engine or wall-clock constants."""
import json
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parent
path = root / "poki-live/twelfth-door-raw/poki12-1-hold-probe.json"
records = json.loads(path.read_text())["records"]
sample = [r["player"] for r in records if r.get("player")
          and 104 <= r["player"]["x"] <= 174 and r["player"]["w"] < 28]
x = np.array([p["x"] for p in sample], dtype=float)
y = np.array([p["y"] for p in sample], dtype=float)
a, b, c = np.polyfit(x, y, 2)
vertex_x = -b / (2 * a)
vertex_y = a * vertex_x ** 2 + b * vertex_x + c
run = 400 * 5 / 6
gravity = 2 * a * run ** 2
height = 331 - vertex_y
continuous_jump = float(np.sqrt(2 * gravity * height))
selected_jump = continuous_jump + gravity / 120
result = {
    "source": str(path.relative_to(root)),
    "method": "Quadratic fit of visible y(x), independent of slowed sampler wall clock.",
    "samples": sample,
    "quadratic": [float(a), float(b), float(c)],
    "rmse_visible_y": float(np.sqrt(np.mean((a * x ** 2 + b * x + c - y) ** 2))),
    "visible_apex": {"x": float(vertex_x), "y": float(vertex_y)},
    "inferred_bird_run_vs_normal": "5/6; original constants not read or verified",
    "candidate_local_physics": {
        "runSpeed": run, "gravity": float(gravity),
        "continuousJump": continuous_jump, "jumpSpeedAt60Hz": selected_jump,
        "maxFall": 2200
    },
    "scope": "One initial held-jump arc, black sprite pixels; not collision or all flap phases.",
    "exact_source_constants_verified": False,
    "local_validation_pending": True
}
(root / "poki-flappy-jump-fit.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
