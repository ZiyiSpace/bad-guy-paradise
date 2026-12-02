"""Persist four completed original audits; keep stage five explicitly unfinished."""
import json
import re
import shutil
from pathlib import Path

root = Path(__file__).resolve().parents[3]
reverse = root / "2026-11-20/only-one-door-reverse"
replica = root / "2026-11-20/only-one-door-replica"
browser = json.loads((replica / "tests/poki-dots-browser.json").read_text())
assert all(r["end"] == "won" for r in browser["results"])
assert (replica / "tests/poki-dots-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
assert "fidelity checks passed" in (replica / "tests/poki-dots-fidelity-final.log").read_text()
shots = reverse / "research/poki-live"
records = [
    {
        "id": "1-4-1", "name": "坑里圆点诱人回头", "floor": 288, "spawn": {"x": 186, "y": 259},
        "door": {"x": 750, "y": 252, "w": 36, "h": 36},
        "geometry": "无外墙，整宽平台顶288、厚108；圆点中心300..660每36一颗，中心高度270。",
        "mechanic": "接近倒数第二颗时606..642开窄坑，最后一颗移回坑上方，坑内再出现三颗圆点，形成竖列。",
        "solution": ["在坑前向右跳，落到右平台。", "不回头收集坑上和坑内剩余圆点，直接进右门。"],
        "old_error": "旧稿把可收集圆点替成两个致死锯齿和一块塌落地面。",
        "files": ["poki4-door1-original-spawn", "poki4-1-near-last", "poki4-1-blind-collect", "poki4-1-blind-outcome", "poki4-1-landed-right", "poki4-1-exit-confirmed", "poki4-2-original-spawn"],
    },
    {
        "id": "1-4-2", "name": "最后两颗承重圆点消失", "floor": 252, "spawn": {"x": 186, "y": 223},
        "door": {"x": 750, "y": 216, "w": 36, "h": 36},
        "geometry": "平台0..282与606..960，顶252、厚108；九个圆点中心300..588，高234，圆点上的角色比平台上高约28。",
        "mechanic": "圆点排可承重，直接走会被第一颗侧面挡住；最后两颗在接近时消失，普通持续走会落坑。",
        "solution": ["从左平台起跳到圆点排，沿前七颗走。", "在末两颗消失前提前跳，落到右平台进门。"],
        "old_error": "旧稿仅有四块80宽圆台和一个无依据的门前锯齿。",
        "files": ["poki4-2-original-spawn", "poki4-2-on-dots", "poki4-2-late-dots", "poki4-2-walk-end-outcome", "poki4-2-crossed", "poki4-2-exit", "poki4-3-original-spawn"],
    },
    {
        "id": "1-4-3", "name": "高处圆点让中段整块掉落", "floor": 252, "spawn": {"x": 186, "y": 223},
        "door": {"x": 750, "y": 216, "w": 36, "h": 36},
        "geometry": "整宽平台顶252、厚108；十一颗圆点中516这一颗抬到198，其余中心高度234。",
        "mechanic": "跳起来碰高处那颗，中段210..750整块地板会下沉并掉出画面；沿地面跑不会碰它。",
        "solution": ["沿地面持续向右，收集低处圆点。", "留下高处圆点，直接进门。"],
        "old_error": "旧稿拆成六块逐个坍塌的圆台，缺少高点诱饵和整段地板掉落。",
        "files": ["poki4-3-original-spawn", "poki4-3-midway", "poki4-3-jump-dot-outcome", "poki4-3-high-dot-failure", "poki4-3-straight-exit", "poki4-3-exit-confirmed", "poki4-4-clean-initial"],
    },
    {
        "id": "1-4-4", "name": "最后一颗圆点向右逃开", "floor": 252, "spawn": {"x": 66, "y": 223},
        "door": {"x": 858, "y": 216, "w": 36, "h": 36},
        "geometry": "左平台0..354，右平台606..960，顶252；三颗圆点中心408、480、552，高234。",
        "mechanic": "三颗圆点提供窄落脚位置，接触后圆点不可见但支持仍在。最后一颗在接近时移到588，同样长度的第三跳会落空。",
        "solution": ["跳到第一、第二颗的窄落脚位置。", "从第二处右沿跳得更远，经过移到588的最后一颗或直接落右台。", "走进右门。"],
        "old_error": "旧稿为三块160宽连续坍塌圆台，没有稀疏落脚和末点右移。",
        "files": ["poki4-4-clean-initial", "poki4-4-first-dot", "poki4-4-dot-walk-outcome", "poki4-4-first-dot-wait", "poki4-4-final-dot3", "poki4-4-last-moved-dot-land", "poki4-4-original-exit", "poki4-5-original-spawn"],
    },
]
obs_path = reverse / "research/poki-live-observations.json"
obs = json.loads(obs_path.read_text())
raw_path = reverse / "outputs/levels.json"
raw = json.loads(raw_path.read_text())
spec_path = reverse / "outputs/level-spec.md"
spec = spec_path.read_text()
for r in records:
    evidence = []
    for i, name in enumerate(r["files"]):
        src = Path("/tmp") / (name + ".png")
        assert src.is_file(), src
        dest = f"{r['id']}-audit-{i:02d}.png"
        shutil.copyfile(src, shots / dest)
        evidence.append("poki-live/" + dest)
    shutil.copyfile(Path("/tmp") / ("poki-replica-dot-" + r["id"] + ".png"), shots / (r["id"] + "-replica.png"))
    record = {
        "id": r["id"], "original_success_observed": True, "original_failure_observed": True,
        "room": {"floor": r["floor"], "floor_thickness": 108},
        "spawn": r["spawn"], "door": r["door"],
        "geometry_observation": r["geometry"], "mechanic": r["mechanic"],
        "solution_observation": r["solution"], "old_replica_error": r["old_error"],
        "replica_browser_success": True, "evidence": evidence,
        "independent_comparison": "147..195秒连续录像与S16文字攻略。第一关攻略要求返回收集最后一颗，但指定Poki实玩留下四颗也可过门，按实玩修正。",
        "conformity_status": "机关、圆点数量和原作解法已核对；运动速度、触发区域、不可见碰撞边界与物理仍为重建值。",
    }
    obs["levels"] = [o for o in obs["levels"] if o["id"] != r["id"]] + [record]
    level = next(l for l in raw["levels"] if l["id"] == r["id"])
    level["source_version"] = "指定Poki构建" + obs["build_id"] + "正常操作与截图；辅助来源仅作对照。"
    level["layout"].update({"coordinate_system": "960x540截图归一化取整，非原作碰撞数据", "spawn": r["spawn"], "door": r["door"], "relative_description": r["geometry"], "geometry": record["room"]})
    level["mechanics"] = [{"description": r["mechanic"], "basis": "指定Poki正常按键实玩", "trigger": None, "timing": None}]
    level["solution_steps"] = r["solution"]
    level["win_condition"] = "原作过门与下一小关已观察；剩余圆点不阻止进门。"
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
    level["evidence"].append({"source_id": "POKI-LIVE", "url": obs["target_url"], "kind": "native_keyboard_play_and_screenshots", "retrieved_at": "2026-11-24", "build_id": obs["build_id"], "screenshots": ["research/" + e for e in evidence], "original_success_observed": True, "original_failure_observed": True})
    level["unverified"] = ["原作精确物理、运动速度、触发区域和不可见碰撞边界未标定", "完整重开时序、音效和广告流程未逐关还原"]
    level["ready_for_1_to_1"] = False
    text = f"#### {r['id']}：{r['name']}\n\n指定基准：[Poki Level Devil]({obs['target_url']})，构建`{obs['build_id']}`。\n\n**可见布局**：{r['geometry']}\n\n**原作机关**：{r['mechanic']}\n\n**实玩路线**：\n"
    text += "\n".join(f"{i + 1}. {s}" for i, s in enumerate(r["solution"]))
    text += "\n\n**原作失败、过门及后继关证据**：" + "、".join(f"[截图{i}](../research/{e})" for i, e in enumerate(evidence)) + "。\n\n"
    text += f"**旧稿修正**：{r['old_error']}\n\n**核验边界**：复刻浏览器路线与错误分支已检查，原作物理与触发窗口未标定，`ready_for_1_to_1=false`。\n\n"
    spec, count = re.subn(r"(?ms)^#### " + re.escape(r["id"]) + r"：.*?(?=^#{1,4} |\Z)", lambda _: text, spec, count=1)
    assert count == 1
trace = reverse / "research/poki-live/1-4-5-continuous-recording"
shutil.copytree("/tmp/poki4-trace", trace, dirs_exist_ok=True)
frame_path = trace / "frames.json"
frames = json.loads(frame_path.read_text())
for frame in frames:
    frame["file"] = Path(frame["file"]).name
frame_path.write_text(json.dumps(frames, indent=2) + "\n")
for name in ["poki4-5-original-spawn", "poki4-5-ground-dot-collected", "poki4-5-trace-last1", "poki4-5-trace-last2", "poki4-5-second-step-confirmed"]:
    shutil.copyfile(Path("/tmp") / (name + ".png"), shots / (name + ".png"))
obs["active_audit"] = {"id": "1-4-5", "original_success_observed": False, "replica_rebuilt": False, "observed": "四组36格阶梯、六颗初始圆点；圆点接触死亡。向右推进后圆点整体右移，随后出现追来的竖列。精确触发、速度及成功路线尚待核实。", "recording": "poki-live/1-4-5-continuous-recording/frames.json", "next": "完成原作末个圆点小关，再重建移动圆点波和继续剩余主线。"}
obs["remaining_work"][0] = obs["active_audit"]["next"]
obs["replica_verification"]["dot_browser"] = "../../only-one-door-replica/tests/poki-dots-browser.json"
obs["replica_verification"]["dot_fidelity"] = "../../only-one-door-replica/tests/poki-dots-fidelity-final.log"
note = "2026-11-24：第四门前四关按指定Poki实玩重建可收集圆点、承重桥、末点移位及高点整段掉落；第五关还未实玩过门，不作完成声明。"
if note not in raw["meta"]["revision_notes"]:
    raw["meta"]["revision_notes"].append(note)
obs_path.write_text(json.dumps(obs, ensure_ascii=False, indent=2) + "\n")
raw_path.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n")
spec_path.write_text(spec)
print("Persisted four verified source audits and unfinished stage-five recording.")
