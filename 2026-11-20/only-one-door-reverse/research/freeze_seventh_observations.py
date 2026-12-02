"""Retain successful partial visible-input observations; never count them as passes."""
import hashlib
import json
import shutil
from collections import Counter
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
TEMP = Path("/tmp/poki-seventh-raw")
DEST = ROOT / "poki-live/part-two-seventh-door-raw"
TAGS = [
    ("poki2-seventh1-platform-probe", "observe", [213, 186]),
    ("poki2-seventh1-burst-retreat", "watch-burst", [204, 186]),
    ("poki2-seventh1-cleared-gap", "to-exit-wall", [771, 330]),
    ("poki2-seventh1-lower-button", "watch", [402, 330]),
]


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


manifest = []
DEST.mkdir(parents=True, exist_ok=True)
for tag, expected_state, expected_position in TAGS:
    source = TEMP / (tag + ".json")
    data = json.loads(source.read_text())
    last = data["records"][-1]
    actor = last.get("player")
    assert data["state"] == expected_state and data.get("actionError") is None
    assert actor and [actor["x"], actor["y"]] == expected_position
    assert last["progress"] == [True, False, False, False, False]
    files = [source, TEMP / (tag + "-action.js")]
    files += [TEMP / image["file"] for image in data["images"]]
    for file in files:
        assert file.is_file(), file
        target = DEST / file.name
        shutil.copy2(file, target)
        manifest.append({
            "file": str(target.relative_to(ROOT)),
            "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
            "kind": "successful_partial_observation",
            "source_passed": False,
        })

initial = next(image["file"] for image in json.loads(
    (DEST / "poki2-seventh1-platform-probe.json").read_text())["images"]
    if image["state"] == "initial")
image = Image.open(DEST / initial).convert("RGB")
palette = Counter(image.getdata()).most_common(2)
background, solid = palette[0][0], palette[1][0]
assert solid == (17, 87, 144) and background == (219, 195, 108)
pixels = image.load()
bands = []
previous = None
for y in range(108, 399, 3):
    runs = []
    x = 0
    while x < 960:
        if pixels[x, y] != solid:
            x += 3
            continue
        start = x
        while x < 960 and pixels[x, y] == solid:
            x += 3
        runs.append([start, x - start])
    if runs != previous:
        bands.append({"y": y, "runs": runs})
        previous = runs

geometry = {
    "id": "2-7-1",
    "method": "Independent Pillow scan of retained visible 320-sampled PNG; no engine data.",
    "initial_image": str((DEST / initial).relative_to(ROOT)),
    "palette": {"background": background, "solid": solid},
    "terrain_bands": bands,
    "main_platforms": [
        [0, 252, 714, 36], [750, 252, 210, 36], [0, 360, 960, 36],
        [786, 288, 36, 33], [786, 327, 36, 33],
    ],
    "short_one_way_foothold": [177, 216, 66, 6],
    "spawn_visible": [42, 222, 12, 30],
    "door_grey": [897, 330, 27, 30],
    "observed": [
        "The dashed short platform supports the actor at y186.",
        "Approaching x595 then retreating to the short platform survives the upper volley.",
        "After a safe wait, all upper bullets disappear; this observation does not prove every firing rule.",
        "The actor descends through x714..750 to the lower corridor.",
        "Walking against the exit's lower wall blocks progress at visible x774.",
        "Jumping onto the lower button depresses it and releases three rightward projectiles, spaced 72px.",
    ],
    "unverified": [
        "Exact gun thresholds, finite firing count, and repeat behavior.",
        "Lower projectile contact with the exit wall and a complete successful route.",
        "Exact collision shapes, physical timing, native 960px drawing, HUD and phones.",
    ],
    "original_success_observed": False,
    "ready_for_1_to_1": False,
}
save(ROOT / "poki-part-two-seventh-geometry.json", geometry)
save(ROOT / "poki-part-two-seventh-observation-manifest.json", manifest)

checkpoint_path = ROOT / "poki-part-two-seventh-checkpoint.json"
checkpoint = json.loads(checkpoint_path.read_text())
checkpoint.update({
    "phase": "upper-finite-volley-and-lower-button-observed-exit-pending",
    "palette": {"background": list(background), "solid": list(solid)},
    "palette_note": "The earlier neutral-entry palette was not the steady visible color; retained files are unchanged.",
    "partial_observations": [tag + ".json" for tag, _, _ in TAGS],
    "geometry": "poki-part-two-seventh-geometry.json",
    "observation_manifest": "poki-part-two-seventh-observation-manifest.json",
})
checkpoint["current_original"]["state"] = (
    "First stage remains unpassed. Current browser is in its death/retry transition; "
    "the first full route reached the lower volley but turned right before clearing its first projectile."
)
checkpoint["remaining"] = (
    "Continue first-stage lower volley: delay the left-to-right turn until visible x705 "
    "or 380ms, inspect actual exit-wall change, prove one continuous source pass and successor, "
    "then rebuild and verify. Continue all remaining mainline stages and earlier pending exact checks."
)
save(checkpoint_path, checkpoint)
print(json.dumps({
    "retained_files": len(manifest),
    "positive_partial_captures": len(TAGS),
    "source_passes_added": 0,
    "palette": geometry["palette"],
    "ready_for_1_to_1": False,
}, ensure_ascii=False))
