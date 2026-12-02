"""Compare two local reconstructions against visible source squeeze progress."""
import json
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parent
path = root / "poki-live/twelfth-door-raw/poki12-3-squeezed-return-route.json"
records = json.loads(path.read_text())["records"]
samples = [r for r in records if r.get("player") and r["state"] == "right-door-flight"
           and 153 <= r["frame"] <= 433 and r.get("regions") and all(r["regions"])]
# Five horizontal pixels per early sample sets a reference timestep under the
# independently fitted local run speed. It is not a measured source clock.
dt = 5 / (400 * 5 / 6)
ts = np.array([(r["frame"] - 153) * dt for r in samples])
x = np.array([r["player"]["x"] - 42 for r in samples])
top = np.array([r["regions"][0]["y"] + r["regions"][0]["h"] - 1 for r in samples])
bottom = np.array([r["regions"][1]["y"] for r in samples])
candidates = []
for name, delay, squeeze in [("immediate-slow-half-squeeze", 0, 16),
                            ("delayed-slow-measured-squeeze", 0.4, 32)]:
    predicted_x = []
    for t in ts:
        ticks = np.arange(dt / 2, t, dt)
        rates = np.maximum(0.32, 1 - 0.32 * np.maximum(0, ticks - delay))
        predicted_x.append(float(np.sum(rates) * (400 * 5 / 6) * dt))
    candidates.append(dict(name=name, slowdown_delay=delay, squeeze_speed=squeeze,
        horizontal_rmse=float(np.sqrt(np.mean((np.array(predicted_x) - x) ** 2))),
        top_band_rmse=float(np.sqrt(np.mean((84 + squeeze * ts - top) ** 2))),
        bottom_band_rmse=float(np.sqrt(np.mean((455 - squeeze * ts - bottom) ** 2)))))
out = dict(source=str(path.relative_to(root)), sample_count=len(samples),
    method="Visible horizontal position and brown spike-band edges by rendered sample; timestep normalized by early 5-pixel displacement.",
    candidates=candidates, selected="delayed-slow-measured-squeeze",
    caveat="Sampler sometimes stalls. Delay, rates, caps and timestep are reconstruction choices, not verified source constants.")
(root / "poki-flappy-squeeze-comparison.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))
