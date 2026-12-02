"""Check actual source artifacts and stage progression independently of controller labels."""
import json
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent
data = json.loads((root / "poki-scale-observations.json").read_text())
checked = 0
local_verified = 0
browser_path = root.parent.parent / "only-one-door-replica/tests/poki-scale-browser.json"
browser = json.loads(browser_path.read_text()) if browser_path.is_file() else {"results": []}
expected_buttons = [
    ["tall-button","short-button","giant-button"],
    ["grow-left","tiny-ceiling","grow-right","restore-middle"],
    ["narrow-top","wide-bottom","restore-top"],
    ["wide-first","wide-second"],
    ["small-entry","middle-top","left-top","right-top"],
]
for stage in data["stages"]:
    assert stage["original_solution_verified"]
    if stage["local_reconstruction_verified"]:
        local = next(r for r in browser["results"] if r["id"] == stage["id"])
        assert local["end"] == "won" and local["completed"]
        assert local["seen"] == expected_buttons[int(stage["id"].split("-")[-1])-1]
        local_verified += 1
    assert not stage["ready_for_1_to_1"]
    for relative in stage["evidence"]:
        path = root / relative
        assert path.is_file(), path
        checked += 1
        if path.suffix == ".png":
            with Image.open(path) as image:
                assert image.size == (960, 540), path
        if path.suffix == ".json":
            trace = json.loads(path.read_text())
            assert isinstance(trace.get("records"), list) and trace["records"], path
            for image in trace.get("images", []):
                assert (path.parent / image["file"]).is_file(), (path, image["file"])

entries = []
for stage in range(1, 6):
    path = root / f"poki-live/ninth-door-raw/poki9-{stage}-entry-final.png"
    with Image.open(path).convert("RGB") as image:
        filled = sum(max(image.getpixel((x, 18))) < 35 for x in [435, 457, 479, 502, 524])
        assert filled == stage, (stage, filled)
        entries.append({"stage": stage, "filled_progress_squares": filled})

next_path = root / "poki-live/tenth-door-raw/poki10-1-entry-final.png"
with Image.open(next_path).convert("RGB") as image:
    next_filled = sum(max(image.getpixel((x, 18))) < 35 for x in [435, 457, 479, 502, 524])
    assert next_filled == 1
    assert image.getpixel((600, 300)) != (203, 183, 128)

report = {
    "checked_evidence_links": checked,
    "entry_progress": entries,
    "next_door_progress": next_filled,
    "original_scale_stages_observed": 5,
    "local_scale_stages_verified": local_verified,
    "ready_for_1_to_1": False,
    "note": "Progress squares and changed next-door canvas confirm progression; they do not establish exact physics or 1:1 parity.",
}
(root / "poki-scale-source-audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(report, ensure_ascii=False))
