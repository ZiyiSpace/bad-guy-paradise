"""Freeze current original fifth completion without claiming a local pass."""
import hashlib
import json
import shutil
from pathlib import Path

research=Path(__file__).resolve().parent
raw=research/"poki-live/part-two-eighth-door-raw"
temp=Path("/tmp/poki-eighth-raw")
tag="poki2-eighth5-earlier-third-long-cross"
data=json.loads((temp/(tag+".json")).read_text())
assert data["records"][246]["player"]["x"]==858
assert data["records"][246]["player"]["y"]==378
assert data["records"][-1]["door"] is None
assert all(x["state"]!="retry" for x in data["records"][30:])
files=[]
def keep(source,destination):
    shutil.copy2(source,destination)
    files.append({"file":str(destination.relative_to(research)),
                  "sha256":hashlib.sha256(destination.read_bytes()).hexdigest()})
for name in [tag+".json",tag+"-action.js"]+[x["file"] for x in data["images"]]:
    keep(temp/name,raw/name)
keep(Path("/tmp/poki-eighth-current.png"),raw/"poki2-eighth5-independent-map-successor-native.png")
for suffix in ["png","json"]:
    keep(Path("/tmp/poki-eighth5-video-sheet."+suffix),raw/("independent-poki-eighth5-video-sheet."+suffix))
evidence={
    "id":"2-8-5","source_passed":True,"replica_passed":False,"exact_1_to_1":False,
    "method":"Ordinary keyboard events and visible canvas pixels; current Poki original.",
    "continuous_input_capture":tag+".json",
    "independent_successor":"poki2-eighth5-independent-map-successor-native.png",
    "successor":"world-map-next-door-highlighted",
    "observed_route":"Six manual ceiling-limited jumps. First x120->126->210; second228->270->318; reverse to about315 and jump toward342, contact the shifted third block at348, then run continuously to516 over third and central pits; remaining552->594->642,660->702->750,768->810->right door.",
    "observed_mechanics":["Initial floor has six36-wide gaps.",
        "A seventh gap462..498 opens during the third traversal.",
        "Third ceiling block354..390 shifts left36, joining246..318.",
        "Manual high jump, idle does not automatically bounce in the measured2.2-second interval.",
        "The moving third block must be contacted before running across both third and central gaps."],
    "candidate_parameters":{"spawn":[42,402],"floor_y":432,
        "initial_gaps":[[138,174],[246,282],[354,390],[570,606],[678,714],[786,822]],
        "hidden_gap":[462,498],"ceiling_y":72,"ceiling_h":36,
        "ceiling_blocks":[[102,174],[246,318],[354,390],[462,498],[570,642],[678,750],[786,858]],
        "third_block_shift":[354,318],"door":[858,396,36,36],
        "run_speed":180,"jump_speed":1200,"gravity":1800,"max_fall":450},
    "uncertain":["Central ceiling pass-through and top-bound death seen in failed probes retained in/tmp; exact collision/trigger windows remain unverified.",
        "Local fourth/fifth reconstruction, native dynamic comparisons, complete HUD, phone."],
    "quality":{"first":"Direct traversal falls into first gap; six late jumps reveal shifted third ceiling and central opening.",
        "comparison":"Independent recording and earlier third start are compared against the same visible current room.",
        "revision":"Start third jump earlier, contact shifted block right edge, and continue over two gaps without landing at426.",
        "second":"Current single capture reaches right closing door; subsequent native canvas shows world map with next door highlighted."},
    "files":files}
(research/"poki-part-two-eighth-fifth-source-pass.json").write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+"\n")
for name in ["poki-part-two-eighth-checkpoint.json","poki-part-two-eighth-observation-manifest.json"]:
    path=research/name
    saved=json.loads(path.read_text())
    saved["active"]="2-8-local-4-5"
    saved["source_passed"]=["2-8-"+str(i) for i in range(1,6)]
    saved["ready_for_1_to_1"]=False
    saved["phase"]="all-five-source-passed-rebuild-last-two"
    saved["fifth"]={"source_passed":True,"replica_passed":False,
        "source_evidence":"poki-part-two-eighth-fifth-source-pass.json",
        "remaining":"本地待重建；精确触发时序、原生动态像素、HUD与手机待核。"}
    saved["remaining"]="第八组五关原作均已过门；第四连续输入加独立五框后继、第五连续输入加独立原生世界地图已冻结。本地前三关通过，第四/第五待重建。精确1:1仍未通过。"
    if "current_original" in saved:
        saved["current_original"]["state"]="World map after eighth fifth passage; next door highlighted with press space. Do not replay eighth originals unless a specific evidence gap requires it."
    path.write_text(json.dumps(saved,ensure_ascii=False,indent=2)+"\n")
print({"source_fifth_passed":True,"independent_world_map":True,"frozen_files":len(files),"local_pending":["2-8-4","2-8-5"]})
