"""Register only source passage + current browser outcomes, with exact limits."""
import collections
import hashlib
import json
import re
import subprocess
from pathlib import Path

RESEARCH = Path(__file__).resolve().parent
ROOT = RESEARCH.parents[1]
REPLICA = ROOT / "only-one-door-replica"
TESTS = REPLICA / "tests"
WIKI = ROOT.parent / "code-wiki"
read = lambda p: json.loads(p.read_text())
def write(p, value):
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

main = read(TESTS / "poki-part-two-projectile-browser-main.json")["results"]
negative = read(TESTS / "poki-part-two-projectile-browser-negative.json")["results"]
chain = read(TESTS / "poki-part-two-projectile-browser-continuous.json")["results"][0]
comparison = read(TESTS / "poki-part-two-projectile-comparison.json")
assert len(main) == 5 and all(r["end"] == "won" for r in main)
assert [s["id"] for s in chain["stages"]] == [f"2-7-{i}" for i in range(1,6)]
assert all(s["end"] == "won" for s in chain["stages"]) and chain["successor"] == "2-8-1"
expected = {"straight":"dead","early-lower":"dead","direct-wall":"dead","old-gap":"dead",
            "false-gap":"playing","old-door":"dead","early-button":"dead",
            "no-stair-jumps":"dead","wrong-button":"playing","skip-third":"dead","central-pad":"dead"}
assert len(negative) == len(expected)
for r in negative:
    assert r["end"] == expected[r["variant"]], r["variant"]
    reset = r["reset"]
    assert reset["fromTestedRoom"] and reset["beforeTime"] > 0
    assert reset["time"] == 0 and not reset["shots"] and not reset["sequence"]
    assert not reset["impacts"] and not any(reset["events"])
    assert reset["player"] == reset["spawn"] and reset["platforms"] == reset["sourcePlatforms"]
    final = r["stages"][-1]["frames"][-1]
    if r["variant"] == "false-gap":
        assert 714 <= final["player"]["x"] <= 750 and final["player"]["y"] == 258
        assert final["player"]["onGround"]
    if r["variant"] == "wrong-button":
        assert final["sequence"] == 0
assert len(comparison["results"]) == 5
assert all(r["solid_mask_differences"] == 0 for r in comparison["results"])
assert (TESTS / "poki-part-two-projectile-all-routes-final.log").read_text().rstrip().endswith("passed 222 / 222")
runtime = json.loads(subprocess.check_output(["node","-e",
    "const l=require('./outputs/js/levels');console.log(JSON.stringify({refs:l.filter(x=>x.reference).length,total:l.length,levels:l.filter(x=>/^2-7-/.test(x.id))}));"],
    cwd=REPLICA,text=True))
pending = "第七组五关原作通过、本地浏览器主路和五关连续链通过；初始蓝色地形像素核对通过。第一关用独立后继确认通过，第五关出口为两段无重置续接；整组原作单段、射击时序和转向、精确碰撞、动态原生像素、门/角色轮廓、HUD、手机仍待核，精确1:1未通过。继续第八组与主线余关。"
catalog_path = ROOT / "only-one-door-reverse/outputs/levels.json"
catalog = read(catalog_path)
audit_path = RESEARCH / "poki-live-observations.json"
audit = read(audit_path)
evidence_names = {
    "browser":"poki-part-two-projectile-browser-main.json",
    "counterexamples":"poki-part-two-projectile-browser-negative.json",
    "continuous":"poki-part-two-projectile-browser-continuous.json",
    "pixel_comparison":"poki-part-two-projectile-comparison.json"
}
ids = [f"2-7-{i}" for i in range(1,6)]
for stage, level in enumerate(runtime["levels"],1):
    source_path = RESEARCH / f"poki-part-two-seventh-{stage}-source.json"
    source = read(source_path)
    assert source.get("original_success_observed") or source.get("source_passed")
    if stage == 1:
        source["single_capture_complete"] = False
    for item in source["files"]:
        assert hashlib.sha256((RESEARCH / item["file"]).read_bytes()).hexdigest() == item["sha256"]
    source.update(original_success_observed=True,replica_rebuilt=True,replica_browser_success=True,
                  replica_passed=True,replica_success_recording_complete=True,ready_for_1_to_1=False,
                  pending=pending,evidence={k:"../../only-one-door-replica/tests/"+v for k,v in evidence_names.items()})
    write(source_path,source)
    observations = source.get("observations",source.get("observed"))
    solution = source.get("original_solution") or [
        "借左上虚线台避开上道齐射，往返触发炮口后等弹体清空。",
        "从右侧缺口落下，跳到下层按钮触发三发向右弹丸。",
        "等弹到门前墙处，向左跳过弹丸，再折返跟弹入门。"
    ]
    target = next(l for l in catalog["levels"] if l["id"] == level["id"])
    target.update(spec_status="poki_live_mechanic_and_solution",
        numbering_status="part_two_seventh_visible_progress_confirmed",door_theme=level["name"],
        source_version="Poki build "+audit["build_id"],
        layout={"coordinate_system":"960x540 frozen visible pixels; collision and native dynamics pending",
                "spawn":level["spawn"],"door":level["door"],"geometry":level["platforms"],
                "relative_description":level["name"],
                "reconstructed_entities":{key:level.get(key,[]) for key in
                    ["projectileEmitters","launchPads","sensors","pits"]}},
        mechanics=[{"description":o,"basis":source["method"]} for o in observations],
        solution_steps=solution,ready_for_1_to_1=False,unverified=[pending],
        win_condition="Original visible successor retained; current browser win and automatic seventh-to-eighth chain confirmed.")
    kind = "source_projectile_and_browser"
    target["evidence"] = [e for e in target["evidence"] if e.get("kind") != kind] + [{
        "source_id":"POKI-LIVE","url":audit["target_url"],"build_id":audit["build_id"],"kind":kind,
        "original_success_observed":True,"single_capture_complete":source.get("single_capture_complete",True),
        "screenshots":[item["file"] if item["file"].startswith("research/") else "research/"+item["file"]
                       for item in source["files"] if item["file"].endswith(".png")],
        "files":[f"research/poki-part-two-seventh-{stage}-source.json",
                 "../only-one-door-replica/tests/poki-part-two-projectile-browser-main.json"]}]
    audit["levels"] = [s for s in audit["levels"] if s["id"] != level["id"]] + [source]
statuses = dict(collections.Counter(l["spec_status"] for l in catalog["levels"]))
counts = {"canonical":statuses["poki_live_mechanic_and_solution"],"reference":runtime["refs"],"local_routes":runtime["total"]}
assert counts == {"canonical":114,"reference":115,"local_routes":222}, counts
catalog["meta"]["counts_by_status"] = statuses
note = "2026-11-25：第七弹体组五关按原作实玩重建，浏览器主路、11条对照路线、R和五关连续链通过；114条已核来源、115个reference、222条本地路线；精确1:1未通过。"
if note not in catalog["meta"]["revision_notes"]:catalog["meta"]["revision_notes"].append(note)
write(catalog_path,catalog)
audit["active_audit"] = {"id":"2-8-1","status":pending}
audit["observed_at"] = "2026-11-25"
audit["replica_verification"]["current_all_routes"] = "../../only-one-door-replica/tests/poki-part-two-projectile-all-routes-final.log"
write(audit_path,audit)
checkpoint_path = RESEARCH / "poki-part-two-seventh-checkpoint.json"
checkpoint = read(checkpoint_path)
checkpoint.update(active="2-8-1",phase="seventh-browser-complete-continue-eighth",
    source_passed=ids,replica_passed=ids,counts=counts,ready_for_1_to_1=False,
    continuous_successor="2-8-1",remaining=pending,
    local_evidence=evidence_names,source_fifth_single_capture_complete=False)
checkpoint["current_local"] = {"task_space":4,"page":"p8","url":"http://127.0.0.1:8775/",
    "state":"Current browser main and five-room continuous chain passed; eighth replica remains placeholder."}
checkpoint["quality"]["build"] = {
    "first_round":"Initial runtime checks found missed spring contacts, unsafe projectile jumping, moving gaps cutting later floors, and observer conditions waiting after landing.",
    "comparison":"Frozen original trajectories distinguish finite initial volleys, instantaneous bounded-depth gap swap, invisible support and springs touching the body from either direction. Independent PNG masks compare drawing separately from collision and timing.",
    "revision":"Replace all five saw placeholders with projectile lifecycle, repeat ground buttons, shot impacts, fake floor drawing, sequence walls and multi-level launch pads.",
    "second_round":"Current browser five main wins,11 counterexamples including two supported non-winning states,R restoration from tested rooms,five-room automatic chain and222 local routes pass. Initial drawing masks match; exact projectile steering and timing remain reconstructed."
}
write(checkpoint_path,checkpoint)
manifest_path = RESEARCH / "poki-part-two-seventh-observation-manifest.json"
manifest = read(manifest_path)
assert isinstance(manifest,list)
for entry in manifest:
    assert hashlib.sha256((RESEARCH / entry["file"]).read_bytes()).hexdigest() == entry["sha256"]
current = "第七弹体组五关原作通过且本地浏览器重建通过；五关连续进入第八组。累计114条已核来源、115个reference、222条本地路线；11条对照路线、R复位与五张初始蓝色地形像素核对已通过。第一关以独立后继确认、第五关为两段续接；射击/追踪参数、精确碰撞、动态像素、HUD、真实总数和手机待核，精确1:1未通过。"
heading = "### 2026-11-25 · 第七弹体组重建与实玩"
link = "[第七组来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-seventh-checkpoint.json)"
for path in WIKI.glob("*.md"):
    lines = path.read_text().splitlines()
    lines[2] = current+" "+link
    text = "\n".join(lines)+"\n"
    if heading not in text:
        text += "\n"+heading+"\n\n"+current+" "+link+"\n"
        notes = {
            "README.md":"第七组已替换五个锯齿占位。第八组本地仍为占位，应继续原作实玩取证。",
            "01-architecture.md":"index.html 先加载 part-two-projectile-pixels.js、part-two-projectiles.js 和 projectiles.js，再加载关卡与核心运行时。",
            "02-runtime.md":"projectiles.js 管理弹丸、发射器、命中削墙、按钮顺序与弹板接触；core.js 在原动画步内调用其 step/interact/hazards。重复按钮通过 resetOnLeave 按接触边缘触发，show 会恢复接触状态。",
            "03-level-data.md":"part-two-projectiles.js 含五关数据：双层三发拆墙、反复削墙与再生障碍、换位缺口与假地板、追踪弹和虚线台、左右左按钮与中央高门。原始像素由 extract-seventh-pixels.py 从冻结 PNG 提取。",
            "04-running-and-testing.md":"运行 node tests/play.js 检查222条路线；poki-part-two-projectile-browser.mjs 用浏览器动画循环内的键盘事件验收，包含11条对照路线、R和自动连续链。poki-part-two-projectile-compare.py 独立核对五张初始蓝色像素掩码，排除门轮廓，不能替代完整画面或碰撞验收。",
            "05-research-and-release.md":"poki-part-two-seventh-1..5-source.json 保留原作按键与可见画面。第一关原记录误把出口转场标为 dead，独立后继证实通过；第五关出口由两段续接确认。没有将原始失败标记改成成功，也没有发布。"
        }
        text += "\n"+notes[path.name]+"\n"
    path.write_text(text)
for name in ["poki-baseline.md","level-spec.md","sources.md"]:
    path = ROOT / "only-one-door-reverse/outputs" / name
    text = path.read_text()
    if heading not in text:path.write_text(text.rstrip()+"\n\n"+heading+"\n\n"+current+
        "\n\n[第七组证据](../research/poki-part-two-seventh-checkpoint.json)\n")
for path in WIKI.glob("*.md"):
    for link in re.findall(r"\]\(([^)]+)\)",path.read_text()):
        if "://" not in link and not link.startswith("#"):
            assert (path.parent/link.split("#")[0]).exists(),(path,link)
files = ["outputs/js/core.js","outputs/js/render.js","outputs/js/levels.js",
         "outputs/js/projectiles.js","outputs/js/part-two-projectiles.js",
         "outputs/js/part-two-projectile-pixels.js","outputs/index.html"]
write(RESEARCH / "poki-part-two-seventh-registration.json",{
    "counts":counts,"active":"2-8-1","ready_for_1_to_1":False,"evidence":evidence_names,
    "wiki_pages":len(list(WIKI.glob("*.md"))),
    "build_hashes":{name:hashlib.sha256((REPLICA/name).read_bytes()).hexdigest() for name in files}})
print(json.dumps({"counts":counts,"active":"2-8-1","wiki_pages":6,"ready_for_1_to_1":False}))
