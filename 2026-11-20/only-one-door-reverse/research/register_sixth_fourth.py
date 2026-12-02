"""Register fourth only after current browser main, counterexamples and chain pass."""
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
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2)+"\n")

prefix = "poki-part-two-falling-fourth"
main = read(tests / f"{prefix}-browser-main.json")["results"][0]
negative = read(tests / f"{prefix}-browser-negative.json")["results"]
chain = read(tests / f"{prefix}-browser-continuous.json")["results"][0]
comparison = read(tests / f"{prefix}-comparison.json")
assert main["end"] == "won" and main["stages"][0]["id"] == "2-6-4"
assert [(r["variant"], r["end"], r["stages"][0]["cause"]) for r in negative] == [
    ("fourth-straight", "dead", "falling-body"), ("fourth-idle", "playing", ""),
    ("fourth-wrong-direction", "dead", "falling-body"), ("fourth-early-cross", "dead", "shard"),
    ("fourth-no-boost", "dead", "falling-body"), ("fourth-no-jump", "dead", "falling-body")]
assert [s["id"] for s in chain["stages"]] == ["2-6-1","2-6-2","2-6-3","2-6-4"]
assert all(s["end"] == "won" for s in chain["stages"]) and chain["successor"] == "2-6-5"
assert all(r["solid_mask_differences"] == 0 for r in comparison["results"])
for mode, count in [("main", 1), ("negative", 6)]:
    resets = read(tests / f"{prefix}-retry-{mode}.json")
    assert len(resets) == count
    for r in resets:
        assert r["time"] == 0 and not r["shards"] and not any(r["events"])
        assert all(b[3] == "waiting" and not b[4] for b in r["bodies"])
        assert not r["invert"] and r["runSpeed"] == 190 and r["wall"] == 396
        assert not any(s["fired"] for s in r["sensors"])
        assert r["sensors"][1]["hidden"] and not r["sensors"][1]["enabled"]
assert (tests / f"{prefix}-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
manifest_path = research / "poki-part-two-sixth-source-manifest.json"
manifest = read(manifest_path)
for name, digest in manifest["files"].items():
    assert hashlib.sha256((research / "poki-live/part-two-sixth-door-raw" / name).read_bytes()).hexdigest() == digest
runtime = json.loads(subprocess.check_output(["node", "-e",
    "const l=require('./outputs/js/levels');console.log(JSON.stringify({references:l.filter(x=>x.reference).length,total:l.length,level:l.find(x=>x.id==='2-6-4')}));"],
    cwd=replica, text=True))
level = runtime["level"]
pending = "第六门前四关原作与本地通关、连续进入第五关已通过；继续第五关原作实玩。原生下落时速、碎片轨迹、触发边界、精确碰撞、角色、HUD、地图脸、真实总数和手机仍待核验；第五关单段来源、Balls首关和16-1连续来源仍待补。精确1:1未通过。"
evidence = {key: "../../only-one-door-replica/tests/" + filename for key, filename in [
    ("browser", f"{prefix}-browser-main.json"), ("counterexamples", f"{prefix}-browser-negative.json"),
    ("retry", f"{prefix}-retry-negative.json"), ("continuous", f"{prefix}-browser-continuous.json"),
    ("pixel_comparison", f"{prefix}-comparison.json")]}
source_path = research / "poki-part-two-sixth-4-source.json"
source = read(source_path)
assert source["original_success_observed"] and source["single_capture_complete"]
source.update(replica_rebuilt=True, replica_browser_success=True, replica_success_recording_complete=True,
              ready_for_1_to_1=False, pending=pending, **evidence)
observation = "The first button is removed when the second raised button appears; frozen source button-region pixels independently confirm this."
if observation not in source["observations"]:
    source["observations"].append(observation)
write(source_path, source)
catalog_path = root / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
target = next(r for r in catalog["levels"] if r["id"] == "2-6-4")
target.update(spec_status="poki_live_mechanic_and_solution", numbering_status="purple_part_two_sixth_door_confirmed",
    door_theme=source["name"], layout={"coordinate_system": "960x540 visible pixels; timing and collision reconstructed",
    "spawn": level["spawn"], "door": level["door"], "geometry": level["platforms"],
    "relative_description": source["name"]},
    mechanics=[{"description": r, "basis": source["method"]} for r in source["observations"]],
    solution_steps=source["original_solution"], win_condition="Original fifth progress and current browser fourth door entry confirmed.",
    unverified=[pending], ready_for_1_to_1=False)
kind = "source_falling_and_browser"
target["evidence"] = [r for r in target["evidence"] if r.get("kind") != kind] + [{
    "source_id": "POKI-LIVE", "url": source["source_url"], "kind": kind,
    "original_success_observed": True, "files": ["research/poki-part-two-sixth-4-source.json",
        f"../only-one-door-replica/tests/{prefix}-browser-main.json",
        f"../only-one-door-replica/tests/{prefix}-browser-continuous.json"]}]
statuses = dict(collections.Counter(r["spec_status"] for r in catalog["levels"]))
counts = {"canonical": statuses["poki_live_mechanic_and_solution"],
          "reference": runtime["references"], "local_routes": runtime["total"]}
assert counts == {"canonical": 108, "reference": 109, "local_routes": 222}, counts
catalog["meta"]["counts_by_status"] = statuses
note = "2026-11-25：第六落物门第四关双按钮、改向加速、五排落罐及出口升块已重建并浏览器实玩；108条已核来源、109个reference、222条本地路线；精确1:1未通过。"
if note not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(note)
write(catalog_path, catalog)
checkpoint_path = research / "poki-part-two-sixth-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint.update(active="2-6-5", phase="continue-source-fifth-after-four-builds",
    source_passed=["2-6-1","2-6-2","2-6-3","2-6-4"], replica_pending=[],
    replica_passed=["2-6-1","2-6-2","2-6-3","2-6-4"], counts=counts, ready_for_1_to_1=False,
    fourth_browser_main_wins=1, fourth_counterexample_checks=6, fourth_browser_resets=7,
    continuous_successor="2-6-5", fourth_evidence=evidence, fourth_masks=comparison["results"], remaining=pending)
checkpoint["quality"]["build_fourth"] = {
    "first_round": "Running exposed excessive first-row fragment reach and a route waiting for an already shattered row.",
    "comparison": "Source pixels showed limited first-row remnants, different third-row danger, and disappearance of the first button when the second appears.",
    "revision": "Keep row arrival observations, configure fragment drift per row, remove the first button on second appearance, preserve the second-button speed reversal and final wall jump.",
    "second_round": "Current browser main, six counterexamples, seven R resets and automatic1→2→3→4→5 chain pass; six selected masks have0diff, four row column sets and diagonal18px offsets agree;222 routes pass. Exact native dynamics remain unverified."}
write(checkpoint_path, checkpoint)
manifest.update(replica_rebuilt_ids=["2-6-1","2-6-2","2-6-3","2-6-4"],
                replica_browser_success_ids=["2-6-1","2-6-2","2-6-3","2-6-4"], active="2-6-5")
write(manifest_path, manifest)
exploration_path = research / "poki-part-two-sixth-fourth-exploration.json"
exploration = read(exploration_path)
exploration.update(status="source_and_current_browser_passed", replica_rebuilt=True,
                   ready_for_1_to_1=False, remaining=pending, browser_evidence=evidence)
exploration["source_page"]["state"] = "Historical fourth exploration; live source is now fifth. See checkpoint."
write(exploration_path, exploration)
audit_path = research / "poki-live-observations.json"
audit = read(audit_path)
audit["levels"] = [r for r in audit["levels"] if r["id"] != "2-6-4"] + [source]
audit["active_audit"] = {"id": "2-6-5", "status": "Continue original fifth after four browser builds and automatic chain."}
audit["replica_verification"]["current_all_routes"] = "../../only-one-door-replica/tests/" + prefix + "-all-routes.log"
write(audit_path, audit)
artifact_path = research / "artifact-audit.json"
artifact = read(artifact_path)
artifact.update(spec_status_counts=statuses, live_wins_with_matching_build_and_screenshots=108)
write(artifact_path, artifact)
current = "第六落物门前四关原作与本地实玩通过，连续进入第五关；累计108条已核来源、109个reference、222条本地路线。第四关双按钮改向加速、五排落罐和出口升块已重建；六项反例、R重试、所选地形按钮罐子轮廓及排布已核验。原生动态、精确碰撞、HUD、真实总数和手机仍待核，精确1:1未通过。"
link = "[落物门实玩与像素证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-checkpoint.json)"
heading = "### 2026-11-25 · 第六落物门第四关重建"
for path in wiki.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n\n第一按钮使方向反转并减速，第二按钮出现时收掉第一按钮；等第三轮碎片后踩第二按钮，恢复方向并加速。第四轮清掉后立即左跑，跳过门前升起的挡块。\n"
    path.write_text(text)
for name in ["poki-baseline.md","level-spec.md","sources.md"]:
    path = root / "only-one-door-reverse/outputs" / name
    text = path.read_text()
    if heading not in text:
        path.write_text(text.rstrip()+"\n\n"+heading+"\n\n"+current+
                        "\n\n[来源与当前本地核验](../research/poki-part-two-sixth-checkpoint.json)\n")
for path in wiki.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" not in url and not url.startswith("#"):
            assert (path.parent / url.split("#")[0]).exists(), (path, url)
files = ["outputs/js/core.js","outputs/js/levels.js","outputs/js/render.js","outputs/js/part-two-falling.js","outputs/index.html"]
write(research / "poki-part-two-sixth-fourth-registration.json", {
    "counts": counts, "active": "2-6-5", "ready_for_1_to_1": False,
    "wiki_pages": len(list(wiki.glob("*.md"))),
    "build_hashes": {name: hashlib.sha256((replica/name).read_bytes()).hexdigest() for name in files},
    "evidence": evidence})
print(json.dumps({"counts": counts, "active": "2-6-5", "wiki_pages": len(list(wiki.glob("*.md"))),
                  "ready_for_1_to_1": False}))
