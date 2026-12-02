"""Freeze the actual fifth-stage passage; retain the four registered builds."""
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "poki-live/part-two-fifth-door-raw"
TEMP = Path("/tmp/poki-part-two-fifth-door-raw")
MANIFEST = ROOT / "poki-part-two-grid-source-manifest.json"


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


manifest = read(MANIFEST)
for filename, expected in manifest["files"].items():
    assert digest(RAW / filename) == expected, filename
tags = [
    "poki2-fifth5-top-pusher",
    "poki2-fifth5-drop-continuation",
    "poki2-fifth5-map-confirmation",
]
runs = {tag: read(TEMP / (tag + ".json")) for tag in tags}
assert all(run["records"] and run["actionError"] is None for run in runs.values())
transport, drop, map_run = [runs[tag] for tag in tags]
assert transport["records"][-1]["player"] == {"x": 618, "y": 78, "w": 9, "h": 30}
assert drop["records"][0]["player"] == transport["records"][-1]["player"]
assert any(r["player"] and r["player"]["x"] == 612 and r["player"]["y"] >= 339
           for r in drop["records"])
assert drop["records"][-1]["door"] is None
assert drop["records"][-1]["progress"] == [False] * 5
assert map_run["records"][-1]["door"] is None
for tag, run in runs.items():
    names = [tag + ".json", tag + "-action.js"] + [image["file"] for image in run["images"]]
    for filename in names:
        source_path = TEMP / filename
        destination = RAW / filename
        if destination.exists():
            assert digest(destination) == digest(source_path), filename
        else:
            shutil.copyfile(source_path, destination)
        manifest["files"][filename] = digest(destination)
    if tag not in manifest["runs"]:
        manifest["runs"].append(tag)


def image(tag, state):
    matches = [x for x in runs[tag]["images"] if x["state"] == state]
    assert len(matches) == 1, (tag, state)
    return "poki-live/part-two-fifth-door-raw/" + matches[0]["file"]


source_path = ROOT / "poki-part-two-grid-5-source.json"
source = read(source_path)
source.update(
    name="升主块，借上方伴随块侧推，再撤块落门",
    method="Ordinary keyboard inputs and visible canvas measurements; two consecutive capture segments without a retry between them, followed by the visible completed-door map.",
    original_success_observed=True,
    original_success_recording_complete=True,
    uninterrupted_single_capture=False,
    original_success_capture_segments=[
        "poki-live/part-two-fifth-door-raw/" + tag + ".json" for tag in tags[:2]
    ],
    source_run="poki-live/part-two-fifth-door-raw/" + tags[0] + ".json",
    latest_source="poki-live/part-two-fifth-door-raw/" + tags[-1] + ".json",
    initial_image=image(tags[0], "initial"),
    success_image=image(tags[-1], "map-confirmed"),
    original_solution=[
        "ArrowUp: raise the controlled block from426,324 to426,108 (six36px cells).",
        "Release briefly: the companion grows at390,72, one cell above and left of the controlled block.",
        "ArrowRight: move the controlled block to606,108. The upper companion pushes the visible character to618,78.",
        "Release, then ArrowLeft for one committed cell: withdraw the controlled block to570,108.",
        "Release: the character falls at the door column and enters the606,360 door; a completed-door map follows.",
    ],
    observations=[
        *source["observations"][:5],
        "At the sixth upward cell (block426,108), a small companion appears centered408,90 and grows into the390,72,36x36 upper block.",
        "At the upper row the companion remains36px above and36px left of the controlled block. It supplies side contact that moves the character right; the primary block alone does not carry horizontally.",
        "Stopping at block606,108 leaves the character618,78 standing indefinitely; vertical withdrawal is not available through ArrowDown.",
        "Moving left one cell leaves the character in the door column. The recorded falling silhouette has x612,w21,h24, while the standing silhouette was x618,w9,h30.",
        "The door closes after the character's y reaches339 and the game returns to the purple map with the fifth door completed.",
        "A public mobile walkthrough supplied the upper-companion hypothesis; the route and success above were subsequently reproduced in the Poki original.",
    ],
    supplemental_hypothesis_source={
        "url": "https://www.bilibili.com/video/BV1H1GyzCEdz/",
        "title": "只有一道门：第二章第五关喜欢我给你的平移吗？一命通关攻略",
        "relevant_media_seconds": [87, 90, 91, 92, 94],
        "role": "Matching visible mechanic supplied a hypothesis; not counted as original passage evidence.",
    },
    replica_rebuilt=False,
    replica_browser_success=False,
    ready_for_1_to_1=False,
    source_passed_in_this_door=[f"2-5-{i}" for i in range(1, 6)],
    remaining="第五关原作两段连续实玩和过关地图已记录。重建主块控制、上方伴随块侧推和失去支撑后的落门；再核验本地主路、反例、R、五关连续与独立图像/运动对照，批量注册六Wiki。原作同一条完整采集路线的复验、精确动态、总数/HUD与手机仍待核验，之后继续全部后续主线。",
)
source["evidence"] += [
    "poki-live/part-two-fifth-door-raw/" + tag + extension
    for tag in tags for extension in (".json", "-action.js")
] + [
    image(tags[0], "top-row"), image(tags[0], "before-right"),
    image(tags[0], "door-column"), image(tags[1], "withdrawn-one-cell"),
    image(tags[1], "fall-result"), image(tags[-1], "map-confirmed"),
]
source["evidence"] = list(dict.fromkeys(source["evidence"]))
write(source_path, source)
write(ROOT / "poki-part-two-fifth-door-checkpoint.json", source)
checkpoint_path = ROOT / "poki-part-two-grid-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint.update(
    phase="rebuild-fifth-after-original-passage",
    source_passed=source["source_passed_in_this_door"],
    original_fifth_capture_segments=source["original_success_capture_segments"],
    original_fifth_map=source["success_image"],
    frozen_raw_sha256_checked=len(manifest["files"]),
    remaining=source["remaining"],
)
checkpoint["quality"]["source_fifth"] = {
    "first_round": "Controlled block moved without horizontal carriage; native held-key comparison reproduced the falling character.",
    "comparison": "Matched public walkthrough exposed the upper companion omitted by earlier low-height routes.",
    "second_round": "Poki original six-cell lift, side transport, single-cell withdrawal, visible falling door entry and completed-door map.",
}
write(checkpoint_path, checkpoint)
manifest.update(source_success=source["source_passed_in_this_door"], active="2-5-5",
                source_fifth_success="poki-part-two-grid-5-source.json")
write(MANIFEST, manifest)
for filename, expected in manifest["files"].items():
    assert digest(RAW / filename) == expected, filename
print(json.dumps({
    "source_passed_in_this_door": 5,
    "frozen_files": len(manifest["files"]),
    "replica_passed_in_this_door": 4,
    "original_fifth_single_capture": False,
    "ready_for_1_to_1": False,
}))
