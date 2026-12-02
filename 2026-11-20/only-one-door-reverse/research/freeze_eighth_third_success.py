import hashlib
import json
import shutil
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parent
TEMP=Path("/tmp/poki-eighth-raw")
DEST=ROOT/"poki-live/part-two-eighth-door-raw"
TAGS=["poki2-eighth3-middle-return","poki2-eighth4-independent-entry",
      "poki2-eighth3-descending-buttons","poki2-eighth3-last-jump"]
route,successor=[json.loads((TEMP/(t+".json")).read_text()) for t in TAGS[:2]]
assert not route["actionError"] and not successor["actionError"]
assert any(r.get("progress")==[True,True,True,True,False] for r in route["records"])
assert successor["records"][0]["progress"]==[True,True,True,True,False]
images={q["state"]:Image.open(TEMP/q["file"]).convert("RGB") for q in route["images"]}
solid=(40,75,140)
assert images["initial"].getpixel((840,384))==solid
assert images["floor-button-0"].getpixel((840,384))!=solid
assert images["frame-288"].getpixel((588,384))==solid
assert images["final-button-removed"].getpixel((588,384))!=solid
manifest=[]
DEST.mkdir(parents=True,exist_ok=True)
for tag in TAGS:
    data=json.loads((TEMP/(tag+".json")).read_text())
    for source in [TEMP/(tag+".json"),TEMP/(tag+"-action.js")]+[TEMP/q["file"] for q in data["images"]]:
        target=DEST/source.name;shutil.copy2(source,target)
        manifest.append({"file":str(target.relative_to(ROOT)),"sha256":hashlib.sha256(target.read_bytes()).hexdigest()})
evidence={"id":"2-8-3","source_passed":True,"replica_passed":False,
          "ready_for_1_to_1":False,"single_capture_complete":True,
          "method":"Continuous ordinary keyboard from R, floor-pixel comparisons and independent four-box successor.",
          "continuous_route":TAGS[0]+".json","successor":TAGS[1]+".json",
          "observed":["Seven floor contacts vanish in right-to-left order as automatic bounce reduces.",
                      "After the last contact, a low moving object and a new central contact at588 appear.",
                      "Direct left and jump attempts die; immediate right return reaches the new contact.",
                      "After central contact disappears, left return passes through the door.",
                      "Four-box successor is a narrow shaft with rows of short dashed platforms."],
          "files":manifest}
(ROOT/"poki-part-two-eighth-3-source.json").write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+"\n")
path=ROOT/"poki-part-two-eighth-checkpoint.json";c=json.loads(path.read_text())
c.update(active="2-8-4",phase="third-source-passed-fourth-visible",source_passed=["2-8-1","2-8-2","2-8-3"])
c["current_original"]["state"]="Fourth room, four boxes, shaft246..714, dashed one-way-looking rows and central lower door."
path.write_text(json.dumps(c,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"source_passes":3,"retained_files":len(manifest),"exact":False}))
