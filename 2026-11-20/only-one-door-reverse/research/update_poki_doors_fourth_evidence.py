"""Merge source fourth-stage win and the current contact-bounce reconstruction."""
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

reverse = Path(__file__).resolve().parents[1]
root, research = reverse.parents[1], reverse / "research"
replica, wiki = reverse.parent / "only-one-door-replica", root / "code-wiki"
read = lambda p: json.loads(p.read_text())
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
source_path = research / "poki-door-observations.json"
source = read(source_path)
d = next(s for s in source["stages"] if s["id"] == "1-10-4")
raw_dir = research / "poki-live/tenth-door-raw"
successor = read(raw_dir / "poki10-4-successor-confirmation.json")
assert successor["state"] == "fifth-stage-confirmed"
assert successor["records"][-1]["progress"] == [True] * 5
assert successor["records"][-1]["player"]["x"] == 150
original = read(raw_dir / "poki10-4-final-leap-route.json")
assert original["state"] == "outcome-needs-visible-confirmation"
assert any(f["state"] == "final-run-to-right-ground" for f in original["records"])
browser = read(replica / "tests/poki-doors-fourth-browser.json")["result"]
assert browser["end"] == "won" and browser["completed"] and browser["events"] == [0, 1]
assert browser["bounces"] == 6 and not any(f["input"]["jump"] for f in browser["frames"])
fidelity = read(replica / "tests/poki-doors-fidelity-fourth.log")
assert fidelity["status"] == "won" and len(fidelity["checks"]) == 6
assert (replica / "tests/poki-doors-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
counts = json.loads(subprocess.check_output(["node", "-e",
    "const a=require('./outputs/js/levels');console.log(JSON.stringify({count:a.length,"
    "reference:a.filter(x=>x.reference).length,spec:a.filter(x=>x.spec).length,"
    "missingChapter:a.filter(x=>!x.chapter).length,generated:a.filter(x=>x.generated).length}));"],
    cwd=replica, text=True))
assert counts == dict(count=222, reference=49, spec=191, missingChapter=31, generated=68)
evidence = d["evidence"] + [
    "../../only-one-door-replica/tests/poki-doors-fourth-browser.json",
    "../../only-one-door-replica/tests/1-10-4-door-start.png",
    "../../only-one-door-replica/tests/1-10-4-door-final-bounce.png",
    "../../only-one-door-replica/tests/1-10-4-door-collapse.png",
    "../../only-one-door-replica/tests/1-10-4-door-end.png",
    "../../only-one-door-replica/tests/poki-doors-fidelity-fourth.log"
]
evidence = list(dict.fromkeys(evidence))
assert all((research / e).is_file() for e in evidence)
error = "旧稿是三级台阶与横向往返空中门，缺少门顶自动弹跳、同步移动底座、末段下坠和右岸新门。"
gap = "弹力1040、移速168、下坠左缘738及碰撞/重力仍为本地调校；恶魔脸过渡、手机和精确1:1未验收。"
d["local_reconstruction_verified"] = True
d["evidence"] = evidence
d["geometry"]["final_carrier_x"] = None
d["geometry"]["falling_carrier_visible_gray_left"] = 741
d["geometry"]["local_drop_left"] = 738
d["unverified"] = [gap,
    "原先把750记为底座左缘不成立：实际下坠灰填充左缘固定约741，门框左缘约736..738；750可能是中心触发阈值，未确认。",
    "首个完整反弹弧用门X位移拟合得到约230脚部最低高度，支持本地弹跳幅度；墙钟采样受掉帧影响，不能据此精标移速或重力。",
    "原作跟随失败受旧/新门灰组件合并干扰；本地一直追随旧门的失败只说明当前本地分支，不泛化为原作全部跟随必败。",
    "第三、四关过门均见恶魔脸；固定/随机、长度及其他关范围仍未核验，本地尚未重建。",
    "手机与全主线精确1:1未验收。"]
source["status"] = "First four stages source/local routes verified; source fifth stage active; exact fidelity remains unverified."
write(source_path, source)
obs_path = research / "poki-live-observations.json"
obs = read(obs_path)
record = dict(d, name=d["mechanic"], spawn=[115, 115], door=[282, 360, 36, 36],
    original_success_observed=True, original_failure_observed=True,
    replica_rebuilt=True, replica_browser_success=True, local_reconstruction_verified=True,
    old_replica_error=error, gap=gap,
    independent_comparison="原作无W自动弹与独立第五关后继；本地六分支、可见浏览器和Pillow静态地形主色对照，排除门/底座与HUD后差异0像素。",
    conformity_status="核心机制及不按跳的存活路线已重建并运行；过渡、参数、手机和精确1:1未验收。")
obs["levels"] = [r for r in obs["levels"] if r["id"] != d["id"]] + [record]
next_work = "继续第十门第五关，再完成全部指定Poki主线；补六/八/九门缺分支及参数、过门恶魔脸、真总数与手机。"
obs["active_audit"] = dict(id="1-10-5", original_success_observed=False, replica_rebuilt=False, next=next_work)
obs["remaining_work"][0] = next_work
obs["replica_verification"].update(doors_fourth_browser="../../only-one-door-replica/tests/poki-doors-fourth-browser.json",
    doors_fourth_fidelity="../../only-one-door-replica/tests/poki-doors-fidelity-fourth.log")
write(obs_path, obs)
raw_path = reverse / "outputs/levels.json"
raw = read(raw_path)
level = next(l for l in raw["levels"] if l["id"] == d["id"])
level.update(spec_status="poki_live_mechanic_and_solution",
    source_version="指定Poki构建" + source["build"] + "正常输入与可见Canvas；未读取或修改原引擎。",
    objective="落门顶自动弹起，跟随移动门，末次反弹右冲到新门。", ready_for_1_to_1=False)
level["layout"].update(coordinate_system="960x540可见像素测量，非原引擎碰撞边界。",
    spawn=[115, 115], door=[282, 360, 36, 36], geometry=d["geometry"], relative_description=d["mechanic"])
level["mechanics"] = [dict(description=d["mechanic"], basis="指定Poki连续实玩", trigger=None, timing=None)]
level["solution_steps"], level["fail_conditions"] = [d["solution"]], [d["failure"]]
level["win_condition"], level["unverified"] = d["successor_verified"], d["unverified"]
level["evidence"] = [e for e in level["evidence"] if e.get("source_id") != "POKI-LIVE"]
level["evidence"].append(dict(source_id="POKI-LIVE", url=source["url"], kind="browser_keyboard_and_pixels",
    retrieved_at=source["observed_at"], build_id=source["build"], original_success_observed=True,
    screenshots=["research/" + e for e in evidence]))
raw["meta"]["counts_by_status"] = dict(Counter(l["spec_status"] for l in raw["levels"]))
note = "2026-11-24：第十门第四关原作自动弹门顶、移动底座、末次右冲和独立第五关后继；本地无跳输入六次反弹过门，六分支/浏览器/静态地形对照通过，累计49关来源/本地过门。下坠灰左缘741纠正原750左缘推测；参数、过门脸、手机和精确1:1待验。"
if note not in raw["meta"]["revision_notes"]: raw["meta"]["revision_notes"].append(note)
write(raw_path, raw)
section = f"#### {d['id']}：{d['mechanic']}\n\n指定基准：[Poki]({source['url']})，构建`{source['build']}`。\n\n"
section += "**可见布局**：`" + json.dumps(d["geometry"], ensure_ascii=False) + "`。\n\n"
section += f"**原作解法**：{d['solution']}\n\n**失败**：{d['failure']}\n\n**旧稿问题**：{error}\n\n"
section += "**证据**：" + "、".join(f"[记录{i+1}](../research/{e})" for i, e in enumerate(evidence)) + "。\n\n"
section += f"**状态与限制**：独立五格和新起点确认来源通关；本地六次接触反弹及右岸进门已保存完成状态。{gap} `ready_for_1_to_1=false`。\n\n"
spec_path = reverse / "outputs/level-spec.md"
value, count = re.subn(r"(?ms)^#### 1-10-4：.*?(?=^#{1,4} |\Z)", lambda _: section, spec_path.read_text(), count=1)
assert count == 1
spec_path.write_text(value)
baseline_path = reverse / "outputs/poki-baseline.md"
baseline = baseline_path.read_text().replace("当前四十八小关已实玩过门。", "当前四十九小关已实玩过门。")
baseline = re.sub(r"(?m)^\| 1-10-4 \|.*\n", "", baseline)
baseline = baseline.replace("\n原作截图见", f"\n| 1-10-4 | {d['mechanic']} | {error} | 原作/本地过门；过渡与参数待核 |\n\n原作截图见", 1)
baseline = re.sub(r"(\|\n)\n(?=\|)", r"\1", baseline)
if note not in baseline: baseline += "\n" + note + "\n"
baseline_path.write_text(baseline)
replacements = {
    "README.md": [("第十门前三关重建：48关", "第十门前四关重建：49关"),
        ("第四关原作已通关并独立确认第五关；本地第四关仍待重建，来源/本地都通过的累计数仍为48。",
         "第四关原作与本地均已过门，累计49关；原作当前第五关。")],
    "01-architecture.md": [("第四关新证据要求门顶的自动弹跳、承载底座与门同步右移，以及末段底座下坠/右岸新门；当前第四关本地旧稿尚无此结构，下一步实施。",
        "第四关采用可承载门平台与独立底座，同步运动；门顶接触反弹计数启动右移，末端复用drop和doorShow完成旧载体下坠/新门出现。")],
    "02-runtime.md": [("第四关原作无跳输入也在门顶连续弹起；需要实现与验证这一接触反弹，再配合载体位移和末段落空。当前没有把旧稿的普通跳跃当成该行为。",
        "platforms[].bouncePower在interactWorld中仅于顶面承载接触时弹起，清除跳缓冲与土狼时间，记录bounceCount和lastBounce；无跳输入也能启动。普通平台默认0，不受影响。")],
    "03-level-data.md": [("190个带`spec`、48个", "191个带`spec`、49个"), ("第十门前三关显式", "第十门前四关显式"),
        ("其余32个", "其余31个"), ("这32项", "这31项"),
        ("该关本地仍旧数据，尚未计入48个参考关。", "该关本地已重建，累计49个参考关。")],
    "04-running-and-testing.md": [("没有本地第四关新测试通过结论。", "本地第四关六分支及可见浏览器已通过。")],
    "05-research-and-release.md": [("原作最新已通过第三关并进入第四关", "原作最新已通过第四关并进入第五关")]
}
notes = {
    "README.md": "第四关以不按跳键的六次门顶反弹和末次右冲通过可见浏览器；精确参数、恶魔脸过渡、全部主线与手机仍未验收。",
    "01-architecture.md": "参考绘制允许falling的门平台继续绘制，保留下坠旧门；底座复用普通平台落体绘制。无需为此添加隐藏计时通关或特定关卡判定。",
    "02-runtime.md": "第四关当carrier-door到738时，两承载实体同步drop并显露894/360右岸门。render保留下坠门框；1040弹力、168移速和738触发仍是调校值。",
    "03-level-data.md": "第四关bouncePower:1040与bounce计数条件重建自动反弹，两个平台同时移至738；路线用followPlatform观测普通移动门，不发送跳输入。原750左缘推测已纠正：下坠灰填充约741，门框约736..738。",
    "04-running-and-testing.md": "第四关[六分支](../2026-11-20/only-one-door-replica/tests/poki-doors-fidelity-fourth.log)、[可见浏览器](../2026-11-20/only-one-door-replica/tests/poki-doors-fourth-browser.json)与222条路线通过；[末次反弹](../2026-11-20/only-one-door-replica/tests/1-10-4-door-final-bounce.png)、[下坠新门](../2026-11-20/only-one-door-replica/tests/1-10-4-door-collapse.png)已看图。Pillow静态实体色对照排除HUD/载体后0差异像素，仅检查地形。运行node tests/poki-doors-fourth-fidelity.js与ego-browser nodejs < tests/poki-doors-fourth-browser.mjs；不冒充原生或手机。",
    "05-research-and-release.md": "update_poki_doors_fourth_evidence.py合并原作第四关、独立第五关后继和本地当前六次反弹/无跳路线。累计49关来源/本地过门；原作第五关正在采样。原作跟随失败的组件合并误差、750左缘推测纠正及恶魔脸未知范围均保留。"
}
for name, pairs in replacements.items():
    path = wiki / name
    value = path.read_text()
    for old, new in pairs:
        assert old in value or new in value, (name, old)
        value = value.replace(old, new)
    if notes[name] not in value: value += "\n" + notes[name] + "\n"
    path.write_text(value)
print(json.dumps(dict(merged=d["id"], source_and_local_wins=49, local_counts=counts,
    next="1-10-5", ready_for_1_to_1=False), ensure_ascii=False))
