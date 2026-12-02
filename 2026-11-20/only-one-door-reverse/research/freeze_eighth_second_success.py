import hashlib
import json
import shutil
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
TEMP = Path("/tmp/poki-eighth-raw")
DEST = ROOT / "poki-live/part-two-eighth-door-raw"
TAGS = ["poki2-eighth2-lowest-tip", "poki2-eighth2-five-tips",
        "poki2-eighth2-left-ceiling", "poki2-eighth2-jump-key-probe",
        "poki2-eighth2-stepped-sequence", "poki2-eighth3-independent-idle"]
route = json.loads((TEMP / (TAGS[1] + ".json")).read_text())
successor = json.loads((TEMP / (TAGS[-1] + ".json")).read_text())
assert not route["actionError"] and not successor["actionError"]
assert any(r.get("progress") == [True, True, True, False, False] for r in route["records"])
assert successor["records"][0]["progress"] == [True, True, True, False, False]
images = {q["state"]: Image.open(TEMP / q["file"]).convert("RGB") for q in route["images"]}
solid = (40, 75, 140)
for n, x, y in [(1,192,333),(2,804,258),(3,336,189),(4,624,117)]:
    assert images["initial"].getpixel((x,y)) == solid
    assert images[f"tip-{n}-removed"].getpixel((x,y)) != solid
entry = Image.open(TEMP / successor["images"][0]["file"]).convert("RGB")
assert entry.getpixel((48,375)) == (200,200,200)
manifest=[]
DEST.mkdir(parents=True,exist_ok=True)
for tag in TAGS:
    data=json.loads((TEMP/(tag+".json")).read_text())
    for source in [TEMP/(tag+".json"),TEMP/(tag+"-action.js")]+[TEMP/q["file"] for q in data["images"]]:
        target=DEST/source.name
        shutil.copy2(source,target)
        manifest.append({"file":str(target.relative_to(ROOT)),"sha256":hashlib.sha256(target.read_bytes()).hexdigest()})
evidence={"id":"2-8-2","source_passed":True,"replica_passed":False,
          "ready_for_1_to_1":False,"single_capture_complete":False,
          "method":"Visible keyboard, independent PNG tip removals and three-box successor.",
          "recording_segments":TAGS[:2],"successor":TAGS[-1]+".json",
          "observed":["Initial automatic bounce rises only36 pixels.",
                      "Held jump does not change the initial bounce height.",
                      "Rightmost lowest ceiling tip increases bounce height; remaining tips follow left,right,left,right.",
                      "All five tips disappear after contact; increasing bounce reaches central ceiling door.",
                      "Three-box successor has descending roof teeth and seven raised floor buttons."],
          "detector_revision":"Earlier last-row sampling used blended edge pixels and falsely skipped left tip. Raw failure retained; current probe samples six pixels above tip bottom and requires proximity.",
          "files":manifest}
(ROOT/"poki-part-two-eighth-2-source.json").write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+"\n")
path=ROOT/"poki-part-two-eighth-checkpoint.json"
checkpoint=json.loads(path.read_text())
checkpoint.update(active="2-8-3",phase="second-source-passed-third-visible",source_passed=["2-8-1","2-8-2"])
checkpoint["current_original"]["state"]="Third room, three progress boxes, roof teeth and seven floor buttons; left door."
path.write_text(json.dumps(checkpoint,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"source_passes":2,"retained_files":len(manifest),"exact":False}))
