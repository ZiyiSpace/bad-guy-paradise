"""Save fifth-door live observations and the independently run replica checks."""
import json
import re
import shutil
from pathlib import Path

root = Path(__file__).resolve().parents[3]
reverse = root / "2026-11-20/only-one-door-reverse"
replica = root / "2026-11-20/only-one-door-replica"
shots = reverse / "research/poki-live"
browser = json.loads((replica / "tests/poki-controls-browser.json").read_text())
assert len(browser["results"]) == 5
assert all(r["end"] == "won" and r["completed"] for r in browser["results"])
assert (replica / "tests/poki-controls-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
assert "1-5-1..5" in (replica / "tests/poki-controls-fidelity-final.log").read_text()
definitions = [
    {
        "id": "1-5-1", "title": "按右掉下柱顶，按左进门",
        "geometry": "左右墙30/930，顶36；高柱390..570，顶252；人物394/223，门534/216，宽高36。",
        "spawn": {"x": 394, "y": 223}, "door": {"x": 534, "y": 216, "w": 36, "h": 36},
        "mechanic": "左右输入反转。出生与门同在柱顶；按右向左走会从柱边掉落，按左向右走即可过门。",
        "solution": ["按左向柱顶右门走，无需增加跳台或跨坑。"],
        "old_error": "旧稿从低地出发并跨额外坑、跳到柱顶，改变了短路上的操作误判。",
        "images": [("1-5-1-replica-native-exit.png", "/tmp/poki-replica-controls-native-final.png"),
                   ("1-5-1-failed-right.png", "/tmp/poki5-1-wrong-end.png"),
                   ("1-5-1-door-entry.png", "/tmp/poki5-left-held.png"),
                   ("1-5-1-next-stage.png", "/tmp/poki5-2-spawn.png")],
    },
    {
        "id": "1-5-2", "title": "反向跨刺，第一组向人滑来",
        "geometry": "顶72；浮起的长地面102..858，顶324；人物834/295，左门102/288。四组36宽、12高地刺从246、390、534、678起。",
        "spawn": {"x": 834, "y": 295}, "door": {"x": 102, "y": 288, "w": 36, "h": 36},
        "mechanic": "按右向左走。靠近右侧第一组地刺时，它向右挪36至714..750，迎着人物；其余三组保持原位。",
        "solution": ["从右侧接近，跳过向人挪来的第一组刺。",
                     "继续按右向左，在各组刺前重新起跳；到左门过门。"],
        "old_error": "旧稿为整宽地面和四个52宽大刺，没有第一组向人滑动。",
        "images": [("1-5-2-original-spawn.png", "/tmp/poki5-2-spawn.png"),
                   ("1-5-2-failed-first-spike.png", "/tmp/poki5-2-right-end.png"),
                   ("1-5-2-first-spike-flight.png", "/tmp/poki5-2-first-flight.png"),
                   ("1-5-2-last-spike-cleared.png", "/tmp/poki5-2-fourth-land.png"),
                   ("1-5-2-next-stage.png", "/tmp/poki5-2-next-stage-proof.png")],
    },
    {
        "id": "1-5-3", "title": "跳跃键让地刺升起，门前还有一组",
        "geometry": "顶144；长台102..858，顶288；人物114/259，右门822/252。初始三刺282、462、642，门前786另藏一组，各宽36高12。",
        "spawn": {"x": 114, "y": 259}, "door": {"x": 822, "y": 252, "w": 36, "h": 36},
        "mechanic": "按左向右走。跳跃键控制整组地刺快速向上往返，人物保持在地面；长按不会使地刺永久悬空。推进到第三刺附近，门前第四刺出现，并共用整组位移。",
        "solution": ["接近每组刺前触发跳跃键，在地刺上移时从下面走过去。",
                     "站在两刺之间等整组落回，再重新触发；门前出现的第四组也要抬起后通过。",
                     "进入右门。只抬起初始三组后直接跑向门会撞到新增刺。"],
        "old_error": "旧稿把人物跳跃与三组隐藏刺代替了控刺往返，缺少门前新增刺。",
        "images": [("1-5-3-original-spawn.png", "/tmp/poki5-2-next-stage-proof.png"),
                   ("1-5-3-spikes-lifted.png", "/tmp/poki5-3-Up-held.png"),
                   ("1-5-3-spikes-returned.png", "/tmp/poki5-3-Up-released.png"),
                   ("1-5-3-failed-ordinary-walk.png", "/tmp/poki5-3-walk-failure.png"),
                   ("1-5-3-failed-late-spike.png", "/tmp/poki5-3-lift-success.png"),
                   ("1-5-3-next-stage.png", "/tmp/poki5-4-spawn.png")],
        "sequences": ["/tmp/poki5-3-final-route.json", "/tmp/poki5-3-success-frames.json"],
    },
    {
        "id": "1-5-4", "title": "先竖直冲顶，再下降跨刺",
        "geometry": "墙30/930，主顶36，出生处30..210的低顶324；地面360，末坑678..786。地刺282、534；顶刺282..354、480..516、588..624。人物42/331，门858/324。",
        "spawn": {"x": 42, "y": 331}, "door": {"x": 858, "y": 324, "w": 36, "h": 36},
        "mechanic": "本关恢复正常左右控制；人物迅速竖直上冲，撞到顶面后下降。边上冲边向右跑会撞到顶刺，不能沿用之前的普通跳跃或反向输入。",
        "solution": ["到第一组地刺前、顶刺左侧间隙竖直跳起；下降到顶刺下方再向右走，跨过地刺。",
                     "在第二组地刺左边、顶刺右边的窄隙再次竖直跳起；下降时向右跨刺。",
                     "在末坑左边直接向右跳，利用上冲和下降的全程横移跨过宽坑，到右门。"],
        "old_error": "旧稿保持反向控制，用普通跳跃、错误顶刺范围和大地刺近似，遗漏出生低顶与下降横移。",
        "images": [("1-5-4-original-spawn.png", "/tmp/poki5-4-spawn.png"),
                   ("1-5-4-failed-ceiling.png", "/tmp/poki5-4-high-jump-end.png"),
                   ("1-5-4-first-spike-cleared.png", "/tmp/poki5-4-first-landed.png"),
                   ("1-5-4-second-spike-cleared.png", "/tmp/poki5-4-second-landed.png"),
                   ("1-5-4-pit-cleared.png", "/tmp/poki5-4-door-platform.png"),
                   ("1-5-4-next-stage.png", "/tmp/poki5-5-spawn.png")],
        "sequences": ["/tmp/poki5-4-first-safe.json", "/tmp/poki5-4-second-safe.json",
                      "/tmp/poki5-4-pit-safe.json", "/tmp/poki5-4-high-jump.json"],
    },
    {
        "id": "1-5-5", "title": "前三段换向，最后仍按右",
        "geometry": "墙30/930，顶36，地面顶180。五台为30..246、282..390、426..534、570..678、714..930，四缝各36；人物66/151，门858/144。",
        "spawn": {"x": 66, "y": 151}, "door": {"x": 858, "y": 144, "w": 36, "h": 36},
        "mechanic": "开始按左向右走。第一、二、三段跨越后，横向输入依次变回正常、反向、正常，继续用旧键会倒退落坑。偏移起跳实验显示变化可发生在空中；原地起跳没有观察到同样变化。第四条缝之后不会再反转：左键会退回坑，右键继续到门。",
        "solution": ["四条缝依次使用左、右、左、右键配合跳跃。",
                     "跨缝后及时释放旧方向键再使用下一段方向；最后一台保持按右到门，不能按规律再换成左。"],
        "old_error": "旧稿仅四台、全程固定反向控制，缺少三次方向变化；首次重建又误加第四次反转，已被最终平台左右输入实测否定。",
        "images": [("1-5-5-original-spawn.png", "/tmp/poki5-5-spawn.png"),
                   ("1-5-5-failed-old-direction.png", "/tmp/poki5-5-reversed-back-failure.png"),
                   ("1-5-5-failed-extra-last-reversal.png", "/tmp/poki5-completed-map.png"),
                   ("1-5-5-final-left-probe.png", "/tmp/poki5-5-final-left-probe.png"),
                   ("1-5-5-final-right-probe.png", "/tmp/poki5-5-final-right-probe.png"),
                   ("1-5-5-completed-map.png", "/tmp/poki5-verified-map.png")],
        "sequences": ["/tmp/poki5-5-verified-route.json", "/tmp/poki5-5-in-place-control.json",
                      "/tmp/poki5-5-final-route.json"],
    },
]
obs_path = reverse / "research/poki-live-observations.json"
obs = json.loads(obs_path.read_text())
raw_path = reverse / "outputs/levels.json"
raw = json.loads(raw_path.read_text())
spec_path = reverse / "outputs/level-spec.md"
spec = spec_path.read_text()
for d in definitions:
    ident = d["id"]
    evidence = []
    for name, source in d["images"]:
        shutil.copyfile(source, shots / name)
        evidence.append("poki-live/" + name)
    for phase in ["start", "end"]:
        name = ident + "-replica-" + phase + ".png"
        shutil.copyfile("/tmp/poki-replica-controls-" + ident + "-" + phase + ".png", shots / name)
        evidence.append("poki-live/" + name)
    sequences = []
    for source in d.get("sequences", []):
        sequence = shots / (ident + "-" + Path(source).stem)
        sequence.mkdir(exist_ok=True)
        frames = json.loads(Path(source).read_text())
        for i, frame in enumerate(frames):
            name = f"{i:03d}.png"
            shutil.copyfile(frame["file"], sequence / name)
            frame["file"] = name
        (sequence / "frames.json").write_text(json.dumps(frames, ensure_ascii=False, indent=2) + "\n")
        sequences.append("poki-live/" + sequence.name + "/frames.json")
    record = {
        "id": ident, "original_success_observed": True, "original_failure_observed": True,
        "geometry_observation": d["geometry"], "spawn": d["spawn"], "door": d["door"],
        "mechanic": d["mechanic"], "solution_observation": d["solution"],
        "old_replica_error": d["old_error"], "replica_browser_success": True,
        "evidence": evidence, "capture_sequences": sequences,
        "input_method": "正常游戏键位；第一关原生键盘，后续原生键盘及可见游戏Canvas的DOM KeyboardEvent；未修改原作运行时。",
        "independent_comparison": "指定Poki正常实玩中的失败、逐帧位移与过门后继画面；200..237秒旧录像及S16攻略仅作辅助。末关额外方向反转被原作最终平台左右键实测否定。",
        "conformity_status": "布局与独特机关、失败及过门已观察。精确物理、连续机关速度、触发范围和碰撞未标定；完整1:1尚未验收。",
    }
    obs["levels"] = [r for r in obs["levels"] if r["id"] != ident] + [record]
    level = next(l for l in raw["levels"] if l["id"] == ident)
    level["source_version"] = "指定Poki构建" + obs["build_id"] + "正常游戏输入与画面；旧录像仅作辅助。"
    level["spec_status"] = "poki_live_mechanic_and_solution"
    room = {
        "1-5-1": {"walls": [30, 930], "ceiling": 36, "platform_spans": [[390, 570]], "floor": 252},
        "1-5-2": {"ceiling": 72, "platform_spans": [[102, 858]], "floor": 324, "spikes_x": [246, 390, 534, 678]},
        "1-5-3": {"ceiling": 144, "platform_spans": [[102, 858]], "floor": 288, "spikes_x": [282, 462, 642, 786]},
        "1-5-4": {"walls": [30, 930], "ceiling": 36, "spawn_ceiling": 324, "floor": 360,
                  "platform_spans": [[30, 678], [786, 930]], "ground_spikes_x": [282, 534],
                  "ceiling_spans": [[282, 354], [480, 516], [588, 624]]},
        "1-5-5": {"walls": [30, 930], "ceiling": 36, "floor": 180,
                  "platform_spans": [[30, 246], [282, 390], [426, 534], [570, 678], [714, 930]]},
    }[ident]
    record["room"] = room
    level["layout"].update({"coordinate_system": "960x540归一化画面取整，非原作碰撞数据。",
                            "spawn": d["spawn"], "door": d["door"], "geometry": room, "relative_description": d["geometry"]})
    level["mechanics"] = [{"description": d["mechanic"], "basis": "指定Poki正常输入实玩及连续画面",
                           "trigger": None, "timing": None}]
    level["solution_steps"] = d["solution"]
    level["win_condition"] = "正常游戏输入过門后进入后继小关；第五小关已返回完成地图并选中第六门。"
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
    level["evidence"].append({
        "source_id": "POKI-LIVE", "url": obs["target_url"], "kind": "browser_keyboard_play_and_screenshots",
        "retrieved_at": "2026-11-24", "build_id": obs["build_id"],
        "screenshots": ["research/" + e for e in evidence], "original_success_observed": True,
        "original_failure_observed": True, "capture_sequences": ["research/" + s for s in sequences],
    })
    level["unverified"] = ["精确玩家物理、机关速度和触发区域尚未标定",
                           "第三关不可见的地刺折返点、第四关固定上升/下降速度为重建值",
                           "死亡、重开时序、原作音效和秘密钥匙路线未逐项还原"]
    level["ready_for_1_to_1"] = False
    text = f"#### {ident}：{d['title']}\n\n指定基准：[Poki Level Devil]({obs['target_url']})，构建`{obs['build_id']}`。\n\n"
    text += f"**可见布局**：{d['geometry']}\n\n**原作机关**：{d['mechanic']}\n\n**实玩路线**：\n"
    text += "\n".join(f"{i + 1}. {s}" for i, s in enumerate(d["solution"]))
    text += "\n\n**原作过门、失败与复刻浏览器证据**：" + "、".join(f"[截图{i + 1}](../research/{e})" for i, e in enumerate(evidence))
    text += "。\n\n**修正与边界**：" + d["old_error"] + " 当前复刻错误分支、重开与可见浏览器过门通过；参数仍是重建值，`ready_for_1_to_1=false`。\n\n"
    spec, count = re.subn(r"(?ms)^#### " + re.escape(ident) + r"：.*?(?=^#{1,4} |\Z)", lambda _: text, spec, count=1)
    assert count == 1, ident
obs["active_audit"] = {"id": "1-6-1", "original_success_observed": False, "replica_rebuilt": False,
                       "next": "连续核对第六门及剩余主线，继续逐个替换旧近似与模板。"}
obs["remaining_work"][0] = obs["active_audit"]["next"]
obs["replica_verification"].update({
    "controls_browser": "../../only-one-door-replica/tests/poki-controls-browser.json",
    "controls_fidelity": "../../only-one-door-replica/tests/poki-controls-fidelity-final.log",
    "controls_native": "../../only-one-door-replica/tests/poki-controls-native.json",
})
obs_path.write_text(json.dumps(obs, ensure_ascii=False, indent=2) + "\n")
note = "2026-11-24：第五门五关已在指定Poki正常输入过门，恢复控刺往返、门前新增刺、冲顶后下降跨刺及前三段变向；最后一台保持右键。当前二十五关有原作过门与复刻浏览器记录，仍不称完整1:1。"
if note not in raw["meta"]["revision_notes"]:
    raw["meta"]["revision_notes"].append(note)
raw_path.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n")
spec_path.write_text(spec)
baseline_path = reverse / "outputs/poki-baseline.md"
baseline = baseline_path.read_text()
baseline = baseline.replace("使用方向键移动和 W 跳跃。", "使用方向键移动及跳跃键；第五门补充了可见Canvas的DOM KeyboardEvent批量输入，以避免跨工具调用的按键时差。")
table = "\n".join(f"| {d['id']} | {d['mechanic']} | {d['old_error']} | 原作失败与过门、复刻可见浏览器通过；精确参数仍未标定 |" for d in definitions)
if "| 1-5-1 |" not in baseline:
    baseline = baseline.replace("\n原作截图见", "\n" + table + "\n\n原作截图见", 1)
baseline = baseline.replace("当前二十小关已实玩过门。", "当前二十五小关已实玩过门。")
baseline = baseline.replace("下一步继续第五门及剩余主线。", "下一步继续第六门及剩余主线。")
section = "\n第五门通过指定Poki输入实玩核对了不同映射：第一关柱顶反向短路；第二关第一刺迎人挪动；第三关人物不跳而整组刺向上往返，门前新增第四刺；第四关正常方向、快速上冲与下降跨刺；第五关前三段改变方向、第四缝后保持右键。首次末关重建误加第四次反转，实际最终平台左键退向坑、右键到门，已据此删除。第五门[完成地图](../research/poki-live/1-5-5-completed-map.png)显示第六门可进入。\n\n"
section += "运行时新增`jumpControlsSpikes`共享往返位移及`fixedJump.fallSpeed`；前者关闭人物跳跃，后者上冲碰顶后按固定落速下降。参考绘制先画刺再画实体，使地刺穿入天花板时被遮住。两轮路线与错误分支修订后，[当前五关浏览器](../../only-one-door-replica/tests/poki-controls-browser.json)、[错误分支](../../only-one-door-replica/tests/poki-controls-fidelity-final.log)、[全量222路线](../../only-one-door-replica/tests/poki-controls-routes-final.log)通过。240单位往返距离、1200移动速度、2800上冲/1000下降速度及方向区域300/444/588仍是重建值，未冒称原引擎参数。\n"
if "运行时新增`jumpControlsSpikes`" not in baseline:
    baseline += section
baseline_path.write_text(baseline)
print("Saved five source observations, failure evidence, frame sequences and visible browser results.")
