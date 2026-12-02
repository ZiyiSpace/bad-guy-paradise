"""Register only current browser success, counterexamples, resets and full chain."""
import collections
import hashlib
import json
import re
import subprocess
from pathlib import Path

research = Path(__file__).resolve().parent
root = research.parents[1]
replica = root / "only-one-door-replica"
tests = replica / "tests"
wiki = root.parent / "code-wiki"
read = lambda p: json.loads(p.read_text())
def write(p, value):
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

prefix = "poki-part-two-falling-fifth"
main = read(tests / f"{prefix}-browser-main.json")["results"][0]
negative = read(tests / f"{prefix}-browser-negative.json")["results"]
chain = read(tests / f"{prefix}-browser-continuous.json")["results"][0]
comparison = read(tests / f"{prefix}-comparison.json")
assert main["end"] == "won" and main["stages"][0]["id"] == "2-6-5"
assert [(r["variant"], r["end"]) for r in negative] == [
    ("fifth-straight", "dead"), ("fifth-idle", "playing"),
    ("fifth-third-center", "dead"), ("fifth-fourth-untriggered", "playing"),
    ("fifth-fourth-center", "dead"), ("fifth-final-direct", "dead"),
    ("fifth-final-left", "dead")]
assert [s["id"] for s in chain["stages"]] == [f"2-6-{i}" for i in range(1,6)]
assert all(s["end"] == "won" for s in chain["stages"]) and chain["successor"] == "2-7-1"
assert len(comparison["results"]) == 11
assert all(r["solid_mask_differences"] == 0 for r in comparison["results"])
for mode, count in [("main",1),("negative",7)]:
    resets = read(tests / f"{prefix}-retry-{mode}.json")
    assert len(resets) == count
    for r in resets:
        assert r["time"] == 0 and not r["shards"] and not any(r["events"])
        assert all(b[3] == "waiting" and not b[4] for b in r["bodies"])
        assert r["platforms"] == r["initialPlatforms"] and r["door"] == r["initialDoor"]
assert (tests / f"{prefix}-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
manifest_path = research / "poki-part-two-sixth-source-manifest.json"
manifest = read(manifest_path)
for name, digest in manifest["files"].items():
    assert hashlib.sha256((research / "poki-live/part-two-sixth-door-raw" / name).read_bytes()).hexdigest() == digest
runtime = json.loads(subprocess.check_output(["node","-e",
    "const l=require('./outputs/js/levels');console.log(JSON.stringify({references:l.filter(x=>x.reference).length,total:l.length,level:l.find(x=>x.id==='2-6-5')}));"],
    cwd=replica,text=True))
level = runtime["level"]
pending = "第六落物门五关原作通关与本地实玩、整门连续流程已通过；继续第七门及余下主线。第五关原作通关由两段无重置续接记录确认，单段R到出口仍待补。原生动态、碎片、触发边界、精确碰撞、门和角色像素、HUD、地图脸、真实总数、Balls首关、16-1连续来源和手机仍待核验；精确1:1未通过。"
evidence = {key: "../../only-one-door-replica/tests/" + filename for key, filename in [
    ("browser",f"{prefix}-browser-main.json"),("counterexamples",f"{prefix}-browser-negative.json"),
    ("retry",f"{prefix}-retry-negative.json"),("continuous",f"{prefix}-browser-continuous.json"),
    ("pixel_comparison",f"{prefix}-comparison.json")]}
source_path = research / "poki-part-two-sixth-5-source.json"
source = read(source_path)
assert source["original_success_observed"] and source["original_success_recording_complete"]
assert not source["single_capture_complete"]
source.update(replica_rebuilt=True,replica_browser_success=True,replica_success_recording_complete=True,
              ready_for_1_to_1=False,pending=pending,**evidence)
write(source_path,source)
catalog_path = root / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
target = next(r for r in catalog["levels"] if r["id"] == "2-6-5")
target.update(spec_status="poki_live_mechanic_and_solution",numbering_status="purple_part_two_sixth_door_confirmed",
    door_theme=source["name"],layout={"coordinate_system":"960x540 visible pixels; native timing and collision unverified",
    "spawn":level["spawn"],"door":level["door"],"geometry":level["platforms"],
    "relative_description":source["name"]},
    mechanics=[{"description":r,"basis":source["method"]} for r in source["observations"]],
    solution_steps=source["original_solution"],
    win_condition="Original map return and separate seventh entry; current browser fifth win and automatic sixth-to-seventh chain confirmed.",
    unverified=[pending],ready_for_1_to_1=False)
kind = "source_falling_and_browser"
target["evidence"] = [r for r in target["evidence"] if r.get("kind") != kind] + [{
    "source_id":"POKI-LIVE","url":source["source_url"],"kind":kind,
    "original_success_observed":True,"single_capture_complete":False,
    "files":["research/poki-part-two-sixth-5-source.json",
        f"../only-one-door-replica/tests/{prefix}-browser-main.json",
        f"../only-one-door-replica/tests/{prefix}-browser-continuous.json"]}]
statuses = dict(collections.Counter(r["spec_status"] for r in catalog["levels"]))
counts = {"canonical":statuses["poki_live_mechanic_and_solution"],"reference":runtime["references"],"local_routes":runtime["total"]}
assert counts == {"canonical":109,"reference":110,"local_routes":222}, counts
catalog["meta"]["counts_by_status"] = statuses
note = "2026-11-25：第六落物门五关本地浏览器实玩及整门连续流程通过；109条已核来源、110个reference、222条本地路线；第五关原作单段来源和精确1:1仍待核验。"
if note not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(note)
write(catalog_path,catalog)
checkpoint_path = research / "poki-part-two-sixth-checkpoint.json"
checkpoint = read(checkpoint_path)
ids = [f"2-6-{i}" for i in range(1,6)]
checkpoint.update(active="2-7-1",phase="sixth-browser-complete-continue-seventh",
    source_passed=ids,replica_pending=[],replica_passed=ids,counts=counts,ready_for_1_to_1=False,
    fifth_source_single_capture_complete=False,fifth_browser_main_wins=1,
    fifth_counterexample_checks=7,fifth_browser_resets=8,continuous_successor="2-7-1",
    fifth_evidence=evidence,fifth_masks=comparison["results"],remaining=pending)
checkpoint["quality"]["build_fifth"] = {
    "first_round":"Current route exposed zero-width ceilings catching later pots; direct final running reached the old door before its retreat.",
    "comparison":"Frozen source pixels and source death routes distinguish centered waiting, triggering before the fourth retreat, and final right cover waiting. Third shifted cover has a frozen row scan but no matching saved full PNG.",
    "revision":"Exclude empty platforms from collisions, add opt-in pot tracking, advance before fourth retreat, rebuild and clear each cover, and move the final door and left wall automatically before a direct run can enter the old door.",
    "second_round":"Current browser main, seven counterexamples, eight R resets, automatic1→2→3→4→5→7 chain and222 routes pass. Ten PNG mask comparisons plus one frozen visible-row comparison have0diff; native dynamics and exact1:1 remain unverified."}
write(checkpoint_path,checkpoint)
manifest.update(replica_rebuilt_ids=ids,replica_browser_success_ids=ids,active="2-7-1")
write(manifest_path,manifest)
exploration_path = research / "poki-part-two-sixth-5-exploration.json"
exploration = read(exploration_path)
exploration.update(status="source_and_current_browser_passed_single_source_replay_pending",
    replica_rebuilt=True,replica_browser_success=True,ready_for_1_to_1=False,
    remaining=pending,browser_evidence=evidence,next="Continue seventh and remaining mainline; supplement fifth single source replay.")
write(exploration_path,exploration)
audit_path = research / "poki-live-observations.json"
audit = read(audit_path)
audit["levels"] = [r for r in audit["levels"] if r["id"] != "2-6-5"] + [source]
audit["active_audit"] = {"id":"2-7-1","status":"Sixth browser chain passed; original replay currently covered by an ad, recover visible map before continuing seventh."}
audit["replica_verification"]["current_all_routes"] = "../../only-one-door-replica/tests/" + prefix + "-all-routes.log"
write(audit_path,audit)
artifact_path = research / "artifact-audit.json"
artifact = read(artifact_path)
artifact.update(spec_status_counts=statuses,live_wins_with_matching_build_and_screenshots=109)
write(artifact_path,artifact)
current = "第六落物门五关原作通关与本地实玩通过，本地整门连续进入第七门；累计109条已核来源、110个reference、222条本地路线。第五关交替缺口、移位与再生掩护、自动退门已重建；七项反例、八次R重试、十项PNG地形对照和一项逐帧像素行对照已核验。第五关原作单段记录、原生动态、HUD、真实总数和手机仍待核；精确1:1未通过。"
link = "[落物门实玩与像素证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-checkpoint.json)"
heading = "### 2026-11-25 · 第六落物门第五关重建"
for path in wiki.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n\n第三层退到左移掩护；第四层先右行触发再回退，停在左侧未触发不算躲过机关。最终层待在右侧再生掩护下，门与左墙在落罐期间自行退开，等碎裂后沿底层进入新门位。\n"
    path.write_text(text)
for name in ["poki-baseline.md","level-spec.md","sources.md"]:
    path = root / "only-one-door-reverse/outputs" / name
    text = path.read_text()
    if heading not in text:
        path.write_text(text.rstrip()+"\n\n"+heading+"\n\n"+current+
            "\n\n[来源与当前本地核验](../research/poki-part-two-sixth-checkpoint.json)\n")
for path in wiki.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)",path.read_text()):
        if "://" not in url and not url.startswith("#"):
            assert (path.parent / url.split("#")[0]).exists(),(path,url)
files = ["outputs/js/core.js","outputs/js/levels.js","outputs/js/render.js","outputs/js/part-two-falling.js","outputs/index.html"]
write(research / "poki-part-two-sixth-fifth-registration.json",{
    "counts":counts,"active":"2-7-1","ready_for_1_to_1":False,
    "source_single_capture_complete":False,"wiki_pages":len(list(wiki.glob("*.md"))),
    "build_hashes":{name:hashlib.sha256((replica/name).read_bytes()).hexdigest() for name in files},
    "evidence":evidence})
print(json.dumps({"counts":counts,"active":"2-7-1","wiki_pages":len(list(wiki.glob("*.md"))),"ready_for_1_to_1":False}))
