"""Incrementally register the fifth grid build; preserve prior source evidence."""
import collections
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / "only-one-door-reverse/research"
REPLICA = ROOT / "only-one-door-replica"
WIKI = ROOT.parent / "code-wiki"
read = lambda p: json.loads(p.read_text())


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


browser = read(REPLICA / "tests/poki-part-two-grid-fifth-browser.json")
assert [(q["mode"], q["end"], q["cause"]) for q in browser["results"]] == [
    ("main", "won", ""), ("initial-right", "dead", "fall"),
    ("low-right", "dead", "fall"), ("no-withdraw", "playing", ""),
    ("ceiling", "dead", "crush")]
assert browser["results"][0]["completed"]
retry = read(REPLICA / "tests/poki-part-two-grid-retry-fifth.json")
assert len(retry) == 5 and all(q["time"] == 0 and not q["target"] for q in retry)
continuous = read(REPLICA / "tests/poki-part-two-grid-five-continuous.json")
assert [q["id"] for q in continuous["stages"]] == [f"2-5-{i}" for i in range(1, 6)]
assert all(q["end"] == "won" for q in continuous["stages"]) and continuous["successor"] == "2-6-1"
pixels = read(REPLICA / "tests/poki-part-two-grid-five-pixel-comparison.json")
motion = read(REPLICA / "tests/poki-part-two-grid-fifth-motion-comparison.json")
assert all(q["solid_mask_differences"] == 0 for q in pixels["results"] + motion["moving_block_masks"])
assert (REPLICA / "tests/poki-part-two-grid-fifth-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
manifest_path = RESEARCH / "poki-part-two-grid-source-manifest.json"
manifest = read(manifest_path)
raw = RESEARCH / "poki-live/part-two-fifth-door-raw"
for filename, expected in manifest["files"].items():
    assert hashlib.sha256((raw / filename).read_bytes()).hexdigest() == expected, filename
runtime = json.loads(subprocess.check_output(["node", "-e",
    "const l=require('./outputs/js/levels.js');console.log(JSON.stringify({references:l.filter(x=>x.reference).length,total:l.length,level:l.find(x=>x.id==='2-5-5')}));"],
    cwd=REPLICA, text=True))
source_path = RESEARCH / "poki-part-two-grid-5-source.json"
source = read(source_path)
assert source["original_success_observed"] and source["original_success_recording_complete"]
pending = "第五门五关来源与本地连续通关已通过；原作第五关单段完整采集仍待补齐。36px步进时速、机关精确动态/碰撞、角色剪影、HUD、真实总数与手机仍待核验。继续后续主线，最后补Balls首关和16-1连续来源。"
source.update(
    replica_rebuilt=True, replica_browser_success=True, replica_success_recording_complete=True,
    ready_for_1_to_1=False, replica_pending_in_this_door=[],
    replica_passed_in_this_door=[f"2-5-{i}" for i in range(1, 6)],
    browser="../../only-one-door-replica/tests/poki-part-two-grid-fifth-browser.json",
    retry="../../only-one-door-replica/tests/poki-part-two-grid-retry-fifth.json",
    continuous="../../only-one-door-replica/tests/poki-part-two-grid-five-continuous.json",
    static_pixels="../../only-one-door-replica/tests/poki-part-two-grid-five-pixel-comparison.json",
    motion_comparison="../../only-one-door-replica/tests/poki-part-two-grid-fifth-motion-comparison.json",
    pending=pending, remaining=pending)
write(source_path, source)
write(RESEARCH / "poki-part-two-fifth-door-checkpoint.json", source)
catalog_path = ROOT / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
target = next(q for q in catalog["levels"] if q["id"] == source["id"])
target.update(
    spec_status="poki_live_mechanic_and_solution", numbering_status="purple_part_two_fifth_door_confirmed",
    door_theme=source["name"],
    layout={"coordinate_system": "960x540 visible pixels, 36px committed platform steps; rates reconstructed",
            "spawn": runtime["level"]["spawn"], "door": runtime["level"]["door"],
            "geometry": "Frozen PNG wall cells and measured retracting boundary nubs",
            "relative_description": source["name"]},
    mechanics=[{"description": q, "basis": source["method"]} for q in source["observations"]],
    solution_steps=source["original_solution"],
    win_condition="Original falling door entry and current browser entry both observed.",
    unverified=[pending], ready_for_1_to_1=False)
kind = "source_grid_and_browser"
target["evidence"] = [q for q in target["evidence"] if q.get("kind") != kind] + [{
    "source_id": "POKI-LIVE", "url": source["source_url"], "kind": kind,
    "original_success_observed": True,
    "files": ["research/poki-part-two-grid-5-source.json",
              "../only-one-door-replica/tests/poki-part-two-grid-fifth-browser.json",
              "../only-one-door-replica/tests/poki-part-two-grid-five-continuous.json"]}]
for i in range(1, 5):
    path = RESEARCH / f"poki-part-two-grid-{i}-source.json"
    prior = read(path)
    prior.update(pending=pending, continuous=source["continuous"])
    write(path, prior)
    next(q for q in catalog["levels"] if q["id"] == prior["id"])["unverified"] = [pending]
status_counts = dict(collections.Counter(q["spec_status"] for q in catalog["levels"]))
counts = {"canonical": status_counts["poki_live_mechanic_and_solution"],
          "reference": runtime["references"], "local_routes": runtime["total"]}
assert counts == {"canonical": 104, "reference": 105, "local_routes": 222}, counts
catalog["meta"]["counts_by_status"] = status_counts
note = "2026-11-25：Part II第五门五关来源与本地连续通关通过；104条已核来源，105个reference，222条本地路线；精确1:1仍未通过。"
if note not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(note)
write(catalog_path, catalog)
checkpoint_path = RESEARCH / "poki-part-two-grid-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint.update(active="2-6-1", phase="continue-sixth-after-five-grid-builds",
                  source_passed=source["source_passed_in_this_door"],
                  replica_passed=source["replica_passed_in_this_door"], counts=counts,
                  browser_main_wins=5, counterexample_checks=11, browser_resets=16,
                  continuous_successor="2-6-1", static_masks=pixels["results"],
                  motion_comparison=source["motion_comparison"], remaining=pending,
                  ready_for_1_to_1=False)
checkpoint["quality"]["fifth_build"] = {
    "first_round": "Data-driven controlled platform, source-derived upper companion and gravity; deterministic routes.",
    "comparison": "Independent source/browser masks exposed retracting boundary nubs that initial masks missed.",
    "revision": "Restore input-dependent left-nub retraction and the shortened top nub from frozen PNGs.",
    "second_round": "Current native browser main/four alternatives/five R resets, five-stage automatic chain, initial and moved-block masks and all 222 routes.",
}
write(checkpoint_path, checkpoint)
manifest.update(replica_rebuilt=True, replica_rebuilt_ids=source["replica_passed_in_this_door"],
                replica_browser_success_ids=source["replica_passed_in_this_door"], active="2-6-1")
write(manifest_path, manifest)
audit_path = RESEARCH / "poki-live-observations.json"
audit = read(audit_path)
audit["levels"] = [q for q in audit["levels"] if q["id"] != source["id"]] + [source]
audit["active_audit"] = {"id": "2-6-1", "status": "Original next door reached; continue live observation."}
audit["replica_verification"].update(
    part_two_grid_checkpoint="poki-part-two-grid-checkpoint.json",
    current_all_routes="../../only-one-door-replica/tests/poki-part-two-grid-fifth-all-routes.log")
write(audit_path, audit)
artifact_path = RESEARCH / "artifact-audit.json"
artifact = read(artifact_path)
artifact.update(spec_status_counts=status_counts, live_wins_with_matching_build_and_screenshots=104)
write(artifact_path, artifact)
current = "Part II第五门五关原作与本地连续实玩通过；累计104条已核来源、105个reference、222条本地路线。五条主路、十一项反例/替代路线、十六次R已核验；初态墙体与上排两处移动块掩码在列明排除区外一致。机关精确动态、角色剪影、HUD、真实总数与手机仍待核验，继续第六门。"
link = "[五关连续与对照证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-grid-checkpoint.json)"
heading = "### 2026-11-25 · 第五格子门五关实玩"
for path in WIKI.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n\n第五关由键盘控制主块；低处横移不携带角色，上排伴随块侧推，撤块后落门。左侧与顶部凸块按冻结帧收回。原作第五关现有两段无重试连续采集，单段完整采集仍待补齐，精确1:1保持未通过。\n"
    path.write_text(text)
for name in ["poki-baseline.md", "level-spec.md", "sources.md"]:
    path = ROOT / "only-one-door-reverse/outputs" / name
    text = path.read_text()
    if heading not in text:
        path.write_text(text.rstrip() + "\n\n" + heading + "\n\n" + current +
                        "\n\n[实玩与差距](../research/poki-part-two-grid-checkpoint.json)\n")
for path in WIKI.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" not in url and not url.startswith("#"):
            assert (path.parent / url.split("#")[0]).exists(), (path, url)
print(json.dumps({"counts": counts, "wiki_pages": len(list(WIKI.glob("*.md"))),
                  "active": "2-6-1", "ready_for_1_to_1": False}))
