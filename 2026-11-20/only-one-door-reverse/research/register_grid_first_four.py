"""Register only the four source-recorded and browser-played grid stages."""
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


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


browser = read(REPLICA / "tests/poki-part-two-grid-browser.json")
negative = read(REPLICA / "tests/poki-part-two-grid-browser-negative.json")
retry = read(REPLICA / "tests/poki-part-two-grid-retry.json")
negative_retry = read(REPLICA / "tests/poki-part-two-grid-retry-negative.json")
continuous = read(REPLICA / "tests/poki-part-two-grid-continuous.json")
release = read(REPLICA / "tests/poki-part-two-grid-release.json")
pixels = read(REPLICA / "tests/poki-part-two-grid-pixel-comparison.json")
assert [(x["id"], x["end"], x["completed"]) for x in browser["results"]] == [
    (f"2-5-{i}", "won", True) for i in range(1, 5)]
assert [(x["mode"], x["end"], x["cause"]) for x in negative["results"]] == [
    ("above-door", "dead", "crusher"), ("skip-gap-return", "playing", ""),
    ("no-drop-retreat", "dead", "crush"), ("center-bait", "dead", "saw"),
    ("start-left", "dead", "spike"), ("late-door", "dead", "spike"),
    ("middle-left-twice", "won", "")]
assert len(retry) == 4 and len(negative_retry) == 7
assert all(x["time"] == 0 and not x["target"] and not x["groups"] and not any(x["events"])
           and not any(x["portals"]) for x in retry + negative_retry)
assert len(continuous["stages"]) == 4 and all(x["end"] == "won" for x in continuous["stages"])
assert continuous["successor"] == "2-5-5"
assert release["end"][0] - release["start"][0] == 36 and release["released"][0] < release["end"][0]
assert all(x["solid_mask_differences"] == 0 for x in pixels["results"])
assert (REPLICA / "tests/poki-part-two-grid-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
manifest_path = RESEARCH / "poki-part-two-grid-source-manifest.json"
manifest = read(manifest_path)
raw = RESEARCH / "poki-live/part-two-fifth-door-raw"
for filename, expected in manifest["files"].items():
    assert hashlib.sha256((raw / filename).read_bytes()).hexdigest() == expected, filename
runtime = json.loads(subprocess.check_output([
    "node", "-e", "const l=require('./outputs/js/levels.js');console.log(JSON.stringify({"
    "references:l.filter(x=>x.reference).length,total:l.length,"
    "grid:l.filter(x=>x.gridMovement).map(x=>({id:x.id,name:x.name,spawn:x.spawn,door:x.door}))}));"
], cwd=REPLICA, text=True))
audit_path = RESEARCH / "poki-live-observations.json"
audit = read(audit_path)
catalog_path = ROOT / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
pending = "前四关来源与本地连续通关已通过；第五关仅观察到键盘控制脚下方块，横移不携带角色，尚未原作通关或重建。36px步进时速、机关精确触发/速度、碰撞、HUD、真实总数与手机仍待核验。"
for i in range(1, 5):
    path = RESEARCH / f"poki-part-two-grid-{i}-source.json"
    source = read(path)
    level = next(x for x in runtime["grid"] if x["id"] == source["id"])
    assert source["original_success_observed"] and source["original_success_recording_complete"]
    source.update(name=level["name"], replica_rebuilt=True, replica_browser_success=True,
                  replica_success_recording_complete=True, ready_for_1_to_1=False,
                  browser="../../only-one-door-replica/tests/poki-part-two-grid-browser.json",
                  negative_browser="../../only-one-door-replica/tests/poki-part-two-grid-browser-negative.json",
                  retry="../../only-one-door-replica/tests/poki-part-two-grid-retry.json",
                  continuous="../../only-one-door-replica/tests/poki-part-two-grid-continuous.json",
                  static_pixels="../../only-one-door-replica/tests/poki-part-two-grid-pixel-comparison.json",
                  pending=pending)
    write(path, source)
    audit["levels"] = [x for x in audit["levels"] if x["id"] != source["id"]] + [source]
    target = next(x for x in catalog["levels"] if x["id"] == source["id"])
    target.update(spec_status="poki_live_mechanic_and_solution",
                  numbering_status="purple_part_two_fifth_door_confirmed",
                  door_theme=level["name"],
                  layout={"coordinate_system": "960x540 visible pixels; 36px committed grid steps, rates reconstructed",
                          "spawn": level["spawn"], "door": level["door"],
                          "geometry": "Frozen PNG cell sampling plus 3px stair/spike silhouettes",
                          "relative_description": level["name"]},
                  mechanics=[{"description": x, "basis": source["method"]} for x in source["observations"]],
                  solution_steps=["Recorded original uninterrupted route and native local automatic passage chain."],
                  win_condition="Original passage and current browser passage both observed.",
                  unverified=[pending], ready_for_1_to_1=False)
    kind = "source_grid_and_browser"
    target["evidence"] = [x for x in target["evidence"] if x.get("kind") != kind] + [{
        "source_id": "POKI-LIVE", "url": source["source_url"], "kind": kind,
        "original_success_observed": True,
        "files": [f"research/poki-part-two-grid-{i}-source.json",
                  "../only-one-door-replica/tests/poki-part-two-grid-browser.json",
                  "../only-one-door-replica/tests/poki-part-two-grid-continuous.json"]}]
status_counts = dict(collections.Counter(x["spec_status"] for x in catalog["levels"]))
counts = {"canonical": status_counts["poki_live_mechanic_and_solution"],
          "reference": runtime["references"], "local_routes": runtime["total"]}
assert counts == {"canonical": 103, "reference": 104, "local_routes": 222}, counts
checkpoint = {
    "active": "2-5-5", "source_passed": [f"2-5-{i}" for i in range(1, 5)],
    "replica_passed": [f"2-5-{i}" for i in range(1, 5)], "counts": counts,
    "browser_main_wins": 4, "counterexample_checks": 7, "browser_resets": 11,
    "continuous_successor": continuous["successor"], "release_committed_pixels": 36,
    "static_masks": pixels["results"], "frozen_raw_sha256_checked": len(manifest["files"]),
    "ready_for_1_to_1": False,
    "quality": {
        "first_round": "Frozen source routes, repeated 36px stops and release completion; deterministic route check.",
        "comparison": "Grid commitment versus hover/jump; source per-pixel wall masks exposed top-room and stair silhouette mistakes.",
        "revision": "Restore open top cells, separate gear pixels from walls, source 3px silhouettes and shared middle portal use counter.",
        "second_round": "Current native browser four main wins, seven counterexamples/alternative sequence, eleven R resets, one continuous automatic chain, partial-key-release check and 222/222 routes.",
    },
    "remaining": pending,
}
write(RESEARCH / "poki-part-two-grid-checkpoint.json", checkpoint)
manifest.update(replica_rebuilt=False, replica_rebuilt_ids=checkpoint["replica_passed"],
                replica_browser_success_ids=checkpoint["replica_passed"],
                local_checkpoint="poki-part-two-grid-checkpoint.json")
write(manifest_path, manifest)
fifth_path = RESEARCH / "poki-part-two-grid-5-source.json"
fifth = read(fifth_path)
fifth["replica_pending_in_this_door"] = ["2-5-5"]
fifth["replica_passed_in_this_door"] = checkpoint["replica_passed"]
fifth["remaining"] = pending + "继续后续主线，最后补Balls首关、16-1连续来源与手机。"
write(fifth_path, fifth)
audit["active_audit"] = fifth
audit["replica_verification"].update(part_two_grid_checkpoint="poki-part-two-grid-checkpoint.json",
                                    current_all_routes="../../only-one-door-replica/tests/poki-part-two-grid-all-routes.log")
write(audit_path, audit)
catalog["meta"]["counts_by_status"] = status_counts
note = "2026-11-25：Part II第五门前四关原作和本地连续实玩通过，103条已核来源、104个reference、222条本地路线；第五关继续实玩，精确1:1未通过。"
if note not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(note)
write(catalog_path, catalog)
artifact_path = RESEARCH / "artifact-audit.json"
artifact = read(artifact_path)
artifact.update(spec_status_counts=status_counts, live_wins_with_matching_build_and_screenshots=counts["canonical"])
write(artifact_path, artifact)
current = "Part II第五门前四关原作与本地连续实玩通过；累计103条已核来源/本地主路、104个reference、222条本地路线。四条主路、七个反例/替代路线、十一回R和36px松键整格完成已核验。初态静态墙体在列明排除区外像素一致；第五关、动态精确1:1、真实总数、HUD和手机仍待核验。"
link = "[格子门来源与实玩证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-grid-checkpoint.json)"
heading = "### 2026-11-25 · 格子门前四关重建与连续实玩"
for path in WIKI.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n\n运行模块：`part-two-grid.js` 与冻结PNG生成的 `part-two-grid-geometry.js`。核心新增整格承诺步进、地图阶段替换和共享传送使用计数；不用普通跳跃模拟格子移动。第五关旧占位实现尚未替换，222路线通过不能证明其原作对应性。\n"
    path.write_text(text)
for name in ["poki-baseline.md", "level-spec.md", "sources.md"]:
    path = ROOT / "only-one-door-reverse/outputs" / name
    text = path.read_text()
    if heading not in text:
        path.write_text(text.rstrip() + "\n\n" + heading + "\n\n" + current +
                        "\n\n[来源、运行与剩余差距](../research/poki-part-two-grid-checkpoint.json)\n")
broken = []
for path in WIKI.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" not in url and not url.startswith("#") and not (path.parent / url.split("#")[0]).exists():
            broken.append((str(path), url))
assert not broken, broken
print(json.dumps({"counts": counts, "frozen_raw_files": len(manifest["files"]),
                  "wiki_pages": len(list(WIKI.glob("*.md"))), "active": "2-5-5", "ready_for_1_to_1": False}))
