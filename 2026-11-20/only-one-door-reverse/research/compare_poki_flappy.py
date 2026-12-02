"""Compare the current initial terrain and source visible masks; no game internals."""
import json
from pathlib import Path
import numpy as np
from PIL import Image

research = Path(__file__).resolve().parent
local = research.parents[1] / "only-one-door-replica/tests"
raw = research / "poki-live/twelfth-door-raw"
sources = [
    "poki12-1-hold-only-restarted-final.png",
    "poki12-2-ready-final.png",
    "poki12-3-initial-restart-final.png",
    "poki12-4-initial-restart-final.png",
    "poki12-4-swapped-door-return-final.png",
]
results = []
for stage, name in enumerate(sources, 1):
    src = np.array(Image.open(raw / name).convert("RGB"))
    dst = np.array(Image.open(local / f"1-12-{stage}-flappy-start.png").convert("RGB"))
    assert src.shape == dst.shape == (540, 960, 3)
    mask = np.ones(src.shape[:2], dtype=bool)
    mask[:72] = False
    source_brown = np.all(src == [98, 76, 64], axis=2)
    local_brown = np.all(dst == [98, 76, 64], axis=2)
    mismatch = mask & (source_brown != local_brown)
    y, x = np.where(mismatch)
    overlay = src.copy()
    overlay[mismatch] = [255, 0, 180]
    file = f"poki-flappy-1-12-{stage}-terrain-difference.png"
    Image.fromarray(overlay).save(research / file)
    results.append(dict(id=f"1-12-{stage}", source=name, local=f"1-12-{stage}-flappy-start.png",
        compared_pixels=int(mask.sum()), differing_brown_pixels=int(mismatch.sum()),
        mismatch_bounds=None if len(x) == 0 else [int(x.min()), int(y.min()), int(x.max()), int(y.max())],
        overlay=file))
out = dict(method="Exact brown masks of current browser and source initial terrain below HUD; no moving-entity exclusions.",
    results=results, caveat="This is a terrain comparison, not a whole-game fidelity score or collision check.")
(research / "poki-flappy-terrain-comparison.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))
