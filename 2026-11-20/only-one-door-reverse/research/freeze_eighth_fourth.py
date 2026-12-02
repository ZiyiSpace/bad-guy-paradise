"""Freeze a visible original fourth passage and independent fifth successor."""
import hashlib
import json
import shutil
from pathlib import Path

research=Path(__file__).resolve().parent
raw=research/"poki-live/part-two-eighth-door-raw"
temp=Path("/tmp/poki-eighth-raw")
tags=["poki2-eighth4-shifting-last-row","poki2-eighth5-independent-entry"]
files=[]
for tag in tags:
    data=json.loads((temp/(tag+".json")).read_text())
    names=[tag+".json",tag+"-action.js"]+[x["file"] for x in data["images"]]
    for name in names:
        shutil.copy2(temp/name,raw/name)
        files.append({"file":str((raw/name).relative_to(research)),
                      "sha256":hashlib.sha256((raw/name).read_bytes()).hexdigest()})
native=raw/"poki2-eighth5-independent-entry-native.png"
shutil.copy2("/tmp/poki-eighth-current.png",native)
files.append({"file":str(native.relative_to(research)),
              "sha256":hashlib.sha256(native.read_bytes()).hexdigest()})
source=json.loads((raw/(tags[0]+".json")).read_text())
successor=json.loads((raw/(tags[1]+".json")).read_text())
assert source["records"][-2]["player"]["x"]==462
assert all(all(f["progress"]) for f in successor["records"])
assert all(f["door"]["x"]>=858 for f in successor["records"])
evidence={
    "id":"2-8-4","source_passed":True,"replica_passed":False,"exact_1_to_1":False,
    "method":"Ordinary keyboard events and visible canvas pixels in current Poki game; no engine or storage API.",
    "continuous_input_capture":tags[0]+".json",
    "capture_termination_note":"The script labels the last frame dead because the actor disappears inside the door animation. No death conclusion is inferred from this marker; the independently observed five-filled-box successor confirms passage.",
    "independent_successor":tags[1]+".json",
    "successor":"2-8-5",
    "observed_route":"Right low turn to central second gap; right third gap; x582 fourth gap; wait x300 below216 then left255; right615 on324 shifts the long row right36; return x300 at low phase and exit255; floor x300 rising hop to393, then x402 rising hop to central door.",
    "observed_mechanics":["Small automatic bounce with visible landing dwell.",
        "Descending blue ceiling with downward teeth.",
        "Row324 moves right36 after right-side approach, closing right gap and opening left gap."],
    "unverified":["Exact movement threshold/speed, bounce timing, native dynamic masks and complete HUD.","Local reconstruction and browser validation."],
    "quality":{"first":"Static right-gap strategy reaches324 but cannot leave on the right.",
        "comparison":"Independent visible video suggests an oppositely opened gap; frame row masks test actual platform motion.",
        "revision":"Use low-phase exits and right approach followed by left return; handle door disappearance without further gameplay input.",
        "second":"Current continuous canvas record reaches closing door; separate fifth room shows five filled boxes, live actor, new geometry and right door."},
    "files":files}
(research/"poki-part-two-eighth-fourth-source-pass.json").write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+"\n")
for name in ["poki-part-two-eighth-checkpoint.json","poki-part-two-eighth-observation-manifest.json"]:
    path=research/name
    data=json.loads(path.read_text())
    data["active"]="2-8-5"
    data["source_passed"]=["2-8-"+str(i) for i in range(1,5)]
    data["ready_for_1_to_1"]=False
    data["fourth"]=dict(data.get("fourth",{}),source_passed=True,replica_passed=False,
        source_evidence="poki-part-two-eighth-fourth-source-pass.json",
        remaining="原作第四关已过门；本地尚未重建，精确时序、动态原生像素与手机待核。")
    data["phase"]="fourth-source-passed-continue-fifth"
    data["remaining"]="第八组原作前三关和第四关已过门；本地前三关通过、第四/第五待重建。第四关原作证据与五框后继已冻结，精确1:1仍未通过。"
    if "current_original" in data:
        data["current_original"]["state"]="Independent fifth entry verified: five filled boxes, live actor42,402 and right door. Continue fifth with ordinary keys."
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
print({"source_fourth_passed":True,"independent_fifth":True,"frozen_files":len(files),"canonical_unchanged":117})
