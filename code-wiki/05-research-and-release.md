# 05 · 关卡考据与发布边界

第九组五关原作和本地浏览器均过门，本地五关连续进入2-10-1；124条已核来源、125个reference、222条本地路线。十三项蓝色地形掩码0差异；精确1:1与手机仍未通过。 [第九组当前证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-ninth-checkpoint.json)

[返回目录](README.md) · [运行时关卡数据](03-level-data.md) · [本地运行](04-running-and-testing.md)

## 两份数据各自回答什么

当前用户指定的基准是 [Poki《Level Devil》](https://poki.com/zh/g/level-devil)，不再用不同渠道包替代目标版本。现场构建、原作状态与复刻差异记录在 [Poki 对照](../2026-11-20/only-one-door-reverse/outputs/poki-baseline.md) 和 [结构化观察](../2026-11-20/only-one-door-reverse/research/poki-live-observations.json)。原先 222 个工作编号尚未在此构建完整清点。

| 文件 | 作用 | 能用来判断什么 |
| --- | --- | --- |
| [`replica/outputs/js/levels.js`](../2026-11-20/only-one-door-replica/outputs/js/levels.js) | 实现数据，供浏览器与 Node 直接加载 | 在复刻中有哪些几何、触发事件、通关路线 |
| [`reverse/outputs/levels.json`](../2026-11-20/only-one-door-reverse/outputs/levels.json) | 考据索引，包含普通关、附加观察、历史图库目录和特殊内容 | 证据来源、录像观察区间与未核实事项 |
| [`reverse/outputs/level-spec.md`](../2026-11-20/only-one-door-reverse/outputs/level-spec.md) | 可人读的分关资料 | 相对布局、可见机关变化与攻略摘录 |
| [`reverse/outputs/sources.md`](../2026-11-20/only-one-door-reverse/outputs/sources.md) | 来源目录、版本差异及证据限制 | 结论来自哪里、为何不能把不同版本的数量混算 |

当前游戏数组有219个唯一ID，研究JSON保留222个历史工作编号。真正2-2-3至5尚未实玩重建，当前只存在于考据待核实索引。字段仍不能互换：研究数据以`door`表示门号，以`stage: null`标记两个连续末关；游戏以`doorNo`表示门号，`door`是矩形实体，两个末关的`stage`是`1`。运行时不加载考据JSON，也没有从考据产物自动转译成游戏关卡的构建步骤。

查证具体关卡时，以 `lv.spec || lv.id` 查研究数据，再看 `evidence`、`spec_status` 和 `unverified`。录像跨度是观察区间，不是精确触发时间。考据 JSON 的 `verified_total_levels` 为 `null`，普通索引和 30 个附加观察都标记 `ready_for_1_to_1: false`；182 是历史图库步骤图计数。三种数字分别对应不同对象。

## 考据目录与脚本

下表以 `2026-11-20/only-one-door-reverse/` 为根目录。脚本没有进入游戏启动流程。

| 脚本或入口 | 输入与依赖 | 输出与职责 |
| --- | --- | --- |
| [`only_door_collect.py`](../2026-11-20/only-one-door-reverse/research/only_door_collect.py#L7-L34) | 位置参数 `chapter bvid`；Python 3、`curl`、网络和公开录像地址 | `api(url)` 请求录像信息与播放地址；写 `/tmp/only-door-ch{chapter}.mp4` 和对应元数据 JSON |
| [`only_door_sheet.py`](../2026-11-20/only-one-door-reverse/research/only_door_sheet.py#L1-L23) | `chapter start stop interval`（整数、秒）；本地录像、FFmpeg、Pillow | 在 `[start, stop)` 按 `interval` 抽帧，每批最多 20 张，并把带时间标注的联系表写入 `/tmp` |
| [`only_door_observations.py`](../2026-11-20/only-one-door-reverse/research/only_door_observations.py) / [`only_door_special.py`](../2026-11-20/only-one-door-reverse/research/only_door_special.py) | 手工整理的 `ROWS`；后者另有 `KEYS` | 普通关、附加片段和钥匙房的人工时间与画面记录；不是自动从画面识别关卡 |
| [`only_door_revise.py`](../2026-11-20/only-one-door-reverse/research/only_door_revise.py) | 历史 JSON、`original-text-guide.json`、人工记录、`/tmp/only-door-bili-view.json` 和可选抽帧/元数据文件 | `ParagraphParser` 提取攻略正文与图片链接，`video_evidence()` 构造时段证据，`section()` 格式化规格条目。写出 `outputs/levels.json`、`outputs/level-spec.md` 并导入证据快照；`sources.md` 不是这个脚本重建的产物 |
| [`verify_artifacts.py`](../2026-11-20/only-one-door-reverse/research/verify_artifacts.py) | Python 3 标准库和 `outputs/` 三份文件 | 核对 222 个工作编号、30 个附加观察、Markdown 条目、来源及时间上下界，生成 `research/artifact-audit.json` |
| [`update_poki_controls_evidence.py`](../2026-11-20/only-one-door-reverse/research/update_poki_controls_evidence.py) | 第五门正常游戏输入截图、连续画面及复刻测试日志 | 保存五个已实玩关卡的源证据，更新 JSON、分关规格与对照表；不进入游戏启动流程 |
| [`compare_poki_portals.py`](../2026-11-20/only-one-door-reverse/research/compare_poki_portals.py) | Python、Pillow、Node；冻结原作截图与当前浏览器Canvas | 输出五关初始几何色遮罩差异与并排PNG，排除HUD及运动实体；不是碰撞或1:1评分 |
| [`update_poki_portals_evidence.py`](../2026-11-20/only-one-door-reverse/research/update_poki_portals_evidence.py) | 第八门原作观察、可见/原生浏览器、失败路线、全量路线和E2E日志 | 检查实际结果后合并五关证据到规范、索引和基准，保留所有未标定项 |

当前前五门25关均有指定Poki正常游戏输入的过门记录。第五门保留了控刺往返、门前新增刺、冲顶后下降跨刺、前三段变向和末台不再变向的差异；原作[第五门完成地图](../2026-11-20/only-one-door-reverse/research/poki-live/1-5-5-completed-map.png)选中第六门。精确物理及触发范围仍未标定，全部`ready_for_1_to_1`继续为`false`。

第六门五关同样完成原作实玩与复刻浏览器验证，累计30关。冻结观察在[平台记录](../2026-11-20/only-one-door-reverse/research/poki-platform-observations.json)，原始连续帧在`research/poki-live/sixth-door-raw/`；`update_poki_platforms_evidence.py`合并当前证据到`levels.json`、逐关规格和Poki基准。第一关前端失败原因、第四关完整重现时序及精确参数继续保留为未知项；下一门为Springs。

第七门五关已完成原作实玩与复刻运行，累计35关。观察在[弹簧记录](../2026-11-20/only-one-door-reverse/research/poki-spring-observations.json)，原始帧在`research/poki-live/seventh-door-raw/`。[横线/基座测量](../2026-11-20/only-one-door-reverse/research/poki-spring-separation-measurements.json)与[两段腾空曲线](../2026-11-20/only-one-door-reverse/research/poki-spring-flight-comparison.json)提供不同检查方法的实质对照。`update_poki_springs_evidence.py`合并实际浏览器、原生输入和失败路线证据；`verify_artifacts.py`确认35个原作过门都有构建与保存画面对应。下一门为传送机关；精确1:1标记继续为`false`。

第八门五关已重建，累计40关有原作及本地过门证据。[传送观察](../2026-11-20/only-one-door-reverse/research/poki-portal-observations.json)保留第五关错误左选点死亡的反例，原始帧在`research/poki-live/eighth-door-raw/`。像素重查修正第一关坑底、第二关右房、第四关缩地计数及下台移位；初始几何对照与真实浏览器形成不同检查方法。首关成功时序丢失、第四关盲右最终结果、第五关最终出口坐标和移动诱饵精确触发仍有缺口，不能把通关或色遮罩相似度当完整1:1。原作现位于第九门第一关；误以为重放第八门的入口记录已移到`ninth-door-raw/`并注明纠正。

`research/evidence/` 保存抽帧 JPEG；`*-meta.json` 保存录像信息。`archive/superseded-182-draft/` 是旧稿审计留存，不能用作玩法或精确几何规格。

第九门五关已逐关原作实玩并重建，本地按钮顺序与过门均已核对，累计45关。[变形观察](../2026-11-20/only-one-door-reverse/research/poki-scale-observations.json)及`ninth-door-raw/`保留成功/失败连续帧与误判标签纠正，末关后的第十门入口证明转场成功。`compare_poki_scale.py`用冻结画面和当前浏览器色遮罩独立对照，发现并修正第二关上左缺墙；`update_poki_scale_evidence.py`核对浏览器按钮顺序、原生抽查、来源失败、全量路线与回归后合并规范、清单与基准。第三关末横线多一次校正跳及收缩锚点、第四关跑动支撑1.8倍仍属未精标假设；该轮结束时原作位于第十门第一关；最新第一关已过门，原作最新已通过第十门第五关，进入下一锯门首关。全主线、完整计数、旧关缺失分支及手机真机仍待完成，所有`ready_for_1_to_1=false`。

**维护建议：** 查看与核验现成产物无需重新联网。`only_door_revise.py` 有指向当前工作区的绝对路径，并会写 `outputs/`，不要作为日常游戏启动或项目构建命令。若需迁移后重建，先让脚本在隔离副本中可定位输入，尤其是额外需要的 `/tmp/only-door-bili-view.json`；检查生成文件差异，再决定是否替换。此次在临时副本中执行了资料审计；未重新下载录像或重建整条采集链。

## 可发布范围

把 [`only-one-door-replica/outputs/`](../2026-11-20/only-one-door-replica/outputs/) 作为静态站根目录，保留 `index.html` 与 `css/`、`js/`、`assets/` 的相对位置即可。测试、考据、Wiki 和临时截图不参与站点运行。现有 [静态分享 ZIP](../.trae-html-share-packages/2026-11-20/only-one-door-replica/outputs/index.html.zip) 是历史快照，未包含本轮 Poki 机关重做；代码修改不会自动刷新分享包或已发布页面。

发布时描述为可玩的浏览器复刻。旋转房间、横向弹体、可承载圆物、五钥匙秘密路线、长卷动和原版 HUD/广告流程没有完整复现；部分关卡以升降台、锯齿或单屏布局近似。`generated` 的名字来自门级主题，有同名机制不代表游戏实现相同。参见 [项目原 README](../2026-11-20/only-one-door-replica/outputs/README.md) 和 [原作证据限制](../2026-11-20/only-one-door-reverse/outputs/sources.md#counts)。

第十门第一关已核对原作进门及第二关后继，累计46关；[门关观察](../2026-11-20/only-one-door-reverse/research/poki-door-observations.json)和`update_poki_doors_first_evidence.py`合并对应规范与清单。当时第二关最后的存活路线仍未知，现已由完整返程和独立第三关后继确认；首帧起跳未生效和原生采样全黑已作为无效证据明确记录。原作现位于第三关，全部精确1:1标记为false。

第十门第二关[原作完整返程](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki10-2-fast-return-win.json)末尾原控制器误标failed，实际门内动画已打开；[独立后继](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki10-2-successor-confirmation-final.png)与无输入采样确认第三关及三个黑格。此修订保留原始失败标签，未改写日志。累计47关来源/本地过门，该轮结束原作位于第三关；全部`ready_for_1_to_1=false`。

第三关[连续原作记录](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki10-3-complete-route.json)在过门恶魔脸中断为outcome-needs-visible-confirmation；[独立后继](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki10-3-after-face-confirmation-final.png)及四黑格确认第四关。原标签保留；该脸部过渡固定/随机及长度尚未复核，本地尚未重建。累计48关，原作当前第四关；全部精确1:1仍为false。

第四关无跳输入的自动弹起、随门右移和最后右冲已实玩；来源后继确认第五关。重试时进度格绘入期间曾短暂只一黑格，后续独立Canvas恢复四黑格，不据此改换关编号。末段灰色边界合并了旧门与新门，不能将控制器跟随失败当作精确游戏限制。

update_poki_doors_fourth_evidence.py合并原作第四关、独立第五关后继和本地当前六次反弹/无跳路线。该轮累计49关来源/本地过门；随后第五关已通过并进入锯门首关。原作跟随失败的组件合并误差、750左缘推测纠正及恶魔脸未知范围均保留。

第五关[来源完成地图](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki10-5-after-face-confirmation-final.png)和[下一锯门首关](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki11-1-ready-confirmation-final.png)确认进度；原outcome-needs-visible-confirmation标签保留。jump-probe停在旧爆炸动画，不作为跳失败，延迟重绘样本成功。地图显示182仅是一条可见线索，真全量计数仍null。update_poki_doors_fifth_evidence.py核当前证据后合并，累计50关；继续第十一门。

指定Poki第十一门五关原作主要路线均通过，第五关上下轮换乘回地图。独立高度带追轮否定了把上轮当作会转向下层的解释。canonical已有来源/构建/截图的前20关旧video_partial标签按同一证据口径对齐，当前55个poki_live_mechanic_and_solution；ready仍全false，地图墓碑197是死亡计数，真实总数仍null。

第十二门原作五关以正常按键与可见Canvas证明主要路线，后继图及地图后进入第十三门独立确认成功；修正检测器的假失败、变鸟偏移假反转及末块移动导致的状态标签滞后。canonical当前60个poki_live_mechanic_and_solution；ready全false、真实总数仍null，墓碑210是死亡计数。

第十三门原作五关只用正常输入/可见Canvas，后继关与完成地图独立确认；当前本地五关浏览器主路线与错路通过。输入未接收、HUD误排除角色等假阴性已纠正。canonical65项poki_live_mechanic_and_solution、ready全false、真实总数null，继续第十四门/全主线及未验参数/支路/手机。

第十四门原作后继/完成地图和当前本地浏览器均确认主线；canonical70个poki_live_mechanic_and_solution，ready仍全false，真实总数仍null。追锯/14-4门可见性曾推翻初稿；本地13错路/重开、222回归通过。继续指定Poki第十五门和所有主线、未验分支/参数/手机。

第十五门研究中，前三小关有原作成功及后继关图；第四关仅前两按钮原作通过，独立攻略显示余下路线，第五关只见攻略。第三关继续向门下落的两种路线均被隐藏刺台推翻，实测采用最后安全台折返。已保存独立录像932..1011秒联系图；精确触发、第四/五关原作成功与本地重建待完成，canonical计数仍70，ready仍false。

第十五门已冻结原作五条成功主线及错误路线，15-5完成地图和第十六关后继是独立二轮确认；旧模板未替换，canonical仍70、ready仍false。下一步重建15门并做地形/物理对照、错路、当前浏览器/重开/回归，随后继续16及剩余内容。

**重建前记录**：第十五门原作成功后继和当前本地浏览器确认五关主线；canonical75个poki_live_mechanic_and_solution，ready仍全false、真实总数仍null。第十六门原作已进入，未通关未重建。原作第三关去程跳输入与本地简化左行的分支一致性待验；继续主线及参数/前门支路/过门脸地图/手机。

**重建前记录**：第十六门前三关来源主线已过门，第二、三关有完整成功录像及独立后继，当前进入第四关。后继第四关在等待后出现死亡提示，这不是第四关通过。第一关整段复验、最后两关原作核对和本地五关重建尚未完成；未合并为已复刻关卡，canonical仍75、ready全false。独立攻略仅作机制对照，精确参数仍以当前Poki实测为准。[终门来源与未决项](../2026-11-20/only-one-door-reverse/research/poki-finale-live-observations.json)。

**重建前记录**：第十六门原作五关主线已确认，第五关后结尾的景色门反复散粒弹回、Part2!紫门和完成地图也已实测。原作第四关终槽立即落下会被大锯杀死；延迟在右墙顶换边的完整路线成功。本地旧稿尚未替换、canonical仍75、ready仍全false；来源通关与本地复刻验收分开记录，继续16重建及PartII。

### 2026-11-25 · 终门本地重建与实测

canonical80个poki_live_mechanic_and_solution，ready全false、真实总数仍null。16-1原作需整段重录；16-4末柱和锯周期/最后等待、16-5速度或时间缩放尚有差异。原作结尾回PartII地图，本地回选关；地图/脸未完整复刻。继续PartII等剩余主线与参数、支路、计数和手机。

主机关与本地主要路线已通过，精确1:1仍未完成。16-1原作成功仍是三段连续记录，整段重录待补；16-2本地采用明确等待及填回时序，原作横推的两种时机、额外落块和门速度需标定；16-3升台一侧碰撞、隐形台边界和下门轨迹未精确量取；16-4锯端点/周期、末门柱缩去方式与源画面108高可见头部尚有差异，本地最后等0.3秒，原作等24采样帧，二者不得写成相同参数；16-5当前只降低跑速，原作是否整体时间缩放、巨型轮廓、抖屏和门动画未标定；未编号结尾返回的是本地选关，原作地图/恶魔眼动画尚未完整复刻。剩余PartII及后续主线、全量清点、前门支路和手机未验收。

### 2026-11-25 · Balls 本地重建与核验

Balls五个本地草稿已替换并在当前浏览器通关；第2至5关原作/本地主机关、错路和重开通过，累计84条主路线记录。首关慢追随只是可玩草稿，完整来源输入和近身追随机制尚缺，不计入核验。222是工作槽数，85个实现带reference，精确1:1全false、真实总数仍null。 [Balls来源与差距](../2026-11-20/only-one-door-reverse/research/poki-size-live-observations.json)

canonical计数84，首关仍`video_partial`。PNG对照纠正第2/4关误记顶梁；第3关重试相位、第四关圆球分离相位/门轨迹、第五关支撑曲面和下降起跳仍有参数缺口。HUD/角色/地图/脸和手机未验收。

补首关完整来源及追随机制，并继续PartII第二门与余下主线。16-1整段、精确参数/支路、地图与脸、真实总数和手机仍待完成。

### 2026-11-25 · Platforms归位与Part II入口恢复

Platforms复玩已正确归1-6-1至5，旧2-2重复计数撤回。当前84条来源/本地主路线、85个带reference实现；原作总数仍未核实，精确1:1全部false。真正Part II第二门已进入并采到绿色方柱/刺坑初态，尚未通关。 [地图与编号纠正](../2026-11-20/only-one-door-reverse/research/poki-second-door-live-observations.json)

旧2-2-1至5是误返第一组地图后重玩的Platforms，已归1-6-1至5，不增加来源通关计数。原始文件名保留作追溯。真正Part II第二门已经通过紫箭头进入：绿色房间、两个方柱和两段刺坑，首关出生78/222、门858/216；与Platforms布局不同。Balls位于已留证的紫色Part II地图，2-1映射保留。

主机关与桌面浏览器路线已经核验；精确1:1未完成。速度、跳跃、触发阈值、恢复/消失的时序、碰撞边界、首次进关/重试相位、HUD、人物动画、地图脸与手机仍需核验。

继续真正Part II第二门；补首关完整原作路线并重建。

### 2026-11-25 · 真正Part II第二门首关

真正Part II第二门首关已重建推箱填坑并通过当前浏览器主线、两错路、停推和R。来源/本地主路线85条、带reference实现86；本地现有218条运行路线通过，旧222仅历史工作槽数。来源首关分段留证，精确1:1及真实原作总数仍未核实。 [当前来源与推箱反例](../2026-11-20/only-one-door-reverse/research/poki-part-two-shapes-live-observations.json)

精确1:1未完成：推箱摩擦5000、重力1800、速度200、跳速420为可见轨迹调校值；反向推动、碰撞窗口、完整连续首关录像、人物/HUD和手机仍待核验。

继续真正Part II第二门第2至5关；补首关连续录像及精确参数。

### 2026-11-25 · 真正Part II第二门第二关

真正Part II第二门前两关已重建并通过当前浏览器主路、错路和R。当前86条来源/本地主路线、87个reference实现、219条本地运行路线；第2关连续来源录像确认三格后继。精确1:1、真实总数和手机仍未核验。 [当前原作与回挤/断口反例](../2026-11-20/only-one-door-reverse/research/poki-part-two-shapes-live-observations.json)

精确1:1未完成：回挤速度180、方块摩擦900、跳速420/重力1800与挡柱时间为重建值；梁端等待分支、完整形状边界、HUD/人物和手机仍待核验。

继续第三关浮台形状的主线与错路；当前只确认出生、几何和数段跳跃，不作通关声明。

### 2026-11-25 · 原作第三、四关连续通过，复刻待补（历史记录，见下方更新）

原作真正Part II第二门第三、四小关已连续实玩通过，分别以独立后继和四/五格HUD核验。这两关目前只有来源证据，尚未加入本地复刻；86条来源与本地主路、87个reference实现、219条运行路线保持不变。第五关搬箱填坑已走通，门前方形机关未通过，不能把五格HUD当作第五关通关。 [本轮连续原作与未完成项](../2026-11-20/only-one-door-reverse/research/poki-part-two-source-third-fourth-checkpoint.json)

先按当前来源重建2-2-3/4，并做浏览器主路、错误路径、R、地形对照和必要回归；继续第五关门前机关及所有后续主线。

### 2026-11-25 · 第三、四关已补入当前复刻

真正Part II第二门前四关已重建并通过当前浏览器主路、错路和R。当前88条来源/本地主路线、89个reference实现、221条本地运行路线；第3/4关有连续原作与独立后继。第5关门前机关、精确1:1、真实总数和手机仍未核验。 [来源与当前浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-source-third-fourth-checkpoint.json)

浏览器两条主路通过，一条直走被挡、三条错路死亡，两个R恢复通过。纯色初态地形掩码与原作截图一致；动态縮块和消失时序尚未复现。下一步继续第5关门前方形机关及后续主线。

### 2026-11-25 · 第五关填坑传送与抢跑返程已核实

真正Part II第二门五关已重建并通过当前浏览器主路、错路和R。当前89条来源/本地主路线、90个reference实现、222条本地运行路线；第5关连续原作确认填坑后传回顶层再抢跑回图。继续第三门及后续主线；精确1:1、真实总数和手机仍未核验。 [第5关来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-fifth-checkpoint.json)

浏览器：主路通过、漏箱落刺、传送后停留被齿轮追击、R完整恢复；222条本地路线与已有推箱/公共机制回归通过。

### 2026-11-25 · 第三门升块通道前两关已实玩

真正Part II第三门前两关已重建并通过当前浏览器主路、错路和R。累计91条来源/本地主路、92个reference实现、222条本地运行路线；第三关已进入，盲走错路已留证，继续全部后续主线。精确1:1、真实总数和手机仍未核验。 [前两关来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-tunnels-checkpoint.json)

第一关升块登顶/顶棚填坑；第二关窄台触发退开、宽台借升/门前接跳。原作后继HUD确认；第一关源录像仍分段，精确动力学未核实。

### 2026-11-25 · 第三门升柱背推与扩坑已实玩

Part II第三门前三关已原作通过并重建，当前浏览器主路、错路与R核验；累计92条来源/本地主路、93个reference、222条本地路线。第三关新增背推和末坑加宽，第四关已进入。动态精确1:1、真实总数和手机未核验。 [前三关来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-tunnels-checkpoint.json)

第三关以第四关稳定四格HUD确认，1主路/4错路/5次R和222路线已通过。初态地形掩码单独计算，不能代替动态与手机验收。

### 2026-11-25 · 第三门五井与窄刺门槽已实玩

Part II第三门前四关已原作通过并重建，累计93条来源/本地主路、94个reference、222条本地路线。第四关五井与窄刺门槽主路、错路和R已跑；第五关实玩中。动态精确1:1、真实总数和手机未核验。 [前四关来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-tunnels-checkpoint.json)

第四关以第五房间稳定五格HUD确认。本地1主路、2刺死亡、1晚松键停壁和4次R通过；初态地形与刺形掩码IoU为1.0，不能代替物理和手机验收。

### 2026-11-25 · 第三门五关实玩与凹室升球已重建

Part II第三门五关已原作通过并重建，累计94条来源/本地主路、95个reference、222条本地路线。第五关中洞、侧刺、凹室升球主路/错路/R已跑；继续第四门。动态精确1:1、真实总数和手机未核验。 [五关来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-tunnels-checkpoint.json)

第五关原作过门后稳定完成地图确认。本地1主路、3死亡反例、4次R通过；中洞采用pit切口避免把角色横向带出。初态地形掩码只核几何，不证明动态或手机一致。

### 2026-11-25 · 第四门旋转墙与三块反转板

Part II第四门前两关原作通过并重建，累计96条来源/本地主路、97个reference、222条本地路线。旋转墙与三板主路、四反例、六次R通过；继续第三关大方块。动态精确1:1、真实总数、HUD和手机未核验。 [旋转机关来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-fourth-door-checkpoint.json)

独立边线拟合测得旋转墙中心约(12,198)、宽252；本地使用四顶点旋转体与斜面承载。两个初态地形掩码匹配，单角度截图只核轮廓，不证明时序与接触一致。

### 2026-11-25 · 旋转方块与延迟伸桥

Part II第四门第三关原作完整通路与本地实玩通过；累计97条来源/本地主路、98个reference、222条本地路线。抬升桥撤回、旋转方块与延迟伸桥已重建，一主路、两失败路线、三次R通过；继续第四关。动态精确1:1、真实总数、HUD和手机未核验。 [方块关来源与实玩证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-rotation-3-source.json)

原作完整路线与稳定第四关已记录；本地一主路、两失败路线、三次R及222条回归通过。初态地形匹配，桥支点/撤回、方块转速变化、伸桥触发与接触、HUD、手机仍需精确核验。

### 2026-11-25 · 竖柱下移与翻板折返

Part II第四门第四关原作与本地实玩通过；累计98条来源/本地主路、99个reference、222条本地路线。竖柱退开下移与三板翻转已重建，一主路、两失败路线、三次R通过；继续第五关。动态精确1:1、真实总数、HUD和手机未核验。 [竖柱翻板关来源与实玩证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-rotation-4-source.json)

原作完整通路及稳定第五关已记录；本地一主路、两条跌落反例、三次R与222路线回归通过。初态与竖柱下移后的两幅静态地形匹配；速度、触发窗口、陡坡脱离、画面外竖柱长度、门、角色、HUD和手机仍需精确核验。

### 2026-11-25 · 移动长板与齿轮反追

Part II第四门五关原作与本地实玩通过；累计99条来源/本地主路、100个reference、222条本地路线。第五关已重建长板绕行与齿轮移位反追，一主路、三失败路线、四次R通过。继续原作后续主线；动态精确1:1、真实总数、HUD和手机未核验。 [第五关来源与实玩证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-rotation-5-source.json)

原作通路已按三段连续录像记录。本地完整路线、直走跌落、被动乘板撞下右齿轮、不躲反追撞中齿轮及四次R通过，222路线与共享回归通过。初态长板掩码匹配；动态图仅按相近状态比较。精确轨迹、角速、触发、滑落摩擦、齿轮轮廓、角色、门、HUD和手机仍未核验。

### 2026-11-25 · 格子门前四关重建与连续实玩

Part II第五门前四关原作与本地连续实玩通过；累计103条已核来源/本地主路、104个reference、222条本地路线。四条主路、七个反例/替代路线、十一回R和36px松键整格完成已核验。初态静态墙体在列明排除区外像素一致；第五关、动态精确1:1、真实总数、HUD和手机仍待核验。 [格子门来源与实玩证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-grid-checkpoint.json)

运行模块：`part-two-grid.js` 与冻结PNG生成的 `part-two-grid-geometry.js`。核心新增整格承诺步进、地图阶段替换和共享传送使用计数；不用普通跳跃模拟格子移动。第五关旧占位实现尚未替换，222路线通过不能证明其原作对应性。

### 2026-11-25 · 第五格子门五关实玩

Part II第五门五关原作与本地连续实玩通过；累计104条已核来源、105个reference、222条本地路线。五条主路、十一项反例/替代路线、十六次R已核验；初态墙体与上排两处移动块掩码在列明排除区外一致。机关精确动态、角色剪影、HUD、真实总数与手机仍待核验，继续第六门。 [五关连续与对照证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-grid-checkpoint.json)

第五关由键盘控制主块；低处横移不携带角色，上排伴随块侧推，撤块后落门。左侧与顶部凸块按冻结帧收回。原作第五关现有两段无重试连续采集，单段完整采集仍待补齐，精确1:1保持未通过。

### 2026-11-25 · 第六落物门前两关重建

第六落物门前两关原作与本地连续实玩通过；累计106条已核来源、107个reference、222条本地路线。两条主路、五项反例、R重开与自动进入第三关已核验；指定地形、刺与支点像素区域一致。时速、碎片、精确碰撞、角色、HUD、真实总数和手机仍待核验，精确1:1保持未通过。 [落物门实玩与像素证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-checkpoint.json)

第1关触发成排落物后退到最左侧避开碎裂；第2关借四个保留支点登阶和跨刺坑，末级先退开等第一只碎裂。运行时新增通用落物、可携带支点、碎片和平台碰撞，当前浏览器连续进入2-6-3。来源原始哈希保持一致。

### 2026-11-25 · 第六落物门第三关重建

第六落物门前三关原作与本地实玩通过，连续进入第四关；累计107条已核来源、108个reference、222条本地路线。第三关四轮空缺、横移诱骗、滚罐、五项反例和R重试已核验；指定地形与两种罐子轮廓一致。原生动态、精确碰撞、HUD、真实总数和手机仍待核，精确1:1未通过。 [落物门实玩与像素证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-checkpoint.json)

第三关先站第一空缺，第二轮两只罐子在空中右移108像素，略向右移动即可留在重合安全区；等碎裂后进入第三、四空缺，最后向右跳过沿地面左滚的罐子。

### 2026-11-25 · 第六门第四关原作通过

第六门前三关原作与本地实玩通过；第四关原作完整通关并独立确认第五关，第四关本地待重建。双按钮改向加速、四轮碎裂后抢先离开和门前挡块已实玩确认；107条已核来源、108个reference、222条本地路线。精确1:1未通过。 [第六门证据与进度](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-checkpoint.json)

### 2026-11-25 · 第六落物门第四关重建

第六落物门前四关原作与本地实玩通过，连续进入第五关；累计108条已核来源、109个reference、222条本地路线。第四关双按钮改向加速、五排落罐和出口升块已重建；六项反例、R重试、所选地形按钮罐子轮廓及排布已核验。原生动态、精确碰撞、HUD、真实总数和手机仍待核，精确1:1未通过。 [落物门实玩与像素证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-checkpoint.json)

第一按钮使方向反转并减速，第二按钮出现时收掉第一按钮；等第三轮碎片后踩第二按钮，恢复方向并加速。第四轮清掉后立即左跑，跳过门前升起的挡块。

### 2026-11-25 · 第六落物门第五关实玩探索

第五关已实玩到第二层中央掩护：等待后左右交替缺口分别出现在138..174和786..822；站在中央可存活。后续层、整关通关及第五关重建仍待验证。 [第五关原作探索](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-5-exploration.json)

### 2026-11-25 · 第六门第五关原作通关

第五关通过连续两段原作采集通关，并独立确认地图和第七门第一关。第三、四层使用左侧掩护，最后一层使用右侧再生掩护；出口与左墙在最后机关期间退开。单段完整来源、本地第五关重建及验证待完成；精确1:1未通过。 [第五关原作证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-5-source.json)

### 2026-11-25 · 第六落物门第五关重建

第六落物门五关原作通关与本地实玩通过，本地整门连续进入第七门；累计109条已核来源、110个reference、222条本地路线。第五关交替缺口、移位与再生掩护、自动退门已重建；七项反例、八次R重试、十项PNG地形对照和一项逐帧像素行对照已核验。第五关原作单段记录、原生动态、HUD、真实总数和手机仍待核；精确1:1未通过。 [落物门实玩与像素证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-sixth-checkpoint.json)

第三层退到左移掩护；第四层先右行触发再回退，停在左侧未触发不算躲过机关。最终层待在右侧再生掩护下，门与左墙在落罐期间自行退开，等碎裂后沿底层进入新门位。

### 2026-11-25 · 第七弹体组重建与实玩

第七弹体组五关原作通过且本地浏览器重建通过；五关连续进入第八组。累计114条已核来源、115个reference、222条本地路线；11条对照路线、R复位与五张初始蓝色地形像素核对已通过。第一关以独立后继确认、第五关为两段续接；射击/追踪参数、精确碰撞、动态像素、HUD、真实总数和手机待核，精确1:1未通过。 [第七组来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-seventh-checkpoint.json)

poki-part-two-seventh-1..5-source.json 保留原作按键与可见画面。第一关原记录误把出口转场标为 dead，独立后继证实通过；第五关出口由两段续接确认。没有将原始失败标记改成成功，也没有发布。

### 2026-11-25 · 第八自动弹跳组前三关重建

第八自动弹跳组前三关原作过门并在本地浏览器走通，连续进入第四关；117条已核来源、118个reference、222条本地路线。10条对照、R、初始蓝色像素通过；第一关失败碰撞/时序仍有差距，第四原作未过门，精确1:1与手机待核。 [第八组来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-eighth-checkpoint.json)

part-two-bounces.js 替换2-8-1..3；自动弹跳在落地触点处理后发起，manualJumpDisabled 保留原作按跳不改弹高。第四、五关仍待原作取证。

### 2026-11-25 · 第八组后两关重建与五关连续实玩

第八组五关原作和本地浏览器均过门，五关连续进入第九组；119条已核来源、120个reference、222条本地路线。后两关初始/机关蓝色地形掩码0差异；精确时序、碰撞、完整画面与手机仍未通过。 [第八组当前证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-eighth-checkpoint.json)

第八组五关原作和本地浏览器均过门，本地五关连续进入2-9-1；初始及机关前后蓝色地形掩码匹配。第四自动跳延迟、天花板/长排时序与碰撞仍为重建参数；第五中央坑由近落地才逐渐展开，晚第三跳与停中央两条本地替代路线也能过门，原作同输入尚未对齐；本地无顶空跳最高头部y=7并存活，原作同输入/上边界死法仍未对齐；前三关已有失败碰撞/单段证据缺口、动态原生全RGB、HUD、角色和门轮廓、地图、真实总数与手机待核。精确1:1未通过。

### 2026-11-26 · 第九组重建与五关连续实玩

第九组五关原作和本地浏览器均过门，本地五关连续进入2-10-1；124条已核来源、125个reference、222条本地路线。十三项蓝色地形掩码0差异；精确1:1与手机仍未通过。 [第九组当前证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-ninth-checkpoint.json)

第九组五关原作已过门，第三关原作仍为三段连续接续证据；五关本地浏览器主路、机关复位和五关连续后继均验证。十三项初始/机关蓝色地形掩码匹配，第二关原生PNG经最近邻缩放作几何对照；本地18宽角色、420起跳速度及墙体/圆锯/门/假台触发均为重建参数，失败窗口、精确碰撞和时序、原生动态全RGB、HUD、门与角色、地图、真实总数及手机待核；精确1:1未通过。
