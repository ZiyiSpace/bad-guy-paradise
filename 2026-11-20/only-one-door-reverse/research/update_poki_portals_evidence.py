"""Consolidate current portal implementation and real checks; keep all parity gaps."""
import json
import re
import shutil
from pathlib import Path

reverse = Path(__file__).resolve().parents[1]
research = reverse / "research"
replica = reverse.parent / "only-one-door-replica"
raw_dir = research / "poki-live/eighth-door-raw"
source_path = research / "poki-portal-observations.json"
source = json.loads(source_path.read_text())
browser = json.loads((replica / "tests/poki-portals-browser.json").read_text())
native = json.loads((replica / "tests/poki-portals-native.json").read_text())
fidelity = json.loads((replica / "tests/poki-portals-fidelity-final.log").read_text())
regression = json.loads((replica / "tests/poki-portals-e2e.log").read_text())
comparison = json.loads((research / "poki-portal-initial-comparison.json").read_text())
assert len(browser["results"]) == 5 and all(r["end"] == "won" for r in browser["results"])
assert native["result"]["status"] == "won" and not native["result"]["wrappedStep"]
assert [p["uses"] for p in native["result"]["portals"]] == [6, 1]
assert len(fidelity["sourceFailures"]) == 4 and len(fidelity["results"]) == 5
assert all(r["status"] == "won" for r in fidelity["results"])
assert len(regression["results"]) == 20 and all(r["ok"] for r in regression["results"]) and not regression["errors"]
assert (replica / "tests/poki-portals-routes-final.log").read_text().splitlines()[-1] == "passed 222 / 222"
assert len(comparison["results"]) == 5
(replica / "tests/poki-portals-e2e-regression.json").write_text(json.dumps(regression,indent=2)+"\n")

cases = source["cases"]
cases[0]["geometry"] += "; pit floor is solid from396 to540, with shaft606..642 opened after second entry"
cases[1]["geometry"] += "; right alcove is open from72 to324 with no upper columns; its floor324..360 is only36 thick"
cases[3]["geometry"] += "; upper floor252..288 is36 thick; side walls stop at252 and lower void spans full screen"
cases[3]["portals"] += (
    "; pixel recheck of arrival29/69/110/149/189: floor starts30/102/174/247/318, "
    "lower pad absent/31..102/102..174/174..246/247..318; final floor462 and pad390..462")
cases[3]["gap"] += "; the replica's delay0.43 for final +72 recession is fitted, not an original parameter"
cases[4]["portals"] += (
    "; visible full-route trace: roaming trap120->480 after start; shifts to336 on first departure; "
    "right480 use sends trap to696; second-block departure shifts it toward840; "
    "last-left use sends it left offscreen at observed~960px/s; final air arrival first visible near830/187")
cases[4]["counterexample"] = (
    "Targeted replay skips right480 and goes straight left336 from first block. "
    "It hits the roaming trap now above336 at342 and reaches PRESS ANY KEY; "
    "therefore the old constant-portal shortcut is invalid.")
cases[4]["success_evidence"] += ["poki8-5-final-warp-watch-final.png"]
cases[4]["failure_evidence"] = ["poki8-5-skip-right.json", "poki8-5-skip-right-final.png"]
cases[4]["gap"] = (
    "Final840 exit coordinates still not recorded. Last-left first visible air arrival~830/187 "
    "corrects the former43-high assumption; runtime834/187 and final906/151 remain fitted. "
    "Roaming departure triggerY72 and direct trap death animation are reconstructed. "
    "The replay to-second-block files actually show ninth-door stage one and are moved to ninth-door-raw.")
source["implementation_status"] = "five independent portal stages rebuilt; browser, native sample and four source-backed failures checked"
source["current_browser_state"] = "ninth door stage one, spawn115/259, taskSpace6 p1"
source["observer_limitations"].append(
    "Replay entry under old tag poki8-1-full-replay was an idle fifth portal stage, not a new first-stage success. "
    "The final-warp-watch began after completion and confirms map return only, not final exit coordinates.")
source["raw_frame_records"] = source.get("raw_frame_records",0)
source["frozen_png_files"] = ["poki-live/eighth-door-raw/"+p.name for p in sorted(raw_dir.glob("*.png"))
                            if not p.name.startswith("poki8-5-to-second-block")]

next_dir = research / "poki-live/ninth-door-raw"
next_dir.mkdir(exist_ok=True)
for p in list(raw_dir.glob("poki8-5-to-second-block*")):
    target = next_dir / p.name.replace("poki8-5-to-second-block", "poki9-1-entry")
    shutil.move(str(p), target)
(next_dir / "entry-note.json").write_text(json.dumps({
    "correction":"The attempt to select the completed portal door left the ninth door selected. Space entered ninth-door stage one; these files are not fifth-portal second-block evidence.",
    "spawn":[115,259],"original_success_observed":False,
    "current":"taskSpace6 p1; ninth-door stage one, idle",
    "next":"Record actual deformation mechanics, correct and wrong routes before changing the ninth-door templates."
},ensure_ascii=False,indent=2)+"\n")

obs_path = research / "poki-live-observations.json"
raw_path = reverse / "outputs/levels.json"
spec_path = reverse / "outputs/level-spec.md"
obs = json.loads(obs_path.read_text())
raw = json.loads(raw_path.read_text())
spec = spec_path.read_text()
names = ["两次上层传送后回头落入刺坑窄缝","等旧点移到中缝再用一次，避开下逃点",
         "避开下层诱饵，追左移点并跨新坑","传送六次地面退走，落下后跳左回去","空中窄台按右左右选点"]
old_errors = ["旧稿两次固定传送直接进门，漏掉刺坑底部新窄缝与回头落井。",
              "旧稿上下两点直接连通，漏掉第一个移动点的两次使用、中点下逃及末点前移。",
              "旧稿只从竖井送到门台，漏掉致死下点、两级跳台、左移上点及新坑。",
              "旧稿只有一次传送，漏掉六次后退、上下台同步移位与左跳返回。",
              "旧稿只用一个点到宽台，漏掉窄方台、右左右次序、入口消失与移动诱饵死亡。"]
doors = [[858,216,36,36],[858,288,36,36],[858,360,36,36],[858,216,36,36],[894,144,36,36]]
for n,d in enumerate(cases):
    ident = d["id"]
    assert d["original_solution_observed"]
    evidence = ["poki-live/eighth-door-raw/"+e for e in d["success_evidence"]+d.get("failure_evidence",[])]
    for phase in ["start","end"]:
        evidence.append("../../only-one-door-replica/tests/"+ident+"-portal-"+phase+".png")
    assert all((research/e).is_file() for e in evidence)
    d.update(replica_rebuilt=True,replica_browser_success=True,ready_for_1_to_1=False)
    record = dict(d,name=names[n],door=doors[n],original_success_observed=True,
                  original_failure_observed=n!=3,
                  old_replica_error=old_errors[n],evidence=evidence,
                  independent_comparison="正常键盘与可见画面、错误选点实玩、Pillow初始地形和下台逐行扫描；可见浏览器与未包装运行时的原生键盘抽查。",
                  conformity_status="独特机关和解法已重建；参数、缺失路线与设备仍未验收，不是完整1:1。")
    obs["levels"] = [r for r in obs["levels"] if r["id"]!=ident]+[record]
    level = next(l for l in raw["levels"] if l["id"]==ident)
    level["source_version"] = "指定Poki构建"+source["build"]+"正常键盘与可见Canvas，未读取或修改原引擎。"
    level["spec_status"] = "poki_live_mechanic_and_solution"
    level["layout"].update(coordinate_system="960x540可见画面取整，非原引擎碰撞数据。",
                           spawn=d["spawn"],door=doors[n],geometry=d["geometry"],relative_description=names[n])
    level["mechanics"] = [{"description":d["portals"],"basis":"指定Poki实玩与冻结截图","trigger":None,"timing":None}]
    level["solution_steps"] = [d["solution"]]
    level["win_condition"] = "原作过门/后继小关；第八门末关有完成地图。"
    level["evidence"] = [e for e in level["evidence"] if e.get("source_id")!="POKI-LIVE"]
    level["evidence"].append(dict(source_id="POKI-LIVE",url=source["url"],kind="browser_keyboard_and_pixels",
        retrieved_at=source["date"],build_id=source["build"],original_success_observed=True,
        screenshots=["research/"+e for e in evidence]))
    level["unverified"] = [d["gap"],"精确物理、传送动画/冷却、碰撞边界、声音和手机真机仍未逐项标定。"]
    level["ready_for_1_to_1"] = False
    text = f"#### {ident}：{names[n]}\n\n指定基准：[Poki Level Devil]({source['url']})，构建`{source['build']}`。\n\n"
    text += f"**可见布局**：{d['geometry']}\n\n**原作机关**：{d['portals']}\n\n**实玩解法**：{d['solution']}\n\n"
    text += f"**失败/边界**：{d['counterexample']}\n\n**旧稿问题**：{old_errors[n]}\n\n"
    text += "**证据**："+"、".join(f"[记录{i+1}](../research/{e})" for i,e in enumerate(evidence))+"。\n\n"
    text += f"**当前状态**：五关可见浏览器过门、第四关原生键盘过门、四条有来源的失败路线通过；{d['gap']} 精确1:1和手机真机未验收，`ready_for_1_to_1=false`。\n\n"
    spec,count = re.subn(r"(?ms)^#### "+re.escape(ident)+r"：.*?(?=^#{1,4} |\Z)",lambda _:text,spec,count=1)
    assert count==1
obs["active_audit"] = dict(id="1-9-1",original_success_observed=False,replica_rebuilt=False,
    next="继续第九门与全部剩余主线；补完整计数、传送落点/时序、第六门失败边界、精确参数及手机实测。")
obs["remaining_work"][0] = obs["active_audit"]["next"]
obs["replica_verification"].update(portals_browser="../../only-one-door-replica/tests/poki-portals-browser.json",
    portals_native="../../only-one-door-replica/tests/poki-portals-native.json",
    portals_fidelity="../../only-one-door-replica/tests/poki-portals-fidelity-final.log",
    portals_regression="../../only-one-door-replica/tests/poki-portals-e2e-regression.json")
raw["meta"]["revision_notes"].append(
    "2026-11-24：第八门五关重建传送序列、旧点复用、下逃点、诱饵井、同步移位台和右左右移动陷阱；40关有原作与复刻过门，全部精确1:1标记仍为false。")
for path,value in [(source_path,source),(obs_path,obs),(raw_path,raw)]:
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n")
spec_path.write_text(spec)
baseline_path = reverse / "outputs/poki-baseline.md"
baseline = baseline_path.read_text().replace("当前三十五小关已实玩过门。","当前四十小关已实玩过门。")
rows = "\n".join(f"| {d['id']} | {d['portals']} | {old_errors[n]} | 原作与复刻过门；精确参数/缺失分支待标定 |" for n,d in enumerate(cases))
baseline = baseline.replace("\n原作截图见","\n"+rows+"\n\n原作截图见",1)
baseline += "\n第八门两轮核验：第一轮五条路线过门后，用错误选点实玩推翻第五关固定传送捷径；Pillow像素行扫描修正第四关缩地次数及下台移位。第二轮[五关可见浏览器](../../only-one-door-replica/tests/poki-portals-browser.json)、[第四关原生键盘](../../only-one-door-replica/tests/poki-portals-native.json)、[四条来源失败路线](../../only-one-door-replica/tests/poki-portals-fidelity-final.log)、[222条路线](../../only-one-door-replica/tests/poki-portals-routes-final.log)与[20项回归](../../only-one-door-replica/tests/poki-portals-e2e-regression.json)通过。[初始地形对照](../research/poki-portal-initial-comparison.json)是可见实体色遮罩比较，不是物理或1:1评分。原生左跳曾因松键跨进程延迟越过入口，保留失败记录；最终同时按下跳跃和左键的原生短按通过，运行时未包装。第八门仍缺首关完整成功时序、第四关持续右行完整死亡分支、末关最终落点及精确触发/动画/声音，继续保持未验收。\n"
baseline_path.write_text(baseline)
print("Merged 5 portal cases; 40 original wins match current browser evidence; next ninth stage one.")
