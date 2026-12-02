"""Register three original passages and current local evidence without exact claims."""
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

main=read(TESTS/"poki-part-two-bounce-browser-main.json")["results"]
negative=read(TESTS/"poki-part-two-bounce-browser-negative.json")["results"]
chain=read(TESTS/"poki-part-two-bounce-browser-continuous.json")["results"][0]
comparison=read(TESTS/"poki-part-two-bounce-comparison.json")
ids=[f"2-8-{i}" for i in range(1,4)]
assert [r["stages"][0]["id"] for r in main]==ids
assert all(r["end"]=="won" for r in main)
assert [s["id"] for s in chain["stages"]]==ids
assert all(s["end"]=="won" for s in chain["stages"]) and chain["successor"]=="2-8-4"
expected={"straight":"dead","early-last":"playing","wrong-first":"playing","skip-left":"playing",
          "direct-left":"dead","manual-jump":"dead","idle":"playing","held-jump":"playing"}
assert len(negative)==10
for r in main+negative:
    if r in negative:
        assert r["end"]==expected[r["variant"]],r["variant"]
    q=r["reset"]
    assert q["fromTestedRoom"] and q["before"]["time"]>0
    assert not q["time"] and not q["bounce"]["count"] and q["bounce"]["height"]==q["initialBounce"]
    assert q["player"]==q["spawn"] and q["sensors"]==q["sourceSensors"]
    assert q["hazards"]==q["sourceHazards"] and q["pits"]==q["sourcePits"]
    assert not any(q["events"])
for id in ids[:2]:
    a=next(r for r in negative if r["stages"][0]["id"]==id and r["variant"]=="idle")
    b=next(r for r in negative if r["stages"][0]["id"]==id and r["variant"]=="held-jump")
    for r in [a,b]:
        assert not any(s["fired"] for s in r["stages"][0]["frames"][-1]["sensors"])
    bounds=lambda r:[min(f["player"]["y"] for f in r["stages"][0]["frames"]),
                     max(f["player"]["y"] for f in r["stages"][0]["frames"])]
    assert bounds(a)==bounds(b)
for r in negative:
    final=r["stages"][0]["frames"][-1]
    if r["variant"]=="early-last":
        assert not final["sensors"][0]["fired"] and final["pits"][0]["right"]==822
    if r["variant"]=="wrong-first":
        assert final["bounce"]["height"]==36 and not any(s["fired"] for s in final["sensors"])
    if r["variant"]=="skip-left":
        assert final["bounce"]["height"]==108 and sum(s["fired"] for s in final["sensors"])==1
    if r["variant"] in ["direct-left","manual-jump"]:
        assert final["bounce"]["height"]==0 and final["hazards"][0]["alive"]
assert all(r["solid_mask_differences"]==0 for r in comparison["results"])
assert (TESTS/"poki-part-two-bounce-all-routes-final.log").read_text().rstrip().endswith("passed 222 / 222")
runtime=json.loads(subprocess.check_output(["node","-e",
    "const l=require('./outputs/js/levels');console.log(JSON.stringify({refs:l.filter(x=>x.reference).length,total:l.length,levels:l.filter(x=>/^2-8-[123]$/.test(x.id))}));"],
    cwd=REPLICA,text=True))
pending=("第八组前三关原作过门、本地浏览器主路与三关连续进入第四关通过，初始蓝色地形像素匹配。"
         "第一关本地直走在末坑坠落、提前过末柱后未入门，原作失败位置/死法不同；具体时序和碰撞仍有差距。"
         "第一、二关原作单段、第三关第六触点后完整弹跳、动态原生像素、HUD、门/角色轮廓与手机待核，精确1:1未通过。第四原作尚未过门。")
evidence={"browser":"poki-part-two-bounce-browser-main.json",
          "counterexamples":"poki-part-two-bounce-browser-negative.json",
          "continuous":"poki-part-two-bounce-browser-continuous.json",
          "pixel_comparison":"poki-part-two-bounce-comparison.json"}
catalog_path=ROOT/"only-one-door-reverse/outputs/levels.json"
catalog=read(catalog_path)
audit_path=RESEARCH/"poki-live-observations.json"
audit=read(audit_path)
for i,level in enumerate(runtime["levels"],1):
    path=RESEARCH/f"poki-part-two-eighth-{i}-source.json"
    source=read(path)
    assert source["source_passed"]
    for item in source["files"]:
        assert hashlib.sha256((RESEARCH/item["file"]).read_bytes()).hexdigest()==item["sha256"]
    source.update(replica_passed=True,replica_rebuilt=True,replica_browser_success=True,
                  replica_success_recording_complete=True,ready_for_1_to_1=False,pending=pending,
                  evidence={k:"../../only-one-door-replica/tests/"+v for k,v in evidence.items()})
    write(path,source)
    target=next(l for l in catalog["levels"] if l["id"]==level["id"])
    target.update(spec_status="poki_live_mechanic_and_solution",
        numbering_status="part_two_eighth_visible_progress_confirmed",door_theme=level["name"],
        source_version="Poki build "+audit["build_id"],
        layout={"coordinate_system":"960x540 frozen visible pixels; collision and native dynamics pending",
                "spawn":level["spawn"],"door":level["door"],"geometry":level["platforms"],
                "relative_description":level["name"],
                "reconstructed_entities":{k:level.get(k,[]) for k in
                    ["automaticBounce","sensors","spikes","pits","crushers"]}},
        mechanics=[{"description":o,"basis":source["method"]} for o in source["observed"]],
        solution_steps=source["observed"],ready_for_1_to_1=False,unverified=[pending],
        win_condition="Retained original visible successor and current browser automatic chain confirmed.")
    kind="source_automatic_bounce_and_browser"
    target["evidence"]=[e for e in target["evidence"] if e.get("kind")!=kind]+[{
        "source_id":"POKI-LIVE","url":audit["target_url"],"build_id":audit["build_id"],"kind":kind,
        "original_success_observed":True,"single_capture_complete":source["single_capture_complete"],
        "screenshots":["research/"+item["file"] for item in source["files"] if item["file"].endswith(".png")],
        "files":[f"research/poki-part-two-eighth-{i}-source.json",
                 "../only-one-door-replica/tests/poki-part-two-bounce-browser-main.json"]}]
    audit["levels"]=[s for s in audit["levels"] if s["id"]!=level["id"]]+[source]
statuses=dict(collections.Counter(l["spec_status"] for l in catalog["levels"]))
counts={"canonical":statuses["poki_live_mechanic_and_solution"],"reference":runtime["refs"],"local_routes":runtime["total"]}
assert counts=={"canonical":117,"reference":118,"local_routes":222},counts
catalog["meta"]["counts_by_status"]=statuses
note="2026-11-25：第八自动弹跳组前三关原作过门并重建，本地浏览器主路、10条对照、R和三关连续进入第四关通过；117条已核来源、118个reference、222条本地路线；初始蓝色掩码匹配，动态与碰撞有待核差距。"
if note not in catalog["meta"]["revision_notes"]:catalog["meta"]["revision_notes"].append(note)
write(catalog_path,catalog)
audit["active_audit"]={"id":"2-8-4","status":pending}
audit["observed_at"]="2026-11-25"
audit["replica_verification"]["current_all_routes"]="../../only-one-door-replica/tests/poki-part-two-bounce-all-routes-final.log"
write(audit_path,audit)
for name in ["poki-part-two-eighth-checkpoint.json","poki-part-two-eighth-observation-manifest.json"]:
    path=RESEARCH/name
    data=read(path)
    data.update(active="2-8-4",source_passed=ids,replica_passed=ids,ready_for_1_to_1=False,
                counts=counts,remaining=pending,local_evidence=evidence)
    if "checkpoint" in name:
        data.update(phase="first-three-browser-complete-continue-fourth",continuous_successor="2-8-4")
        data["current_local"]={"task_space":4,"page":"p8","url":"http://127.0.0.1:8775/",
                              "state":"Three rebuilt bounce rooms pass; fourth and fifth remain placeholders."}
    data.setdefault("quality",{})["build"]={
        "first":"Runtime main routes and browser sensor logs found third roof contact and premature airborne door entry.",
        "comparison":"Retained PNGs independently check visible geometry; idle/held jump, wrong order, direct left and early final traversal test different behaviors.",
        "revision":"Use measured blue masks, disable manual jump changes, preserve ground-contact door entries and narrow moving tooth. Mark first wrong-route collision difference explicitly.",
        "second":"Current three browser wins,10 counterexamples,R,automatic three-room successor,three initial blue masks and222 routes pass. Exact1:1 remains false."}
    write(path,data)
current="第八自动弹跳组前三关原作过门并在本地浏览器走通，连续进入第四关；117条已核来源、118个reference、222条本地路线。10条对照、R、初始蓝色像素通过；第一关失败碰撞/时序仍有差距，第四原作未过门，精确1:1与手机待核。"
heading="### 2026-11-25 · 第八自动弹跳组前三关重建"
link="[第八组来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-eighth-checkpoint.json)"
for path in WIKI.glob("*.md"):
    lines=path.read_text().splitlines()
    lines[2]=current+" "+link
    text="\n".join(lines)+"\n"
    if heading not in text:
        text+="\n"+heading+"\n\n"+current+" "+link+"\n\n"
        text+="part-two-bounces.js 替换2-8-1..3；自动弹跳在落地触点处理后发起，manualJumpDisabled 保留原作按跳不改弹高。第四、五关仍待原作取证。\n"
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
write(RESEARCH/"poki-part-two-eighth-first-three-registration.json",{
    "counts":counts,"active":"2-8-4","ready_for_1_to_1":False,"evidence":evidence,
    "build_hashes":{name:hashlib.sha256((REPLICA/name).read_bytes()).hexdigest() for name in files},
    "source_single_capture_complete":[False,False,True],"explicit_fidelity_gap":pending})
print(json.dumps({"counts":counts,"active":"2-8-4","ready_for_1_to_1":False}))
