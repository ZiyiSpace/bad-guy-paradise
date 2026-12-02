"""Register only source-recorded sixth stages that passed the current browser build."""
import collections
import hashlib
import json
import re
import subprocess
from pathlib import Path

RESEARCH = Path(__file__).resolve().parent
ROOT = RESEARCH.parents[1]
REPLICA = ROOT / "only-one-door-replica"
WIKI = ROOT.parent / "code-wiki"
read = lambda p: json.loads(p.read_text())

def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

main = read(REPLICA / "tests/poki-part-two-falling-browser-main.json")
negative = read(REPLICA / "tests/poki-part-two-falling-browser-negative.json")
continuous = read(REPLICA / "tests/poki-part-two-falling-browser-continuous.json")["results"][0]
pixels = read(REPLICA / "tests/poki-part-two-falling-comparison.json")
assert [(q["stages"][0]["id"], q["end"]) for q in main["results"]] == [("2-6-1","won"),("2-6-2","won")]
assert [(q["variant"],q["end"],q["stages"][0]["cause"]) for q in negative["results"]] == [
    ("straight","dead","falling-body"),("idle","playing",""),("direct-stair","playing",""),
    ("early-pit","dead","spike"),("last-no-retreat","dead","falling-body")]
assert [q["id"] for q in continuous["stages"]] == ["2-6-1","2-6-2"]
assert all(q["end"] == "won" for q in continuous["stages"]) and continuous["successor"] == "2-6-3"
for mode, number in [("main",2),("negative",5)]:
    resets = read(REPLICA / f"tests/poki-part-two-falling-retry-{mode}.json")
    assert len(resets) == number and all(q["time"] == 0 and q["shards"] == 0 and not any(q["events"]) for q in resets)
    assert all(not any(b[3] != "waiting" or b[4] for b in q["bodies"]) for q in resets)
assert all(q["solid_mask_differences"] == 0 for q in pixels["results"])
assert all(q["source_standing_range"][0] <= q["local_standing_y"] <= q["source_standing_range"][1]
           for q in pixels["standing_and_carriage"] if "source_standing_range" in q)
assert (REPLICA / "tests/poki-part-two-falling-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
manifest_path = RESEARCH / "poki-part-two-sixth-source-manifest.json"
manifest = read(manifest_path)
for filename, digest in manifest["files"].items():
    assert hashlib.sha256((RESEARCH / "poki-live/part-two-sixth-door-raw" / filename).read_bytes()).hexdigest() == digest, filename
runtime = json.loads(subprocess.check_output(["node","-e",
    "const l=require('./outputs/js/levels.js');console.log(JSON.stringify({references:l.filter(x=>x.reference).length,total:l.length,levels:l.filter(x=>['2-6-1','2-6-2'].includes(x.id))}));"],
    cwd=REPLICA, text=True))
pending = "第六门前两关原作与本地通关及连续衔接已通过；落物时速、碎片轨迹、触发边界与精确碰撞仍是重建参数。角色剪影、HUD、地图脸、真实总数和手机未通过精确1:1；继续第六门第三关及后续主线，最后补第五关单段来源、Balls首关和16-1连续来源。"
evidence = {
    "browser":"../../only-one-door-replica/tests/poki-part-two-falling-browser-main.json",
    "counterexamples":"../../only-one-door-replica/tests/poki-part-two-falling-browser-negative.json",
    "retry":"../../only-one-door-replica/tests/poki-part-two-falling-retry-negative.json",
    "continuous":"../../only-one-door-replica/tests/poki-part-two-falling-browser-continuous.json",
    "pixel_comparison":"../../only-one-door-replica/tests/poki-part-two-falling-comparison.json"}
catalog_path = ROOT / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
sources = []
for stage, level in enumerate(runtime["levels"],1):
    source_path = RESEARCH / f"poki-part-two-sixth-{stage}-source.json"
    source = read(source_path)
    assert source["original_success_observed"] and source["original_success_recording_complete"]
    source.update(replica_rebuilt=True, replica_browser_success=True, replica_success_recording_complete=True,
                  ready_for_1_to_1=False, pending=pending, **evidence)
    write(source_path,source)
    sources.append(source)
    target = next(q for q in catalog["levels"] if q["id"] == level["id"])
    target.update(spec_status="poki_live_mechanic_and_solution",
                  numbering_status="purple_part_two_sixth_door_confirmed",door_theme=source["name"],
                  layout={"coordinate_system":"960x540 visible pixels; native collision origin and timing remain reconstructed",
                          "spawn":level["spawn"],"door":level["door"],"geometry":level["platforms"],
                          "relative_description":source["name"]},
                  mechanics=[{"description":q,"basis":source["method"]} for q in source["observations"]],
                  solution_steps=source["original_solution"],
                  win_condition="Source visible successor and current running browser door entry both observed.",
                  unverified=[pending],ready_for_1_to_1=False)
    kind = "source_falling_and_browser"
    target["evidence"] = [q for q in target["evidence"] if q.get("kind") != kind] + [{
        "source_id":"POKI-LIVE","url":source["source_url"],"kind":kind,
        "original_success_observed":True,
        "files":[f"research/poki-part-two-sixth-{stage}-source.json",
                 "../only-one-door-replica/tests/poki-part-two-falling-browser-main.json",
                 "../only-one-door-replica/tests/poki-part-two-falling-browser-continuous.json"]}]
counts_by_status = dict(collections.Counter(q["spec_status"] for q in catalog["levels"]))
counts = {"canonical":counts_by_status["poki_live_mechanic_and_solution"],
          "reference":runtime["references"],"local_routes":runtime["total"]}
assert counts == {"canonical":106,"reference":107,"local_routes":222}, counts
catalog["meta"]["counts_by_status"] = counts_by_status
note = "2026-11-25：Part II第六门前两关来源及本地连续通关通过；106条已核来源、107个reference、222条本地路线；精确1:1仍未通过。"
if note not in catalog["meta"]["revision_notes"]: catalog["meta"]["revision_notes"].append(note)
write(catalog_path,catalog)
checkpoint_path = RESEARCH / "poki-part-two-sixth-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint.update(active="2-6-3",phase="continue-source-third-after-two-builds",
                  replica_passed=["2-6-1","2-6-2"],replica_pending=[],counts=counts,
                  browser_main_wins=2,counterexample_checks=5,browser_resets=7,continuous_successor="2-6-3",
                  static_and_translated_masks=pixels["results"],remaining=pending,ready_for_1_to_1=False,**evidence)
checkpoint["current_local"].update(page="p5")
checkpoint["quality"]["build_first_two"] = {
    "first_round":"Runtime traces exposed overlong shard spread and lost contact while carried by descending footholds.",
    "comparison":"Frozen PNG masks independently compared terrain, spike silhouette, four retained outlines and the translated falling outline; standing traces exposed a premature pit jump.",
    "revision":"Fix falling support carriage, keep source left refuge safe, wait until the pit foothold settles, extract falling bag pixel rows and rain columns, shatter rain against the raised platform.",
    "second_round":"Current browser two main routes, five counterexamples, R resets, uninterrupted two-stage automatic chain and all222 routes passed; eight listed masks and source standing height ranges agree. Native rates remain unverified."}
write(checkpoint_path,checkpoint)
manifest.update(replica_rebuilt=True,replica_rebuilt_ids=["2-6-1","2-6-2"],
                replica_browser_success_ids=["2-6-1","2-6-2"],active="2-6-3")
write(manifest_path,manifest)
audit_path = RESEARCH / "poki-live-observations.json"
audit = read(audit_path)
audit["levels"] = [q for q in audit["levels"] if q["id"] not in ["2-6-1","2-6-2"]] + sources
audit["active_audit"] = {"id":"2-6-3","status":"Continue source mainline after first two source/build browser passages."}
audit["replica_verification"].update(part_two_sixth_checkpoint="poki-part-two-sixth-checkpoint.json",
                                     current_all_routes="../../only-one-door-replica/tests/poki-part-two-falling-all-routes.log")
write(audit_path,audit)
artifact_path = RESEARCH / "artifact-audit.json"
artifact = read(artifact_path)
artifact.update(spec_status_counts=counts_by_status,live_wins_with_matching_build_and_screenshots=106)
write(artifact_path,artifact)
current = "第六落物门前两关原作与本地连续实玩通过；累计106条已核来源、107个reference、222条本地路线。两条主路、五项反例、R重开与自动进入第三关已核验；指定地形、刺与支点像素区域一致。时速、碎片、精确碰撞、角色、HUD、真实总数和手机仍待核验，精确1:1保持未通过。"
link = "[落物门实玩与像素证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-checkpoint.json)"
heading = "### 2026-11-25 · 第六落物门前两关重建"
for path in WIKI.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n\n第1关触发成排落物后退到最左侧避开碎裂；第2关借四个保留支点登阶和跨刺坑，末级先退开等第一只碎裂。运行时新增通用落物、可携带支点、碎片和平台碰撞，当前浏览器连续进入2-6-3。来源原始哈希保持一致。\n"
    path.write_text(text)
for name in ["poki-baseline.md","level-spec.md","sources.md"]:
    path = ROOT / "only-one-door-reverse/outputs" / name
    text = path.read_text()
    if heading not in text:
        path.write_text(text.rstrip()+"\n\n"+heading+"\n\n"+current+
                        "\n\n[来源与本地核验](../research/poki-part-two-sixth-checkpoint.json)\n")
for path in WIKI.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)",path.read_text()):
        if "://" not in url and not url.startswith("#"):
            assert (path.parent / url.split("#")[0]).exists(),(path,url)
build_files = ["outputs/js/core.js","outputs/js/levels.js","outputs/js/render.js",
               "outputs/js/part-two-falling.js","outputs/index.html"]
write(RESEARCH / "poki-part-two-sixth-registration.json",{
    "counts":counts,"active":"2-6-3","ready_for_1_to_1":False,
    "wiki_pages":len(list(WIKI.glob("*.md"))),
    "build_hashes":{q:hashlib.sha256((REPLICA / q).read_bytes()).hexdigest() for q in build_files},
    "evidence":evidence})
print(json.dumps({"counts":counts,"wiki_pages":len(list(WIKI.glob("*.md"))),"active":"2-6-3","ready_for_1_to_1":False}))
