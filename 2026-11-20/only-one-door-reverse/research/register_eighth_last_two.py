"""Register current five-room local evidence without claiming exact equivalence."""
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

main=read(TESTS/"poki-part-two-bounce-browser-last-two-main.json")["results"]
alternatives=read(TESTS/"poki-part-two-bounce-browser-last-two-negative.json")["results"]
chain=read(TESTS/"poki-part-two-bounce-browser-five-continuous.json")["results"][0]
comparison=read(TESTS/"poki-part-two-bounce-last-two-comparison.json")
idle=read(TESTS/"poki-part-two-bounce-browser-last-two-boundaries.json")["results"][0]
sky=read(TESTS/"poki-part-two-bounce-browser-last-two-open-sky.json")["results"][0]
ids=[f"2-8-{i}" for i in range(1,6)]
assert [s["id"] for s in chain["stages"]]==ids and chain["successor"]=="2-9-1"
assert all(s["end"]=="won" for s in chain["stages"])
assert [r["stages"][0]["id"] for r in main]==ids[-2:]
assert all(r["end"]=="won" for r in main)
expected={"shaft-idle":"dead","shaft-no-shift":"dead","straight":"dead",
          "late-third":"won","stop-central":"won"}
for r in main+alternatives+[idle,sky]:
    if r in alternatives: assert r["end"]==expected[r["variant"]]
    q=r["reset"]
    assert q["fromTestedRoom"] and q["before"]["time"]>0 and not q["time"]
    assert q["player"]==q["spawn"] and not any(q["events"])
    assert q["sensors"]==q["sourceSensors"] and q["hazards"]==q["sourceHazards"]
    assert q["pits"]==q["sourcePits"] and q["platforms"]==q["sourcePlatforms"]
    if q["bounce"]: assert not q["bounce"]["count"] and q["bounce"]["height"]==q["initialBounce"]
assert idle["end"]=="playing"
assert all(f["player"]["y"]==402 for f in idle["stages"][0]["frames"])
assert sky["end"]=="playing"
assert min(f["player"]["y"] for f in sky["stages"][0]["frames"])==7
assert all(r["solid_mask_differences"]==0 for r in comparison["results"])
assert (TESTS/"poki-part-two-bounce-five-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
runtime=json.loads(subprocess.check_output(["node","-e",
    "const l=require('./outputs/js/levels');console.log(JSON.stringify({refs:l.filter(x=>x.reference).length,total:l.length,levels:l.filter(x=>/^2-8-[45]$/.test(x.id))}));"],
    cwd=REPLICA,text=True))
pending=("第八组五关原作和本地浏览器均过门，本地五关连续进入2-9-1；"
         "初始及机关前后蓝色地形掩码匹配。第四自动跳延迟、天花板/长排时序与碰撞仍为重建参数；"
         "第五中央坑由近落地才逐渐展开，晚第三跳与停中央两条本地替代路线也能过门，原作同输入尚未对齐；"
         "本地无顶空跳最高头部y=7并存活，原作同输入/上边界死法仍未对齐；"
         "前三关已有失败碰撞/单段证据缺口、动态原生全RGB、HUD、角色和门轮廓、地图、真实总数与手机待核。精确1:1未通过。")
evidence={
    "browser":"poki-part-two-bounce-browser-last-two-main.json",
    "alternatives":"poki-part-two-bounce-browser-last-two-negative.json",
    "idle":"poki-part-two-bounce-browser-last-two-boundaries.json",
    "open_sky":"poki-part-two-bounce-browser-last-two-open-sky.json",
    "continuous":"poki-part-two-bounce-browser-five-continuous.json",
    "pixel_comparison":"poki-part-two-bounce-last-two-comparison.json",
    "regression":"poki-part-two-bounce-five-all-routes.log"}
catalog_path=ROOT/"only-one-door-reverse/outputs/levels.json"
catalog=read(catalog_path)
audit_path=RESEARCH/"poki-live-observations.json"
audit=read(audit_path)
for i in range(1,4):
    path=RESEARCH/f"poki-part-two-eighth-{i}-source.json"
    prior=read(path)
    assert prior["source_passed"] and prior["successor"]
    for item in prior["files"]:
        assert hashlib.sha256((RESEARCH/item["file"]).read_bytes()).hexdigest()==item["sha256"]
    prior["original_success_observed"]=True
    write(path,prior)
    audit["levels"]=[s for s in audit["levels"] if s["id"]!=prior["id"]]+[prior]
for level,name in zip(runtime["levels"],["fourth","fifth"]):
    path=RESEARCH/f"poki-part-two-eighth-{name}-source-pass.json"
    source=read(path)
    assert source["source_passed"]
    for item in source["files"]:
        assert hashlib.sha256((RESEARCH/item["file"]).read_bytes()).hexdigest()==item["sha256"]
    source.update(original_success_observed=True,single_capture_complete=True,
                  replica_passed=True,replica_rebuilt=True,replica_browser_success=True,
                  replica_success_recording_complete=True,ready_for_1_to_1=False,
                  exact_1_to_1=False,pending=pending,
                  evidence={k:"../../only-one-door-replica/tests/"+v for k,v in evidence.items()})
    source["quality"]["local_build"]={
        "first":"Fourth runtime route passed; fifth failed at a prematurely opened central pit.",
        "comparison":"Frozen source frames show the central edge begins expanding near landing, rather than at the high third jump. Independent PNG masks also found36 shifted-row blue pixels differ from a simple texture translation.",
        "revision":"Open the central pit late at reconstructed108px/s; retain the separately decoded shifted-row mask. Keep alternative local successes and exact timing uncertainty explicit.",
        "second":"Current fourth/fifth browser wins,R,blocked shaft routes,direct-fall and open-sky probes,idle,all-five successor,five exact blue geometry comparisons and222 routes verified."}
    write(path,source)
    target=next(l for l in catalog["levels"] if l["id"]==level["id"])
    target.update(spec_status="poki_live_mechanic_and_solution",
        numbering_status="part_two_eighth_visible_progress_confirmed",door_theme=level["name"],
        source_version="Poki build "+audit["build_id"],
        layout={"coordinate_system":"960x540 frozen visible pixels; collision and native dynamics pending",
                "spawn":level["spawn"],"door":level["door"],"geometry":level["platforms"],
                "relative_description":level["name"],
                "reconstructed_entities":{k:level.get(k,[]) for k in
                    ["automaticBounce","sensors","spikes","pits","crushers","events"]}},
        mechanics=[{"description":o,"basis":source["method"]} for o in source["observed_mechanics"]],
        solution_steps=[source["observed_route"]],ready_for_1_to_1=False,unverified=[pending],
        win_condition="Original frozen continuous capture and independently observed successor; current local five-room automatic successor verified.")
    kind="source_bounce_last_two_and_browser"
    target["evidence"]=[e for e in target["evidence"] if e.get("kind")!=kind]+[{
        "source_id":"POKI-LIVE","url":audit["target_url"],"build_id":audit["build_id"],"kind":kind,
        "original_success_observed":True,"single_capture_complete":True,
        "screenshots":["research/"+item["file"] for item in source["files"] if item["file"].endswith(".png")],
        "files":[f"research/poki-part-two-eighth-{name}-source-pass.json",
                 "../only-one-door-replica/tests/poki-part-two-bounce-browser-five-continuous.json"]}]
    audit["levels"]=[s for s in audit["levels"] if s["id"]!=level["id"]]+[source]
statuses=dict(collections.Counter(l["spec_status"] for l in catalog["levels"]))
counts={"canonical":statuses["poki_live_mechanic_and_solution"],"reference":runtime["refs"],"local_routes":runtime["total"]}
assert counts=={"canonical":119,"reference":120,"local_routes":222},counts
catalog["meta"]["counts_by_status"]=statuses
note="2026-11-25：第八组后两关重建并在浏览器过门，五关连续进入2-9-1；119条已核来源、120个reference、222条本地路线。五项初始/机关地形蓝色掩码0差异，精确时序、碰撞、完整画面与手机待核。"
if note not in catalog["meta"]["revision_notes"]:catalog["meta"]["revision_notes"].append(note)
write(catalog_path,catalog)
audit.update(observed_at="2026-11-25",active_audit={"id":"2-9-1","status":pending})
audit["replica_verification"]["current_all_routes"]="../../only-one-door-replica/tests/"+evidence["regression"]
write(audit_path,audit)
for name in ["poki-part-two-eighth-checkpoint.json","poki-part-two-eighth-observation-manifest.json"]:
    path=RESEARCH/name
    data=read(path)
    data.update(active="2-9-1",phase="all-five-browser-complete-continue-ninth",
                source_passed=ids,replica_passed=ids,ready_for_1_to_1=False,
                counts=counts,remaining=pending,local_evidence=evidence,continuous_successor="2-9-1")
    if "checkpoint" in name:
        data["current_local"]={"task_space":4,"page":"p8","url":"http://127.0.0.1:8775/",
                              "state":"Five rebuilt bounce rooms have browser and continuous passage evidence; ninth remains pending source investigation."}
    for key in ["fourth","fifth"]:
        data[key].update(replica_passed=True,remaining=pending)
    data.setdefault("quality",{})["last_two_build"]=source["quality"]["local_build"]
    write(path,data)
current="第八组五关原作和本地浏览器均过门，五关连续进入第九组；119条已核来源、120个reference、222条本地路线。后两关初始/机关蓝色地形掩码0差异；精确时序、碰撞、完整画面与手机仍未通过。"
heading="### 2026-11-25 · 第八组后两关重建与五关连续实玩"
link="[第八组当前证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-eighth-checkpoint.json)"
for path in WIKI.glob("*.md"):
    lines=path.read_text().splitlines()
    lines[2]=current+" "+link
    text="\n".join(lines)+"\n"
    if heading not in text:
        text+="\n"+heading+"\n\n"+current+" "+link+"\n\n"+pending+"\n"
    path.write_text(text)
for name in ["poki-baseline.md","level-spec.md","sources.md"]:
    path=ROOT/"only-one-door-reverse/outputs"/name
    text=path.read_text()
    if heading not in text:
        path.write_text(text.rstrip()+"\n\n"+heading+"\n\n"+current+
                        "\n\n[第八组证据](../research/poki-part-two-eighth-checkpoint.json)\n")
for path in WIKI.glob("*.md"):
    for link in re.findall(r"\]\(([^)]+)\)",path.read_text()):
        if "://" not in link and not link.startswith("#"):
            assert (path.parent/link.split("#")[0]).exists(),(path,link)
files=["outputs/js/core.js","outputs/js/render.js","outputs/js/levels.js","outputs/js/part-two-bounces.js",
       "outputs/js/part-two-bounce-pixels.js","outputs/index.html"]
write(RESEARCH/"poki-part-two-eighth-last-two-registration.json",{
    "counts":counts,"active":"2-9-1","ready_for_1_to_1":False,"evidence":evidence,
    "build_hashes":{name:hashlib.sha256((REPLICA/name).read_bytes()).hexdigest() for name in files},
    "source_single_capture_complete":[True,True],"explicit_fidelity_gap":pending})
print(json.dumps({"counts":counts,"active":"2-9-1","ready_for_1_to_1":False}))
