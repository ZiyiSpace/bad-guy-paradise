import json
import numpy as np
from pathlib import Path

root = Path(__file__).parent
records = json.loads((root / 'poki-live/third-fourth/poki3-fourth-continuous-r13.json').read_text())['records']
result = {}
for side, cx in [('left', 264), ('right', 660)]:
    samples = []
    for row in records[30:155]:
        for star in row['visibleStars']['centers']:
            if abs(np.hypot(star['x'] - cx, star['y'] - 126) - 135) > 2:
                continue
            if (side == 'left' and star['x'] > 465) or (side == 'right' and star['x'] < 465):
                continue
            angle = np.arctan2(star['y'] - 126, star['x'] - cx)
            samples.append((angle + row['frame'] * .0244) % (2 * np.pi))
    samples = np.array(samples)
    grid = np.linspace(0, 2 * np.pi, 720, endpoint=False)
    distances = np.angle(np.exp(1j * (samples[:, None] - grid)))
    density = np.exp(-(distances / .04) ** 2).sum(axis=0)
    candidates = np.argsort(density)[::-1]
    peaks = []
    for i in candidates:
        angle = grid[i]
        if density[i] < density.max() * .2:
            break
        if all(abs(np.angle(np.exp(1j * (angle - p)))) > .3 for p in peaks):
            nearby = samples[np.abs(np.angle(np.exp(1j * (samples - angle)))) < .15]
            peaks.append(float(np.angle(np.mean(np.exp(1j * nearby))) % (2 * np.pi)))
    result[side] = {'phases': sorted(peaks), 'samples': len(samples), 'speed': -1.464}
path = root / 'poki-third-fourth-ring-fit.json'
path.write_text(json.dumps(result, indent=2))
print(json.dumps(result, indent=2))
