"""Artifact consistency audit; not a gameplay or 1:1 acceptance test."""
import json
import re
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent.parent
out = root / "outputs"
data = json.loads((out / "levels.json").read_text())
md = (out / "level-spec.md").read_text()
sources = (out / "sources.md").read_text()
levels = data["levels"]
extra = data["extra_content_observations"]
expected = set()
for chapter, doors in [(1,16),(2,14),(3,16)]:
    for door in range(1,doors+1):
        stages = ["final"] if (chapter,door) in [(2,14),(3,8)] else range(1,6)
        expected.update(f"{chapter}-{door}-{stage}" for stage in stages)
assert {x["id"] for x in levels} == expected
assert len(levels) == len(expected) == 222
assert len(extra) == len({x["id"] for x in extra}) == 30
assert all(x["spec_status"] in ("video_partial", "poki_live_mechanic_and_solution") for x in levels)
assert all(not x["ready_for_1_to_1"] for x in levels + extra)
assert data["meta"]["verified_total_levels"] is None
assert data["meta"]["ready_for_1_to_1_count"] == 0
headings = Counter(re.findall(r"^#### ([^：\s]+)：",md,re.M))
for x in levels + extra:
    assert headings[x["id"]] == 1, x["id"]
    assert x["layout"]["relative_description"], x["id"]
    assert x["mechanics"] and x["solution_steps"], x["id"]
    e = x["evidence"][0]
    assert e["source_id"] in sources
    assert 0 <= e["time_start_sec"] <= e["time_end_sec"], x["id"]
    assert e["time_end_sec"] <= {1:1463,2:1790,3:1858}[x["chapter"]], x["id"]
    assert f'?t={e["time_start_sec"]}' in e["url"], x["id"]
text = [x for x in levels if x.get("source_solution_quote")]
assert len(text) == 50
assert all(any(e["source_id"] == "S16" for e in x["evidence"]) for x in text)
live = json.loads((root / "research/poki-live-observations.json").read_text())
observed_wins = set()
for x in levels:
    evidence = [e for e in x["evidence"] if e.get("source_id") == "POKI-LIVE"
                and e.get("original_success_observed") is True]
    if not evidence:
        continue
    observation = next((o for o in live["levels"] if o["id"] == x["id"]), None)
    assert observation and observation["original_success_observed"] is True, x["id"]
    for e in evidence:
        assert e["source_id"] in sources, x["id"]
        assert e["build_id"] == live["build_id"], x["id"]
        assert e["screenshots"], x["id"]
        assert all((root / p).is_file() for p in e["screenshots"]), x["id"]
    observed_wins.add(x["id"])
assert {o["id"] for o in live["levels"] if o.get("original_success_observed")} == observed_wins, \
    "Every observed live win needs matching build and saved screenshots in the raw manifest"
assert all(x["id"] in observed_wins for x in levels if x["spec_status"] == "poki_live_mechanic_and_solution"), \
    "A live-verified status requires an actual observation and matching saved build evidence"
assert all(x["win_condition"].startswith("未核实") for x in levels
           if x["id"] not in observed_wins
           and x["id"] not in ("1-16-5","2-14-final","3-8-final","3-16-5"))
assert "旧承载描述撤回" in md
assert "按左键移动，钉子会向上移动" in md
report = {
    "retrieved_at":live["observed_at"],
    "ordinary_working_slots":len(levels),
    "chapter_counts":dict(Counter(str(x["chapter"]) for x in levels)),
    "extra_observation_segments":len(extra),
    "independent_text_quotes_retained":len(text),
    "live_wins_with_matching_build_and_screenshots":len(observed_wins),
    "spec_status_counts":dict(Counter(x["spec_status"] for x in levels)),
    "verified_total_levels":None,
    "ready_for_1_to_1":0,
    "checks_passed":["unique expected working IDs", "markdown coverage",
                     "source and time bounds", "text evidence retained",
                     "unverified wins preserved outside observed live evidence",
                     "live wins matched to build and saved screenshots", "withdrawn claims corrected"],
    "verification_limit":"文件一致性核验，不是游戏运行、按键/碰撞实测或双独立全量计数通过。",
    "files":{n:(out/n).stat().st_size for n in ("level-spec.md","levels.json","sources.md")}
}
(root / "research" / "artifact-audit.json").write_text(
    json.dumps(report,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(report,ensure_ascii=False))
