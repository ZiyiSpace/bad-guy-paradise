"""Register only after current browser routes, retry, pixels and regressions pass."""
import collections
import json
import math
import re
import shutil
import subprocess
from pathlib import Path

from compare_fifth_plank import compare

root = Path(__file__).resolve().parents[2]
research = root / "only-one-door-reverse/research"
replica = root / "only-one-door-replica"
wiki = root.parent / "code-wiki"


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


browser = read(replica / "tests/poki-part-two-plank-browser.json")
assert [(r["mode"], r["end"], r["cause"]) for r in browser["results"]] == [
    ("main", "won", ""), ("straight", "dead", "fall"), ("passive", "dead", "saw"),
    ("no-return-dodge", "dead", "saw")]
assert browser["results"][0]["completed"]
for result in browser["results"]:
    assert result["frames"] and all(math.isfinite(f["time"]) for f in result["frames"])
    assert all((replica / "tests" / name).exists() for name in result["images"].values())
    if result["mode"] in ["passive", "no-return-dodge"]:
        last = result["frames"][-1]
        p = last["player"]
        nearest = min((s for s in last["saws"] if s["alive"]),
                      key=lambda s: math.hypot(s["x"] - p["x"] - p["w"] / 2,
                                              s["y"] - p["y"] - p["h"] / 2))
        assert nearest["id"] == ("lower-right" if result["mode"] == "passive" else "upper-middle")
retry = read(replica / "tests/poki-part-two-plank-retry.json")
assert len(retry) == 4 and all(r["time"] == 0 and not any(r["events"]) for r in retry)
assert Path("/tmp/plank-all-routes.log").read_text().rstrip().endswith("passed 222 / 222")
assert "fidelity checks passed:" in Path("/tmp/plank-shared.log").read_text()
pixels = compare()
for name in ["browser", "all-routes", "shared"]:
    shutil.copyfile("/tmp/plank-" + name + ".log",
                    replica / "tests" / ("poki-part-two-plank-" + name + ".log"))

source_path = research / "poki-part-two-fourth-fifth-source-checkpoint.json"
stage = read(source_path)
assert stage["original_success_observed"] and stage["original_success_recording_complete"]
assert all((research / name).exists() for name in stage["evidence"])
pending = ("原作通路已按三段连续录像记录。本地完整路线、直走跌落、被动乘板撞下右齿轮、"
           "不躲反追撞中齿轮及四次R通过，222路线与共享回归通过。初态长板掩码匹配；"
           "动态图仅按相近状态比较。精确轨迹、角速、触发、滑落摩擦、齿轮轮廓、角色、门、HUD和手机仍未核验。")
stage.update(replica_rebuilt=True, replica_browser_success=True, ready_for_1_to_1=False, pending=pending,
             browser="../../only-one-door-replica/tests/poki-part-two-plank-browser.json",
             retry="../../only-one-door-replica/tests/poki-part-two-plank-retry.json",
             pixels="poki-part-two-plank-pixels.json")
stage["measurement_correction"] = {
    "source": "poki-live/part-two-fourth-door-raw/poki4-stage5-short-return-dodge.json",
    "left_gear": "Frames 399..457 show radius about 18→75 at about 30px/s; 458..464 shrink rapidly to disappearance. Earlier radius90/immediate-hide candidate replaced.",
    "passive_rider": "Visible no-input rider moves down the slope relative to the translating plank. Optional sine-based slope drift reconstructs this; exact contact friction remains unknown."
}
stage["reconstruction_candidates"].update(
    initial_angular_speed=30, slope_drift_coefficient=40, left_gear_radii=[18, 75, 0],
    left_gear_grow_speed=30, left_gear_shrink_speed=300,
    status="Current local browser main/failure routes pass; rates and triggering remain reconstructed.")
write(source_path, stage)
write(research / "poki-part-two-rotation-5-source.json", stage)

catalog_path = root / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
target = next(l for l in catalog["levels"] if l["id"] == "2-4-5")
target.update(numbering_status="part_two_fourth_door_confirmed", spec_status="poki_live_mechanic_and_solution",
              door_theme=stage["name"],
              layout={"coordinate_system": "960x540 visible pixels; dynamics reconstructed",
                      "geometry": stage["initial_geometry"], "relative_description": stage["name"]},
              mechanics=[{"description": s, "basis": "Ordinary input and visible source pixels"}
                         for s in stage["mechanic"]],
              solution_steps=stage["successful_visible_input_route"],
              fail_conditions=[s["cause"] for s in stage["source_failure_routes"]],
              win_condition="Source gate passage, victory transition and stable map recorded; current local browser passage observed.",
              unverified=[pending], ready_for_1_to_1=False)
target["evidence"] = [e for e in target["evidence"] if e.get("kind") != "source_plank_and_browser"] + [{
    "kind": "source_plank_and_browser", "source_id": "POKI-LIVE", "url": stage["source_url"],
    "original_success_observed": True, "files": ["research/poki-part-two-rotation-5-source.json",
        "research/poki-part-two-plank-pixels.json", "../only-one-door-replica/tests/poki-part-two-plank-browser.json"]}]
status_counts = dict(collections.Counter(l["spec_status"] for l in catalog["levels"]))
refs = int(subprocess.check_output(["node", "-e",
    "console.log(require('./outputs/js/levels').filter(l=>l.reference).length)"], cwd=replica))
counts = {"canonical_source_and_local_routes": status_counts["poki_live_mechanic_and_solution"],
          "reference_implementations": refs, "actual_runtime_routes": 222, "additional_original_only_routes": 0}
assert counts["canonical_source_and_local_routes"] == 99 and refs == 100
current = ("Part II第四门五关原作与本地实玩通过；累计99条来源/本地主路、100个reference、222条本地路线。"
           "第五关已重建长板绕行与齿轮移位反追，一主路、三失败路线、四次R通过。继续原作后续主线；"
           "动态精确1:1、真实总数、HUD和手机未核验。")
active = {"id": "part-two-next-unverified-door", "original_success_observed": False, "replica_rebuilt": False,
          "state": "Original is on chapter II map after fourth-door victory. Enter the next selected door through ordinary input and verify its room before numbering.",
          "remaining": "继续原作全部后续主线；之后补Balls首关、16-1连续来源、动态参数、地图脸/真实总数、HUD和手机。"}
catalog["meta"]["counts_by_status"] = status_counts
if current not in catalog["meta"]["revision_notes"]:
    catalog["meta"]["revision_notes"].append(current)
write(catalog_path, catalog)

checkpoint = read(research / "poki-part-two-fourth-door-checkpoint.json")
checkpoint["stages"] = [s for s in checkpoint["stages"] if s["id"] != stage["id"]] + [stage]
checkpoint.update(counts=counts, active_entry=active)
checkpoint["quality_plank"] = {
    "first_round": "Initial complete route and four browser modes passed; source PNG/record comparison found wrong early gear removal and missing passive downhill movement.",
    "comparison": "Visible relative rider movement distinguishes downhill drift from simply enlarging a collision radius. Source frames measure slow growth followed by rapid shrink. Position-based recentering replaces fixed waits.",
    "second_round": "Revised browser main, three obstacle-specific failure routes and four R pass; all 222 routes and shared checks pass. PNG initial board matches; dynamic comparison is state-only and exact motion remains unverified."
}
write(research / "poki-part-two-fourth-door-checkpoint.json", checkpoint)
continuation = read(research / "poki-second-door-continuation-checkpoint.json")
continuation["completed_part_two_rotations"].update(ids=["2-4-" + str(i) for i in range(1, 6)], **counts)
continuation["next_source_entry"] = active
continuation["remaining"][0] = active["remaining"]
write(research / "poki-second-door-continuation-checkpoint.json", continuation)
audit = read(research / "poki-live-observations.json")
audit["levels"] = [s for s in audit["levels"] if s["id"] != stage["id"]] + [stage]
audit["active_audit"] = active
audit["replica_verification"].update(part_two_plank_browser=stage["browser"], part_two_plank_pixels=stage["pixels"],
                                    current_all_routes="../../only-one-door-replica/tests/poki-part-two-plank-all-routes.log")
write(research / "poki-live-observations.json", audit)
artifact = read(research / "artifact-audit.json")
artifact.update(spec_status_counts=status_counts, live_wins_with_matching_build_and_screenshots=99)
write(research / "artifact-audit.json", artifact)

heading = "### 2026-11-25 · 移动长板与齿轮反追"
link = "[第五关来源与实玩证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-rotation-5-source.json)"
for path in wiki.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current + " " + link
    text = "\n".join(lines) + "\n"
    if heading not in text:
        text += "\n" + heading + "\n\n" + current + " " + link + "\n\n" + pending + "\n"
    path.write_text(text)
baseline = root / "only-one-door-reverse/outputs/poki-baseline.md"
text = baseline.read_text()
if heading not in text:
    baseline.write_text(text.rstrip() + "\n\n" + heading + "\n\n" + current +
                        "\n\n[第五关证据](../research/poki-part-two-rotation-5-source.json)\n")
links, broken = 0, []
for path in wiki.glob("*.md"):
    for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" in url or url.startswith("#"):
            continue
        links += 1
        if not (path.parent / url.split("#")[0]).exists():
            broken.append((str(path), url))
assert not broken, broken
write(research / "poki-part-two-plank-registration.json",
      {"counts": counts, "wiki_links": links, "broken_links": broken,
       "comparisons": pixels["comparisons"], "next": active, "ready_for_1_to_1": False})
print(json.dumps({"counts": counts, "wiki_links": links, "next": active["id"]}, ensure_ascii=False))
