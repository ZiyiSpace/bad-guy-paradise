"""Register observed ninth passages, keeping exact reconstruction gaps explicit."""
import collections
import hashlib
import json
import re
import subprocess
from pathlib import Path

RESEARCH=Path(__file__).resolve().parent
ROOT=RESEARCH.parents[1]
REPLICA=ROOT/"only-one-door-replica"
TESTS=REPLICA/"tests"
WIKI=ROOT.parent/"code-wiki"
read=lambda p:json.loads(p.read_text())
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n")

ids=[f"2-9-{i}" for i in range(1,6)]
main=read(TESTS/"poki-part-two-stair-browser-current-main.json")
chain=read(TESTS/"poki-part-two-stair-browser-continuous.json")
alternatives=[]
for name in ["alternatives-left","alternatives-right","corrected-gaps"]:
    alternatives+=read(TESTS/f"poki-part-two-stair-browser-{name}.json")["results"]
comparison=read(TESTS/"poki-part-two-stair-comparison.json")
assert main["reconstruction_revision"]==chain["reconstruction_revision"]=="ninth-20261126-r6"
assert [r["stages"][0]["id"] for r in main["results"]]==ids
assert all(r["end"]=="won" for r in main["results"])
two=main["results"][1]["stages"][0]
assert all(any(f["phase"]==phase and f["player"]["groundId"]=="floor"
               and f["player"]["onGround"] and f["player"]["y"]==402
               for f in two["frames"]) for phase in [18,42])
c=chain["results"][0]
assert c["successor"]=="2-10-1" and [s["id"] for s in c["stages"]]==ids
assert all(s["end"]=="won" for s in c["stages"])
for r in main["results"]+alternatives:
    q=r["reset"]
    assert q["fromTestedRoom"] and q["before"]["time"]>0 and q["time"]==0
    assert q["player"]==q["spawn"] and not any(q["events"])
    assert q["platforms"]==q["sourcePlatforms"]
    assert q["hazards"]==q["sourceHazards"] and q["saws"]==q["sourceSaws"]
assert all(r["solid_mask_differences"]==0 for r in comparison["results"])
assert (TESTS/"poki-part-two-stair-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
runtime=json.loads(subprocess.check_output(["node","-e",
    "const a=require('./outputs/js/levels');console.log(JSON.stringify({refs:a.filter(l=>l.reference).length,total:a.length,levels:a.filter(l=>/^2-9-/.test(l.id))}));"],
    cwd=REPLICA,text=True))
pending=("第九组五关原作已过门，第三关原作仍为三段连续接续证据；"
         "五关本地浏览器主路、机关复位和五关连续后继均验证。"
         "十三项初始/机关蓝色地形掩码匹配，第二关原生PNG经最近邻缩放作几何对照；"
         "本地18宽角色、420起跳速度及墙体/圆锯/门/假台触发均为重建参数，"
         "失败窗口、精确碰撞和时序、原生动态全RGB、HUD、门与角色、地图、真实总数及手机待核；精确1:1未通过。")
evidence={
    "main":"poki-part-two-stair-browser-current-main.json",
    "initial_two":"poki-part-two-stair-browser-initial-two.json",
    "left_alternatives":"poki-part-two-stair-browser-alternatives-left.json",
    "right_alternatives":"poki-part-two-stair-browser-alternatives-right.json",
    "corrected_gaps":"poki-part-two-stair-browser-corrected-gaps.json",
    "continuous":"poki-part-two-stair-browser-continuous.json",
    "pixels":"poki-part-two-stair-comparison.json",
    "regression":"poki-part-two-stair-all-routes.log"}
catalog_path=ROOT/"only-one-door-reverse/outputs/levels.json"
catalog=read(catalog_path)
audit_path=RESEARCH/"poki-live-observations.json"
audit=read(audit_path)
local_outcomes=[{"id":r["stages"][0]["id"],"variant":r["variant"],
                 "end":r["end"],"cause":r["stages"][-1]["cause"]}
                for r in alternatives]
expected={"top-walk":"dead","second-shaft":"dead","second-shaft-right":"dead",
          "top-teeth":"dead","straight":"dead","early-final":"dead","bar-idle":"dead",
          "no-hurdle":"playing","left-upper":"playing","early-saw":"dead","held-jump":"playing"}
assert all(r["end"]==expected[r["variant"]] for r in local_outcomes)
hash_count=0
for level,name in zip(runtime["levels"],["first","second","third","fourth","fifth"]):
    path=RESEARCH/f"poki-part-two-ninth-{name}-source-pass.json"
    source=read(path)
    assert source["source_passed"] and source["original_success_observed"]
    for item in source["files"]:
        assert hashlib.sha256((RESEARCH/item["file"]).read_bytes()).hexdigest()==item["sha256"]
        hash_count+=1
    source.update(replica_passed=True,replica_rebuilt=True,replica_browser_success=True,
        replica_success_recording_complete=True,ready_for_1_to_1=False,exact_1_to_1=False,
        pending=pending,local_evidence={k:"../../only-one-door-replica/tests/"+v for k,v in evidence.items()},
        local_alternative_outcomes=[r for r in local_outcomes if r["id"]==level["id"]])
    source["quality"]["local_build"]={
        "first":"Initial runtime routes passed four rooms; third fell before the final door. Browser first-pass captured old cached modules and premature initial frames.",
        "comparison":"Frozen source long-gap positions locate the late edge takeoff; independent PNG masks expose missing lower shaft walls and an intermediate rather than settled hurdle screenshot.",
        "revision":"Preserve source collision uncertainty; reach the late edge by ordinary run input, add visible lower side walls, decode wall teeth, require current browser module revision, settle initial screenshots before driving and require both actual shaft-floor landings. Original frames183..191 show late saw emergence near the bridge and about twice actor speed; move its reconstructed trigger later and speed to360.",
        "second":"Current browser main wins and R resets, independent thirteen PNG masks, explicit alternative outcomes, five-room successor and222 local routes verified."}
    write(path,source)
    target=next(l for l in catalog["levels"] if l["id"]==level["id"])
    target.update(spec_status="poki_live_mechanic_and_solution",
        numbering_status="part_two_ninth_visible_progress_confirmed",door_theme=level["name"],
        source_version="Poki build "+audit["build_id"],
        layout={"coordinate_system":"960x540 visible pixels; local collision and timing reconstructed",
                "spawn":level["spawn"],"door":level["door"],"geometry":level["platforms"],
                "relative_description":level["name"],
                "reconstructed_entities":{k:level.get(k,[]) for k in ["spikes","saws","crushers","events"]}},
        mechanics=[{"description":o,"basis":source["method"]} for o in source["observed_mechanics"]],
        solution_steps=[source["observed_route"]],ready_for_1_to_1=False,unverified=[pending],
        win_condition="Original actual passage and independent successor observed; current local five-room successor verified. Exact equivalence remains pending.")
    kind="source_ninth_five_and_browser"
    target["evidence"]=[e for e in target["evidence"] if e.get("kind")!=kind]+[{
        "source_id":"POKI-LIVE","url":audit["target_url"],"build_id":audit["build_id"],"kind":kind,
        "original_success_observed":True,"single_capture_complete":source["single_capture_complete"],
        "screenshots":["research/"+a["file"] for a in source["files"] if a["file"].endswith(".png")],
        "files":[f"research/poki-part-two-ninth-{name}-source-pass.json",
                 "../only-one-door-replica/tests/poki-part-two-stair-browser-continuous.json"]}]
    audit["levels"]=[s for s in audit["levels"] if s["id"]!=level["id"]]+[source]
statuses=dict(collections.Counter(l["spec_status"] for l in catalog["levels"]))
counts={"canonical":statuses["poki_live_mechanic_and_solution"],
        "reference":runtime["refs"],"local_routes":runtime["total"]}
assert counts=={"canonical":124,"reference":125,"local_routes":222},counts
catalog["meta"]["counts_by_status"]=statuses
current=("第九组五关原作和本地浏览器均过门，本地五关连续进入2-10-1；"
         "124条已核来源、125个reference、222条本地路线。十三项蓝色地形掩码0差异；精确1:1与手机仍未通过。")
if current not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append("2026-11-26："+current)
write(catalog_path,catalog)
audit.update(observed_at="2026-11-26",active_audit={"id":"2-10-1","status":pending})
audit["replica_verification"]["current_all_routes"]="../../only-one-door-replica/tests/"+evidence["regression"]
write(audit_path,audit)
checkpoint=read(RESEARCH/"poki-part-two-ninth-checkpoint.json")
checkpoint.update(active="2-10-1",phase="ninth-five-local-complete-continue-source",
    replica_passed=ids,ready_for_1_to_1=False,counts=counts,local_evidence=evidence,
    continuous_successor="2-10-1",pending=pending,
    frozen_source_counts={"passed":5,"single_capture":4,"segmented_capture":1,"local_passed":5},
    local_alternative_outcomes=local_outcomes,
    current_local={"task_space":chain["task_space"],"page":chain["page"],
                   "url":"http://127.0.0.1:8775/","state":"Ninth five-room browser chain reaches2-10-1."})
write(RESEARCH/"poki-part-two-ninth-checkpoint.json",checkpoint)
heading="### 2026-11-26 · 第九组重建与五关连续实玩"
link="[第九组当前证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-ninth-checkpoint.json)"
for path in WIKI.glob("*.md"):
    lines=path.read_text().splitlines()
    lines[2]=current+" "+link
    text="\n".join(lines)+"\n"
    if heading not in text:text+="\n"+heading+"\n\n"+current+" "+link+"\n\n"+pending+"\n"
    path.write_text(text)
for name in ["poki-baseline.md","level-spec.md","sources.md"]:
    path=ROOT/"only-one-door-reverse/outputs"/name
    text=path.read_text()
    if heading not in text:
        path.write_text(text.rstrip()+"\n\n"+heading+"\n\n"+current+
                        "\n\n[第九组证据](../research/poki-part-two-ninth-checkpoint.json)\n")
links=0
for path in WIKI.glob("*.md"):
    for link in re.findall(r"\]\(([^)]+)\)",path.read_text()):
        if "://" not in link and not link.startswith("#"):
            assert (path.parent/link.split("#")[0]).exists(),(path,link)
            links+=1
files=["outputs/js/core.js","outputs/js/render.js","outputs/js/levels.js",
       "outputs/js/part-two-stairs.js","outputs/js/part-two-stair-pixels.js","outputs/index.html"]
write(RESEARCH/"poki-part-two-ninth-registration.json",{
    "counts":counts,"active":"2-10-1","ready_for_1_to_1":False,"evidence":evidence,
    "build_hashes":{name:hashlib.sha256((REPLICA/name).read_bytes()).hexdigest() for name in files},
    "source_files_hashed":hash_count,"wiki_links_checked":links,
    "local_alternative_outcomes":local_outcomes,"explicit_fidelity_gap":pending})
print(json.dumps({"counts":counts,"source_files_hashed":hash_count,"wiki_links_checked":links,
                  "active":"2-10-1","ready_for_1_to_1":False}))
