"""Compare current-browser pixels with frozen source frames, keeping timing gaps visible."""
import json
from pathlib import Path
import numpy as np
from PIL import Image

research = Path(__file__).resolve().parent
tests = research.parent.parent / "only-one-door-replica/tests"
raw = research / "poki-live/part-two-first-door-raw"
sources = [
    "poki2-1-1-initial-0-initial.png",
    "poki2-1-2-earlier-cycle-window-route-0-initial.png",
    "poki2-1-3-direct-run-negative-1-initial.png",
    "poki2-1-4-direct-run-probe-0-initial.png",
    "poki2-1-5-five-circles-rising-jumps-main-route-0-initial.png",
]
solid = np.array([114, 156, 34])
background = np.array([151, 229, 215])
results = []
for stage, name in enumerate(sources, 1):
    a = np.array(Image.open(raw / name).convert("RGB"))
    b = np.array(Image.open(tests / f"2-1-{stage}-balls-start.png").convert("RGB"))
    assert a.shape == b.shape == (540, 960, 3)
    # Static ground / ledges only: moving circle phase, entry animation and HUD
    # differ and must not be included in a terrain agreement claim.
    mask = np.zeros((540, 960), dtype=bool)
    if stage < 5:
        floor = 432 if stage == 3 else 396
        mask[floor+3:540, 66:714] = True
        mask[floor-6:floor-3, 96:120] = True
        mask[0:36 if stage == 3 else 72, 150:390] = True
    else:
        mask[180:216, :246] = True
        mask[180:216, 714:] = True
        mask[474:, :] = True
    sa = np.max(np.abs(a.astype(int)-solid),axis=2) <= 2
    sb = np.max(np.abs(b.astype(int)-solid),axis=2) <= 2
    union = int(np.count_nonzero((sa|sb)&mask))
    agreement = int(np.count_nonzero(sa&sb&mask)) / union
    counts = lambda im: {key:int(np.count_nonzero(np.all(im == rgb,axis=2)))
                        for key,rgb in [("background",background),("solid",solid)]}
    assert all(count > 1000 for count in counts(a).values())
    assert all(count > 1000 for count in counts(b).values())
    results.append({"id":f"2-1-{stage}", "source":name,
                    "local":f"2-1-{stage}-balls-start.png",
                    "static_ground_mask_iou":agreement,
                    "source_palette_pixels":counts(a),"local_palette_pixels":counts(b),
                    "full_frame_exact_match":bool(np.array_equal(a,b))})
    pair = np.concatenate([a,b],axis=1)
    Image.fromarray(pair).save(research / f"poki-balls-{stage}-source-local.png")
report = {"method":"Measured RGB and static ground/ledge mask comparison of actual current-browser PNGs.",
          "results":results,"ready_for_1_to_1":False,
          "limitations":["Circle phase, source retry/spawn animation and HUD are not synchronized.",
                         "First-stage follower is a playable approximation and is not promoted.",
                         "Motion functions, support collider shape, small-spike collider and pixel tooth pattern remain inferred."]}
(research / "poki-balls-pixel-comparison.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
