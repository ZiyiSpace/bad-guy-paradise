"""Incremental registration after the selected third build passed real browser play."""
import collections
import hashlib
import json
import re
import subprocess
from pathlib import Path

research = Path(__file__).resolve().parent
root = research.parents[1]
replica = root / "only-one-door-replica"
wiki = root.parent / "code-wiki"
read = lambda p: json.loads(p.read_text())
def write(p, value):
    p.write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n")

testroot = replica / "tests"
main = read(testroot/"poki-part-two-falling-third-browser-main.json")["results"][0]
negative = read(testroot/"poki-part-two-falling-third-browser-negative.json")["results"]
continuous = read(testroot/"poki-part-two-falling-third-browser-continuous.json")["results"][0]
comparison = read(testroot/"poki-part-two-falling-third-comparison.json")
assert main["end"]=="won" and main["stages"][0]["id"]=="2-6-3"
assert [(q["variant"],q["end"],q["stages"][0]["cause"]) for q in negative]==[
    ("third-straight","dead","falling-body"),("third-idle","playing",""),
    ("third-false-gap","dead","falling-body"),("third-early-cross","dead","shard"),
    ("third-no-jump","dead","rolling-body")]
assert [q["id"] for q in continuous["stages"]]==["2-6-1","2-6-2","2-6-3"]
assert continuous["successor"]=="2-6-4" and all(q["end"]=="won" for q in continuous["stages"])
assert all(q["solid_mask_differences"]==0 for q in comparison["results"])
for mode,count in [("main",1),("negative",5)]:
    resets = read(testroot/f"poki-part-two-falling-third-retry-{mode}.json")
    assert len(resets)==count
    assert all(q["time"]==0 and not q["shards"] and not any(q["events"]) and
        not any(b[3]!="waiting" or b[4] for b in q["bodies"]) for q in resets)
assert (testroot/"poki-part-two-falling-third-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
manifest_path = research/"poki-part-two-sixth-source-manifest.json"
manifest = read(manifest_path)
for filename,digest in manifest["files"].items():
    assert hashlib.sha256((research/"poki-live/part-two-sixth-door-raw"/filename).read_bytes()).hexdigest()==digest
runtime = json.loads(subprocess.check_output(["node","-e",
    "const l=require('./outputs/js/levels.js');console.log(JSON.stringify({references:l.filter(x=>x.reference).length,total:l.length,level:l.find(x=>x.id==='2-6-3')}));"],
    cwd=replica,text=True))
level = runtime["level"]
pending = "第六门前三关原作与本地通关、三关连续衔接已通过；第四关继续实玩。下落时速、碎片轨迹、触发边界、精确碰撞、角色、HUD、地图脸、真实总数和手机仍待核验。第五关单段来源、Balls首关和16-1连续来源仍待补；精确1:1未通过。"
evidence = {key:"../../only-one-door-replica/tests/"+file for key,file in [
    ("browser","poki-part-two-falling-third-browser-main.json"),
    ("counterexamples","poki-part-two-falling-third-browser-negative.json"),
    ("retry","poki-part-two-falling-third-retry-negative.json"),
    ("continuous","poki-part-two-falling-third-browser-continuous.json"),
    ("pixel_comparison","poki-part-two-falling-third-comparison.json")]}
source_path = research/"poki-part-two-sixth-3-source.json"
source = read(source_path)
assert source["original_success_observed"] and source["single_capture_complete"]
source.update(replica_browser_success=True,replica_success_recording_complete=True,
              ready_for_1_to_1=False,pending=pending,**evidence)
write(source_path,source)
catalog_path = root/"only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
target = next(q for q in catalog["levels"] if q["id"]=="2-6-3")
target.update(spec_status="poki_live_mechanic_and_solution",
    numbering_status="purple_part_two_sixth_door_confirmed",door_theme=source["name"],
    layout={"coordinate_system":"960x540 visible pixels; timing and collisions remain reconstructed",
            "spawn":level["spawn"],"door":level["door"],"geometry":level["platforms"],
            "relative_description":source["name"]},
    mechanics=[{"description":q,"basis":source["method"]} for q in source["observations"]],
    solution_steps=source["original_solution"],
    win_condition="Source fourth progress and terrain plus current browser third door entry observed.",
    unverified=[pending],ready_for_1_to_1=False)
kind = "source_falling_and_browser"
target["evidence"] = [q for q in target["evidence"] if q.get("kind")!=kind]+[{
    "source_id":"POKI-LIVE","url":source["source_url"],"kind":kind,
    "original_success_observed":True,"files":["research/poki-part-two-sixth-3-source.json",
        "../only-one-door-replica/tests/poki-part-two-falling-third-browser-main.json",
        "../only-one-door-replica/tests/poki-part-two-falling-third-browser-continuous.json"]}]
status_counts = dict(collections.Counter(q["spec_status"] for q in catalog["levels"]))
counts = {"canonical":status_counts["poki_live_mechanic_and_solution"],
          "reference":runtime["references"],"local_routes":runtime["total"]}
assert counts=={"canonical":107,"reference":108,"local_routes":222},counts
catalog["meta"]["counts_by_status"] = status_counts
note = "2026-11-25：第六门第三关四轮空缺、横移诱骗和滚罐已重建及实玩；107条已核来源、108个reference、222条本地路线；精确1:1未通过。"
if note not in catalog["meta"]["revision_notes"]:catalog["meta"]["revision_notes"].append(note)
write(catalog_path,catalog)
checkpoint_path = research/"poki-part-two-sixth-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint.update(active="2-6-4",source_passed=["2-6-1","2-6-2","2-6-3"],
    replica_passed=["2-6-1","2-6-2","2-6-3"],phase="continue-source-fourth-after-three-builds",
    replica_pending=[],counts=counts,ready_for_1_to_1=False,
    third_browser_main_wins=1,third_counterexample_checks=5,third_browser_resets=6,
    continuous_successor="2-6-4",remaining=pending,third_evidence=evidence,
    third_static_and_translated_masks=comparison["results"])
checkpoint["current_original"].update(id="2-6-4",visible_door_grey=[36,366,27,30],
    state="Fourth terrain confirmed; player absent after right held during transition. R reset needed.")
checkpoint["current_original"].pop("visible_spawn",None)
checkpoint["quality"]["build_third"] = {
    "first_round":"Source straight run and left refuge die; premature gap crossing hits shards; four rows precede a surviving leftward rolling pot.",
    "comparison":"Overlapping first/second gaps beat chasing the second deceptive right gap. Frozen PNG masks exposed the first pot mouth and missing right edge of the rolling silhouette.",
    "revision":"Wait for shattering, shift only slightly in second row, move after settling, jump the final roller. Rebuild exact selected sprite rows and capture the unobstructed roller after detached shards clear.",
    "second_round":"Current main, five counterexamples, six R resets and automatic1→2→3→4 browser chain pass; three masks have0diff and shifted pair endpoints match; all222 routes pass. Native motion remains unverified."}
write(checkpoint_path,checkpoint)
manifest.update(replica_rebuilt_ids=["2-6-1","2-6-2","2-6-3"],
    replica_browser_success_ids=["2-6-1","2-6-2","2-6-3"],active="2-6-4")
write(manifest_path,manifest)
audit_path = research/"poki-live-observations.json"
audit = read(audit_path)
audit["levels"] = [q for q in audit["levels"] if q["id"]!="2-6-3"]+[source]
audit["active_audit"] = {"id":"2-6-4","status":"Continue original after three current browser builds and automatic chain."}
audit["replica_verification"]["current_all_routes"] = "../../only-one-door-replica/tests/poki-part-two-falling-third-all-routes.log"
write(audit_path,audit)
artifact_path = research/"artifact-audit.json"
artifact = read(artifact_path)
artifact.update(spec_status_counts=status_counts,live_wins_with_matching_build_and_screenshots=107)
write(artifact_path,artifact)
current = "第六落物门前三关原作与本地实玩通过，连续进入第四关；累计107条已核来源、108个reference、222条本地路线。第三关四轮空缺、横移诱骗、滚罐、五项反例和R重试已核验；指定地形与两种罐子轮廓一致。原生动态、精确碰撞、HUD、真实总数和手机仍待核，精确1:1未通过。"
link = "[落物门实玩与像素证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-checkpoint.json)"
heading = "### 2026-11-25 · 第六落物门第三关重建"
for path in wiki.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current+" "+link
    text = "\n".join(lines)+"\n"
    if heading not in text:text += "\n"+heading+"\n\n"+current+" "+link+"\n\n第三关先站第一空缺，第二轮两只罐子在空中右移108像素，略向右移动即可留在重合安全区；等碎裂后进入第三、四空缺，最后向右跳过沿地面左滚的罐子。\n"
    path.write_text(text)
for name in ["poki-baseline.md","level-spec.md","sources.md"]:
    path = root/"only-one-door-reverse/outputs"/name
    text = path.read_text()
    if heading not in text:path.write_text(text.rstrip()+"\n\n"+heading+"\n\n"+current+
        "\n\n[来源与当前本地核验](../research/poki-part-two-sixth-checkpoint.json)\n")
for path in wiki.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)",path.read_text()):
        if "://" not in url and not url.startswith("#"):
            assert (path.parent/url.split("#")[0]).exists(),(path,url)
files = ["outputs/js/core.js","outputs/js/levels.js","outputs/js/render.js","outputs/js/part-two-falling.js","outputs/index.html"]
write(research/"poki-part-two-sixth-third-registration.json",{
    "counts":counts,"active":"2-6-4","ready_for_1_to_1":False,"wiki_pages":len(list(wiki.glob("*.md"))),
    "build_hashes":{name:hashlib.sha256((replica/name).read_bytes()).hexdigest() for name in files},
    "evidence":evidence})
print(json.dumps({"counts":counts,"active":"2-6-4","wiki_pages":len(list(wiki.glob("*.md"))),"ready_for_1_to_1":False}))
