import json
import re
import shutil
import importlib.util
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter

ROOT = Path("/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse")
OUT = ROOT / "outputs"
ARCHIVE = ROOT / "archive" / "superseded-182-draft"
RESEARCH = ROOT / "research"
EVIDENCE = RESEARCH / "evidence"
for p in [ARCHIVE, RESEARCH, EVIDENCE]:
    p.mkdir(parents=True, exist_ok=True)
for name in ["level-spec.md", "levels.json", "sources.md"]:
    if not (ARCHIVE / name).exists():
        shutil.copy2(OUT / name, ARCHIVE / name)
legacy = json.loads((ARCHIVE / "levels.json").read_text())
spec = importlib.util.spec_from_file_location("observations", RESEARCH / "only_door_observations.py")
obs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(obs)
special_spec = importlib.util.spec_from_file_location("special", RESEARCH / "only_door_special.py")
special = importlib.util.module_from_spec(special_spec)
special_spec.loader.exec_module(special)

class ParagraphParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.current = None
        self.items = []
    def handle_starttag(self, tag, attrs):
        if tag == "p":
            self.current = []
        if tag == "img":
            src = dict(attrs).get("src")
            if src:
                self.items.append(("image", src))
    def handle_data(self, text):
        if self.current is not None:
            self.current.append(text)
    def handle_endtag(self, tag):
        if tag == "p" and self.current is not None:
            self.items.append(("text", "".join(self.current).strip()))
            self.current = None

article = json.loads((RESEARCH / "original-text-guide.json").read_text())
parser = ParagraphParser()
parser.feed(article["content"])
door, last = 0, None
text_records = {}
themes = {}
for kind, value in parser.items:
    if kind == "text" and "大关：" in value:
        door += 1
        themes[door] = value.split("：", 1)[-1]
        last = None
    elif kind == "text" and door:
        m = re.match(r"([1-5])[.．]\s*(.*)", value, re.S)
        if m:
            last = (door, int(m.group(1)))
            text_records[last] = {"text": m.group(2), "images": []}
    elif kind == "image" and last is not None:
        text_records[last]["images"].append(value)
assert set(text_records) == {(d, s) for d in range(1,11) for s in range(1,6)}

levels = []
for chapter, doors in [(1,16),(2,14),(3,16)]:
    for door in range(1,doors+1):
        stages = [None] if (chapter,door) in [(2,14),(3,8)] else list(range(1,6))
        for stage in stages:
            id_ = f"{chapter}-{door}-{stage if stage is not None else 'final'}"
            levels.append({
                "id": id_, "chapter": chapter, "door": door, "stage": stage,
                "campaign_segment": "extension_after_old_ending" if chapter == 3 and door >= 9 else "base",
                "numbering_status": "working_index_not_fully_cross_verified",
                "spec_status": "unverified",
                "source_version": "录像未显示版本号；不能直接映射中文渠道包1.33.0。",
                "objective": "通过本关出口；最终连续路线须以末端真实出口为准。",
                "layout": {"coordinate_system": "仅采用有来源的相对位置；精确碰撞坐标未核实。",
                           "spawn": None, "geometry": None, "door": None, "relative_description": None},
                "mechanics": [], "solution_steps": [], "win_condition": None, "fail_conditions": [],
                "retry_rules": None, "hint_or_skip": None, "timing": None,
                "ui_camera_art_audio": None, "difficulty": None, "design_intent": None,
                "evidence": [], "unverified": [
                    "精确初始布局、出生点与危险物坐标未核实",
                    "触发区域、时序、速度、碰撞分区与输入序列未核实",
                    "死亡、重试、提示、跳过与音效未逐关核实",
                    "跨版本关卡对应关系未核实"
                ],
                "ready_for_1_to_1": False
            })
by_id = {l["id"]: l for l in levels}
for (door,stage), item in text_records.items():
    l = by_id[f"1-{door}-{stage}"]
    l.update({"door_theme": themes[door], "spec_status": "text_guide",
              "source_version": "2024-07-05光环助手攻略，页面关联MOD版；不能证明当前商店包一致。",
              "source_solution_quote": item["text"],
              "solution_steps": [item["text"]],
              "evidence": [{"source_id": "S16", "url": "https://m.ghzs666.com/bbs/thread-313082",
                            "locator": f"第{door}大关第{stage}条", "kind": "original_text",
                            "image_or_gif_urls": item["images"], "retrieved_at": "2026-11-20"}]})
    l["unverified"].append("攻略操作是原文摘录，部分条目很简略；未做按键级录像交叉验证")

videos = {1:"BV1gzGA64EvM",2:"BV1wuMQ6qEec",3:"BV1JpuE6kErU"}
def video_evidence(chapter,start,end,kind="sampled_visual_sequence"):
    bvid = videos[chapter]
    return {"source_id": f"S{5+chapter}", "url": f"https://www.bilibili.com/video/{bvid}/?t={start}",
            "bvid": bvid, "time_start_sec": start, "time_end_sec": end,
            "time_bounds_note": "实际观察片段，不是精确开关卡时间；存在剪辑和抽帧间隙。",
            "kind": kind, "retrieved_at": "2026-11-20"}

for c,d,s,start,end,theme,layout,mechanism,route in obs.ROWS:
    l = by_id[f"{c}-{d}-{s if s is not None else 'final'}"]
    earlier_evidence = l["evidence"] if l["spec_status"] == "text_guide" else []
    l.update({"spec_status": "video_partial", "door_theme": theme,
              "mechanics": [{"description": mechanism, "basis": "录像抽样画面",
                            "trigger": None, "timing": None}],
              "solution_steps": [v.strip() for v in route.split("；") if v.strip()],
              "ui_camera_art_audio": {"art": "纯色像素角色、矩形平台与简化轮廓；颜色按录像片段重做。",
                                      "audio": None, "camera": None},
              "evidence": [video_evidence(c,start,end)] + earlier_evidence})
    if earlier_evidence:
        l["source_version"] = "2024光环助手文字攻略与2026录像的同编号对照；二者版本未显示为同一构建，逐关相同不能推广为整包一致。"
    l["layout"]["relative_description"] = layout
    if s is None:
        l["ui_camera_art_audio"]["camera"] = "实际画面显示横向跟随/卷动，不能用全局固定单屏镜头实现。"
    if (c,d,s) == (3,8,None):
        l["evidence"].append({"source_id":"S9", "url":"https://www.bilibili.com/video/BV1iTb3zEEed/?t=10",
                              "bvid":"BV1iTb3zEEed","time_start_sec":10,"time_end_sec":50,
                              "kind":"independent_mobile_video","retrieved_at":"2026-11-20"})
        l["win_condition"] = "到初始末门后继续经过伸长走廊，跨右端新坑进入右门；两位作者画面均显示这一流程，碰撞阈值未测。"
        l["source_version"] = "2025-08-11移动端录屏与2026年三章录播互证；版本号均未显示。"
    elif (c,d,s) == (1,16,5):
        l["win_condition"] = "录像进入含第二部入口的结尾房间，钥匙1/5；不能把5钥匙设为普通结尾必需条件。"
    elif (c,d,s) == (2,14,None):
        l["win_condition"] = "1496秒角色到右侧门，1500秒转场，1502秒进入另一套蓝天环境。圆点收集的必要数量、最后一颗的失败效果和门接触阈值未核实。"
    elif (c,d,s) == (3,16,5):
        l["win_condition"] = "1600秒右侧末门显露，1605秒角色/门退出画面，1610秒进入蓝天环境；碰撞阈值、通关输入未核实。"
        l["ui_camera_art_audio"]["camera"] = "横向/竖向跟随长连续路线；不是固定单屏。"
    elif c in (1,2,3):
        l["win_condition"] = "未核实；条目仅记录可见路线，部分片段不含完整进门或转场。"
    elif (c,d,s) not in [(2,14,None)]:
        l["win_condition"] = "录像样本中的门附近动作之后进入下一小关或选关画面；精确接触判定未核实。"
    l["unverified"].append("路线根据抽样可见位移整理；没有按键日志，短时动作及因果触发仍须连续核验")

samples2 = []  # 旧每60秒索引存在HUD错配，已用逐关观察替代。
samples3 = []  # 撤回旧固定时间标签错配；用HUD逐关动态记录替代。
for c,samples in [(2,samples2),(3,samples3)]:
    for d,s,t in samples:
        l=by_id[f"{c}-{d}-{s}"]
        if l["spec_status"] == "unverified":
            l["spec_status"] = "video_index_only"
            l["evidence"] = [video_evidence(c,t,t,"single_frame_hud_label")]
            l["unverified"].append("目前仅核对录像中的门-小关标签；没有据此编造机关或解法")

catalog = [{"source_catalog_id": l["id"], "image_urls": l.get("source_images",[]),
            "mapping_to_working_level_id": None,
            "note": "网站称Step Images；不能自动认定步骤编号就是小关编号；旧网格及坐标失效。"}
           for l in legacy["levels"]]
counts = dict(Counter(l["spec_status"] for l in levels))
extra = []
for c,group,item,start,end,title,layout,changes,route in special.ROWS:
    extra.append({
        "id":f"extra-{c}-{group}-{item}",
        "chapter":c, "recording_group":group, "recording_order":item,
        "numbering_status":"provisional_observation_segment_not_official_level",
        "spec_status":"video_partial", "title":title,
        "layout":{"relative_description":layout, "coordinate_system":"相对位置，精确坐标未核实"},
        "mechanics":[{"description":changes,"trigger":None,"timing":None}],
        "solution_steps":[v.strip() for v in route.split("；") if v.strip()],
        "win_condition":None, "fail_conditions":None, "retry_rules":None,
        "hint_or_skip":None, "ready_for_1_to_1":False,
        "evidence":[video_evidence(c,start,end)],
        "unverified":["独立关卡边界及官方编号未核实，不并入普通关总数",
                      "机关输入、真假门、精确碰撞、失败恢复和音效未核实"]
    })
data = {
 "meta":{
   "schema_version":"2.0-evidence-audit",
   "game":"只有一道门 / Level Devil",
   "identity_status":"游戏系列身份有依据；中文渠道包、官方移动版、2026录像之间精确版本映射未核实。",
   "retrieved_at":"2026-11-20",
   "completion_status":"继续收集中；尚未达到全部关卡1:1重建要求",
   "source_version":None,
   "verified_total_levels":None,
   "working_catalog_slots":len(levels),
   "working_structure":{
      "1":{"doors":16,"slots":80,"status":"录像普通门与末门样本；逐关总数仍需完整独立清点"},
      "2":{"doors":14,"slots":66,"status":"同一录像已见13组×5及连续末门；全量第二独立来源仍缺"},
      "3":{"doors":16,"slots":76,"status":"逐关观察7组×5+旧连续末门1+新增8组×5；全量第二独立来源待补"}
   },
   "counts_by_status":counts,
   "ready_for_1_to_1_count":0,
   "gallery_image_count":len(catalog),
   "gallery_image_count_is_not_verified_game_total":True,
   "null_means":"未核实；不代表没有该机制",
   "revision_notes":[
      "撤回182作为所有版本总关卡数，撤回182–200范围推算",
      "撤回渠道v1.33.0与iOS1.33、录像内容完全一致的断言",
      "删除自动网格、误识别出生点及没有来源的机关参数",
      "撤回圆锯统一接触即死、镜头全固定、普通最终门必须五钥匙等泛化",
      "原182草稿保存在archive，仅供审计，不得作为实现输入"
      ,"本次撤回第二章旧每60秒单帧错配编号；末门实际1408–1500秒，旧1375–1425包含13-4与13-5"
      ,"本次回查第一章：10-5至553秒、11-1在572–574；撤回11-4宽坑、12-3矮柱和16-1至16-4旧错配布局，16-4为倒挂刺板而非承载圆物"
   ]
 },
 "levels":levels,
 "extra_content_observations":extra,
 "source_image_catalog":catalog,
 "special_content":{
    "first_chapter_keys":{"locations_reported":["1-1-4","1-4-5","1-7-5","1-13-1","1-15-5"],
                           "status":"攻略位置说法保留；本轮仅部分录像抽样，不作为全部采集操作规格",
                           "evidence":[video_evidence(1,1160,1260)],
                           "observations":[dict(k,evidence=[video_evidence(1,k["time_start_sec"],k["time_end_sec"])])
                                           for k in special.KEYS]},
    "first_chapter_secret_ending":{"status":"与普通16门结尾分离",
                                  "evidence":[video_evidence(1,1260,1420)]},
    "post_campaign_bonus_maps":{"status":"在三章录像结尾出现；门数、解锁条件和逐关流程未穷尽清点",
                               "evidence":[video_evidence(1,1285,1455),video_evidence(2,1502,1785),
                                           video_evidence(3,1640,1850)]}
 }
}
(OUT/"levels.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
for pattern in ["only-door-ch*-*-*-*-*.jpg","only-door-independent.jpg"]:
    for f in Path("/tmp").glob(pattern):
        shutil.copy2(f,EVIDENCE/f.name)
for f in Path("/tmp").glob("only-door-ch*-meta.json"):
    m=json.loads(f.read_text());m.pop("temporary_recording",None)
    (RESEARCH/f.name).write_text(json.dumps(m,ensure_ascii=False,indent=2))
first_view = json.loads(Path("/tmp/only-door-bili-view.json").read_text()).get("data") or {}
first_meta = {k:first_view.get(k) for k in ["title","cid","pages","pubdate","owner"]}
first_meta.update({"bvid":videos[1],"retrieved_at":"2026-11-20"})
(RESEARCH/"only-door-ch1-meta.json").write_text(json.dumps(first_meta,ensure_ascii=False,indent=2))
(RESEARCH/"original-text-guide.json").write_text(json.dumps(article,ensure_ascii=False,indent=2))
md = [
"# 《只有一道门》关卡资料与重建规格（持续收集版）",
"",
f"> 检索日期：2026-11-20。当前尚未达到全部关卡可1:1重建的验收条件。{counts.get('text_guide',0)+counts.get('video_partial',0)}条有文字攻略或录像部分路线资料；其余为标签索引或待核实记录。所有关卡仍缺精确碰撞、触发或输入参数，不应直接作为完整实现规格。",
"",
"## 1. 对象、版本与计数修订",
"",
"主研究对象是中文名《只有一道门》所指的 Unept《Level Devil》系列。PChome渠道页把两名称直接绑定；App Store与Steam是官方英文版来源。TapTap包、渠道1.33.0与官方1.33不能凭相同版本数字认定内容相等。[身份来源与候选](sources.md#identity)",
"",
"2026年三章攻略录像含EDITOR BETA、2-PLAYER和press space等桌面界面；平台和构建号没有显示。2025年另一作者的第三章末关录像显示手机三按钮。两者共通的旧末关可以互证，其余内容不能未经核对直接合并。[录像版本](sources.md#versions)",
"",
"App Store版本史1.35明确写第三部分末尾新增40关；2026录像第三章可见9–16门。旧图库第三章只列8组，因此旧稿遗漏了新版新增段。这是版本差异的证据，不能把约200与182的差额全归因于隐藏关。[S4](sources.md#s4)",
"",
"| 章节 | 工作编号 | 索引条目 | 状态 |",
"| --- | --- | --- | --- |",
"| 第一章 | 1–16门，每门1–5 | 80 | 全部有录像片段，前50条保留独立文字对照；全量独立清点未完成 |",
"| 第二章 | 1–13门×5，14-final长连续路线 | 66 | 全部有动态片段；未达到完整输入与双源总数核对 |",
"| 第三章 | 1–7门×5，8-final旧末关，9–16门×5新增段 | 76 | 全部有录像片段，旧末关有独立移动端录像对照；输入与触发仍缺 |",
"| 合计 | 工作索引，附加地图另列 | 222 | **不是已核实全游戏总数** |",
"",
"182只是旧图库的80+66+36张步骤图片数量。录像支持旧版末门是连续路线这一解释，但还未完成两个独立来源对所有关卡、章节和解锁顺序的穷尽核对。官方约200（移动）和约240（Steam）继续保留，不用222去替代它们。附加地图、钥匙房、秘密结局不混入上述计数。[计数证据](sources.md#counts)",
"",
"## 2. 数据读取规则",
"",
"`levels.json`采用证据优先的工作索引。`null`表示未核实；`spec_status`区分原文攻略、录像部分路线、仅标签和未核实；`ready_for_1_to_1`当前全部为false。`stage=null`用于连续末关，不能强拆成五小关。`evidence`保留定位链接和观察时段；时段是已查看片段，不是精确关卡边界。",
"",
"已删除旧稿自动生成的50×20网格：其色块分类把背景当碰撞面，画面中角色也不一定是出生点。精确出生点、墙、平台、刺、门和触发区要从重开初帧与连续录像重新标定。本版只写有来源的相对位置。",
"",
"原182条稿件保留于`../archive/superseded-182-draft/`，仅供审计。旧图库链接在JSON的`source_image_catalog`中保留，映射为空，避免把步骤图错误绑定到小关。",
"",
"## 3. 通用系统证据与限制",
"",
"- 左、右、跳三种输入有官方评论与移动录屏依据；具体键位、可变跳高、空中跳次数、速度和重力值未测。",
"- HUD有五格进度、钥匙计数、暂停/回退图标；录播右侧大门号来自视频标注，不能当原作UI复制。",
"- 普通第一章16门结尾时录像钥匙是1/5；五钥匙秘密路线在之后另演示。撤回“普通最终门必须五钥匙”。",
"- 第一章11-5及第二章1-5的圆形物有承载角色的画面；第一章16-4实际为倒挂刺板，旧承载描述撤回。不能把所有同形物统一设为接触即死，需分关测试碰撞与承载规则。",
"- 第二章连续末门和第三章8-final均有横向跟随镜头；撤回“全游戏固定单屏、不卷动”。",
"- 门会移位、多门可能先后出现；抵达最初门不保证结束。第三章8-final两份独立录像都显示须继续走到右侧新门。",
"- 所有机关的触发阈值、持续时间、周期、重试重置规则、提示/广告跳过、音效和音乐均未完成逐关验证。原稿0.1–0.2秒塌陷、0.3–0.6秒重生等无来源数字撤回。",
"- 这里只描述画面和玩法；研究接触的是公开攻略/录像，不提取或复用游戏安装包美术、音频资源。",
"",
"## 4. 第一章",
"",
"### 4.1 第1–10门：原始文字攻略",
"",
"下列50条直接对应光环助手2024-07-05原文，保留其简略程度和可能歧义，不添加无来源路线。原页面部分图片实际为GIF，链接逐关保留在JSON；尚未把这些GIF全部转换为触发时间轴。[S16](sources.md#s16)",
""
]
for door in range(1,11):
    md += [f"#### 第{door}门：{themes[door]}","",
           "| 编号 | 原文操作 | 未核实 |","| --- | --- | --- |"]
    for stage in range(1,6):
        quote=text_records[(door,stage)]["text"].replace("\n"," ").replace("|","\\|")
        md.append(f"| 1-{door}-{stage} | {quote} | 初始几何、触发参数、按键时序、判定和重试 |")
    md.append("")
md += ["### 4.2 第11–16门：本轮录像补充","",
       "以下是已观察路线，不等同于有按键日志的实测解法。布局采用相对位置；每条都保留未知项。观看证据联系表在`../research/evidence/`。",""]
def section(l):
    e=l["evidence"][0];start=e["time_start_sec"];end=e["time_end_sec"]
    stamp=lambda t:f"{t//60:02}:{t%60:02}"
    source=f'[{stamp(start)}–{stamp(end)}]({e["url"]})'
    lines=[f'#### {l["id"]}：{l.get("door_theme","")}','',
           f'证据：{source}。适用版本：{l["source_version"]}',
           '',f'**相对布局**：{l["layout"]["relative_description"]}',
           '',f'**可见机关变化**：{l["mechanics"][0]["description"]}',
           '',"**录像路线**："]
    lines += [f'{i}. {step}' for i,step in enumerate(l["solution_steps"],1)]
    if l.get("source_solution_quote"):
        lines += ["",f'**文字攻略对照（S16原文）**：{l["source_solution_quote"]}',
                  "","文字与录像分别保留；原文按键说法未被无按键日志的录像独立验证。"]
    lines += ['',f'**过关判定**：{l["win_condition"] or "未核实；抽样未覆盖完整末段。"}',
              '',"**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。",
              '',"**难度与设计意图（分析）**：",]
    if l.get("door_theme") in ["循环边界","上下翻转"]:
        lines += ["本关要求改变对空间连接或重力方向的预期；具体难度未经过玩家测试。"]
    elif "圆形" in l.get("door_theme",""):
        lines += ["难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。"]
    else:
        lines += ["难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。"]
    return lines+[""]
for l in levels:
    if l["chapter"]==1 and l["door"]>=11 and l["spec_status"]=="video_partial":
        md += section(l)
md += ["### 4.3 第1–10门：录像与文字对照","",
       "以下50条补入同编号录像的相对布局、变化与可见路线。文字原文仍保留；编号吻合不代表不同构建的触发与输入完全相同。",""]
for l in levels:
    if l["chapter"]==1 and l["door"]<=10 and l["spec_status"]=="video_partial":
        md += section(l)
md += ["## 5. 第二章","",
       "第1–13门全部65条已按实际画面补相对布局与动态片段；末门单独记录。旧每60秒标签索引存在错配，本轮撤回。未覆盖进门的片段保留判定缺口；录像中的钥匙补录、重试不并成单条连续成功路线。",""]
for l in levels:
    if l["chapter"]==2 and l["stage"] is not None and l["spec_status"]=="video_partial":
        md += section(l)
md += [
       "| 已看标签 | 录像定位 | 当前资料 |","| --- | --- | --- |"]
for d,s,t in samples2:
    md.append(f"| 2-{d}-{s} | [{t//60:02}:{t%60:02}](https://www.bilibili.com/video/{videos[2]}/?t={t}) | 标签核对，机关/解法未核实 |")
md += [""]
md += section(by_id["2-14-final"])
md += ["## 6. 第三章","",
       "### 6.1 第1–7门：按HUD重建的观察条目","",
       "本轮已补35个普通关的片段。旧固定时间单帧标签存在错配，全部撤回；短关的稀疏帧不作为完整解法。巨齿/双眼转场也不自动作为过关证据。",""]
for l in levels:
    if l["chapter"]==3 and l["door"]<=7 and l["spec_status"]=="video_partial":
        md += section(l)
md += ["### 6.2 旧版末关：两个独立作者的画面对照","",
       "2025-08-11手机录屏10–50秒与2026录播09:54–10:30显示相同斜坡、环形危险物、折返通道、虚线竖板与伸长末门走廊。旧版地图可见7个普通门及一个大型末门；新版完成此末门后出现第9门。这证实旧末关和新增段需要分开编号，不能把8-final写成Boss清怪房。[独立录像S9](sources.md#s9)",""]
md += section(by_id["3-8-final"])
md += ["### 6.3 新增第9–16门：已观察路线","",
       "这40条与旧末关分离保存。第10门多角色、第12门方形物、第14门倾斜运动和第15门特殊画面均保留独立机制；控制方式和内部参数未测。",""]
for l in levels:
    if l["chapter"]==3 and l["door"]>=9 and l["spec_status"]=="video_partial":
        md += section(l)
md += ["","## 7. 钥匙、秘密结局与附加地图","",
       "第一章录像19:20是普通结尾与第二部入口，钥匙1/5；20:20–21:00演示15-5相关第五把钥匙及5/5地图；21:20显示庆祝画面；其后还演示不同门序/隐藏路线。所有隐藏房间的数量、入口与流程仍未穷尽。五把钥匙的位置说法1-4、4-5、7-5、13-1、15-5保留为攻略线索，不冒充本轮全部实测。",
       "",
       "本次把录像中附加地图的五门组、特殊入口、庆祝房和隐藏长路线分别记录。以下编号只是录像观察段，不是原作官方编号，也不并入222个普通关工作槽位。未覆盖的关卡边界、解锁条件与正确门序继续保留未知。",
       ""]
for k in data["special_content"]["first_chapter_keys"]["observations"]:
    e=k["evidence"][0]
    md += [f'#### 钥匙线索 {k["location"]}',"",
           f'证据：[录像{e["time_start_sec"]}–{e["time_end_sec"]}秒]({e["url"]})。',
           "",k["observation"],""]
for l in extra:
    e=l["evidence"][0]
    md += [f'#### {l["id"]}：{l["title"]}',"",
           f'证据：[录像{e["time_start_sec"]}–{e["time_end_sec"]}秒]({e["url"]})。编号仅供追踪观察段。',
           "",f'**相对布局**：{l["layout"]["relative_description"]}',
           "",f'**可见变化**：{l["mechanics"][0]["description"]}',
           "",f'**录像路线**：{"；".join(l["solution_steps"])}',
           "","**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。",""]
md += ["## 8. 当前缺口与后续采集顺序","",
       "1. 先冻结用户所需具体版本：至少区分2025移动版旧第三章与2026新增40关后的内容。当前资料可继续按两个版本分支收集，不能默认同版。",
       "2. 按每次重开第一帧定位出生点、门、碰撞地面、全部危险物；对录像动作逐帧建立触发前后状态。",
       "3. 三章222个工作条目已有片段，第一章前50条保留文字对照；继续补各关出生、输入、进门与失败恢复，并核验原始GIF。",
       "4. 完整观看每个末门、隐藏房与附加地图，区分真实关卡、连续检查点和步骤截图。",
       "5. 用第二位独立作者或同版本实际游戏清点全部关卡、地图、通关顺序；补输入、时序和失败恢复参数后才能标1:1可实现。",
       "",
       "本版是修正后的继续收集成果，不能宣称全部拆解完成。"
]
(OUT/"level-spec.md").write_text("\n".join(md)+"\n")
print(json.dumps({"slots":len(levels),"counts":counts,"video_routes":len(obs.ROWS),
                  "text_quotes":len(text_records),"ready_for_1_to_1":0},ensure_ascii=False))
