# 《只有一道门》关卡资料与重建规格（持续收集版）

> 检索日期：2026-11-20。当前尚未达到全部关卡可1:1重建的验收条件。222条有文字攻略或录像部分路线资料；其余为标签索引或待核实记录。所有关卡仍缺精确碰撞、触发或输入参数，不应直接作为完整实现规格。

## 1. 对象、版本与计数修订

主研究对象是中文名《只有一道门》所指的 Unept《Level Devil》系列。PChome渠道页把两名称直接绑定；App Store与Steam是官方英文版来源。TapTap包、渠道1.33.0与官方1.33不能凭相同版本数字认定内容相等。[身份来源与候选](sources.md#identity)

2026年三章攻略录像含EDITOR BETA、2-PLAYER和press space等桌面界面；平台和构建号没有显示。2025年另一作者的第三章末关录像显示手机三按钮。两者共通的旧末关可以互证，其余内容不能未经核对直接合并。[录像版本](sources.md#versions)

App Store版本史1.35明确写第三部分末尾新增40关；2026录像第三章可见9–16门。旧图库第三章只列8组，因此旧稿遗漏了新版新增段。这是版本差异的证据，不能把约200与182的差额全归因于隐藏关。[S4](sources.md#s4)

| 章节 | 工作编号 | 索引条目 | 状态 |
| --- | --- | --- | --- |
| 第一章 | 1–16门，每门1–5 | 80 | 全部有录像片段，前50条保留独立文字对照；全量独立清点未完成 |
| 第二章 | 1–13门×5，14-final长连续路线 | 66 | 全部有动态片段；未达到完整输入与双源总数核对 |
| 第三章 | 1–7门×5，8-final旧末关，9–16门×5新增段 | 76 | 全部有录像片段，旧末关有独立移动端录像对照；输入与触发仍缺 |
| 合计 | 工作索引，附加地图另列 | 222 | **不是已核实全游戏总数** |

182只是旧图库的80+66+36张步骤图片数量。录像支持旧版末门是连续路线这一解释，但还未完成两个独立来源对所有关卡、章节和解锁顺序的穷尽核对。官方约200（移动）和约240（Steam）继续保留，不用222去替代它们。附加地图、钥匙房、秘密结局不混入上述计数。[计数证据](sources.md#counts)

## 2. 数据读取规则

`levels.json`采用证据优先的工作索引。`null`表示未核实；`spec_status`区分原文攻略、录像部分路线、仅标签和未核实；`ready_for_1_to_1`当前全部为false。`stage=null`用于连续末关，不能强拆成五小关。`evidence`保留定位链接和观察时段；时段是已查看片段，不是精确关卡边界。

已删除旧稿自动生成的50×20网格：其色块分类把背景当碰撞面，画面中角色也不一定是出生点。精确出生点、墙、平台、刺、门和触发区要从重开初帧与连续录像重新标定。本版保留有来源的相对位置；指定Poki前十五关另提供截图按960×540归一化取整的画面坐标，这些数值不等于原作碰撞或触发参数。

原182条稿件保留于`../archive/superseded-182-draft/`，仅供审计。旧图库链接在JSON的`source_image_catalog`中保留，映射为空，避免把步骤图错误绑定到小关。

## 3. 通用系统证据与限制

- 左、右、跳三种输入有官方评论与移动录屏依据；具体键位、可变跳高、空中跳次数、速度和重力值未测。
- HUD有五格进度、钥匙计数、暂停/回退图标；录播右侧大门号来自视频标注，不能当原作UI复制。
- 普通第一章16门结尾时录像钥匙是1/5；五钥匙秘密路线在之后另演示。撤回“普通最终门必须五钥匙”。
- 第一章11-5及第二章1-5的圆形物有承载角色的画面；第一章16-4实际为倒挂刺板，旧承载描述撤回。不能把所有同形物统一设为接触即死，需分关测试碰撞与承载规则。
- 第二章连续末门和第三章8-final均有横向跟随镜头；撤回“全游戏固定单屏、不卷动”。
- 门会移位、多门可能先后出现；抵达最初门不保证结束。第三章8-final两份独立录像都显示须继续走到右侧新门。
- 所有机关的触发阈值、持续时间、周期、重试重置规则、提示/广告跳过、音效和音乐均未完成逐关验证。原稿0.1–0.2秒塌陷、0.3–0.6秒重生等无来源数字撤回。
- 这里只描述画面和玩法；研究接触的是公开攻略/录像，不提取或复用游戏安装包美术、音频资源。

## 4. 第一章

### 4.1 第1–10门：原始文字攻略

下列50条直接对应光环助手2024-07-05原文，保留其简略程度和可能歧义，不添加无来源路线。原页面部分图片实际为GIF，链接逐关保留在JSON；尚未把这些GIF全部转换为触发时间轴。[S16](sources.md#s16)

#### 第1门：陷阱变化

| 编号 | 原文操作 | 未核实 |
| --- | --- | --- |
| 1-1-1 | 前面可以走快一点，后面走慢一点看到陷阱之后直接跳过去 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-1-2 | 连跳 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-1-3 | 陷阱会向前移动 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-1-4 | 陷阱会加大，跳过陷阱后快速移动 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-1-5 | 等待陷阱范围停止加大时，可以在原地保持不动，等待第二个陷阱出现后跳过陷阱 | 初始几何、触发参数、按键时序、判定和重试 |

#### 第2门：碰钉移动

| 编号 | 原文操作 | 未核实 |
| --- | --- | --- |
| 1-2-1 | 第二个碰钉会向前移动，快走到第二个碰钉，可以走慢一点，等待碰钉移动完成后，再跳过碰钉 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-2-2 | 第二个碰钉会向后移动，进行小范围前后移动，等待碰钉加载完成。第三个碰钉停止向前移动后，往回走一步，再跳过碰钉 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-2-3 | 往碰钉方向跳下去，等待第二个碰钉出现后，跟着碰钉移动，在没有遮挡物的情况下进行跳过碰钉 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-2-4 | 上楼梯时，后面会有碰钉跟着你，快速移动跳跃上完楼梯 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-2-5 | 看见碰钉后，停止向前，快速往回走到初始地，等待碰钉移动完之后，再快速移动（后面也会有碰钉跟着） | 初始几何、触发参数、按键时序、判定和重试 |

#### 第3门：高柱移动

| 编号 | 原文操作 | 未核实 |
| --- | --- | --- |
| 1-3-1 | 跳过陷阱后，往前移动两步，等到高柱出来后，往回跳过陷阱，再次跳过陷阱 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-3-2 | 快速移动前进 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-3-3 | 跳过高柱后，快速跳动移过 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-3-4 | 快到陷阱时跳到高柱上站着，快到平台时就跳上去 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-3-5 | 快速移动到陷阱前面站着不动，高柱下去后，跳过陷阱（后面会有钉子） | 初始几何、触发参数、按键时序、判定和重试 |

#### 第4门：圆点移动

| 编号 | 原文操作 | 未核实 |
| --- | --- | --- |
| 1-4-1 | 把全部的圆点给吃完，吃到倒数第二个圆点的时候，要奋力跳跃到平台上，返回吃掉最后一颗圆点 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-4-2 | 跳到圆点上进行移动，最后两个圆点需要跳跃配合 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-4-3 | 快速移动前进 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-4-4 | 跳到3个圆点上 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-4-5 | 跳跃台阶（注意不要碰到圆点） | 初始几何、触发参数、按键时序、判定和重试 |

#### 第5门：左右按键反方向

| 编号 | 原文操作 | 未核实 |
| --- | --- | --- |
| 1-5-1 | 按左键向前移动 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-5-2 | 按右键进行跳跃移动 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-5-3 | 按左键移动，钉子会向上移动 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-5-4 | 跳跃时要避开上面的钉子 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-5-5 | 按左键向前移动通过第一个陷阱，按右键向前移动通过第二个陷阱，按左键向前移动通过第三个陷阱，按右键向前移动通过第四个陷阱 | 初始几何、触发参数、按键时序、判定和重试 |

#### 第6门：浮木移动

| 编号 | 原文操作 | 未核实 |
| --- | --- | --- |
| 1-6-1 | 跳到浮木中间（前后浮木会掉） | 初始几何、触发参数、按键时序、判定和重试 |
| 1-6-2 | 当浮木往后移动时，连续跳跃到前面浮木上 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-6-3 | 前后跳跃到浮木上 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-6-4 | 一开始先不要跳到浮木上（浮木会消失），等待浮木重新出现之后，再跳到浮木上（最后一个浮木会再次消失，等第二次浮木重新出现的时候再跳） | 初始几何、触发参数、按键时序、判定和重试 |
| 1-6-5 | 连续跳跃到倒数第二根浮木上，等到浮木上升到与平台相同位置时，再次跳跃到平台上 | 初始几何、触发参数、按键时序、判定和重试 |

#### 第7门：弹跳台

| 编号 | 原文操作 | 未核实 |
| --- | --- | --- |
| 1-7-1 | 移动到弹跳台上后会出现钉子，跳跃避开（弹跳台向下时跳跃效果更佳） | 初始几何、触发参数、按键时序、判定和重试 |
| 1-7-2 | 第一个和第三个陷阱掉下去之后会有弹跳台，在第三个陷阱的时候，跳回高处弹跳台，再跳过陷阱和钉子（第二个平台有钉子，跳过去后，钉子会自动消失） | 初始几何、触发参数、按键时序、判定和重试 |
| 1-7-3 | 跟着弹跳台进行移动跳跃 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-7-4 | 第一个弹跳台会移动，跳下去之后，往左移动一下，停在弹跳台后再跳到台阶上。最后一个弹跳台上方会有钉子，慢慢移动，等到弹跳台出现后，再跳跃过去（比较难） | 初始几何、触发参数、按键时序、判定和重试 |
| 1-7-5 | 跳到弹跳台的时候不要着急跳到下一个，弹跳台会移动一下，等稳定之后再跳 | 初始几何、触发参数、按键时序、判定和重试 |

#### 第8门：旋涡

| 编号 | 原文操作 | 未核实 |
| --- | --- | --- |
| 1-8-1 | 进入旋涡传送到下一个旋涡面前，进入最后一个旋涡往回移动一下，否则会碰钉 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-8-2 | 进入旋涡之后会瞬移，在第二个浮木的时候需要等待第一个旋涡到达，第三个旋涡也会移动，往前移动一下 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-8-3 | 开局不要往下跳，跟着移动旋涡跳过去，跳到最后一个旋涡往前移一步 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-8-4 | 瞬移到第六个旋涡时，往回走一步，不要动，掉下去后跳到旋涡上 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-8-5 | 站台时，跳到第二个旋涡；第一个浮木时，先是跳右边，再跳左边；第二个浮木跳左边 | 初始几何、触发参数、按键时序、判定和重试 |

#### 第9门：人物变化

| 编号 | 原文操作 | 未核实 |
| --- | --- | --- |
| 1-9-1 | 往前走一步踩到踏步使人物变长，再陷阱面前跳一下使人物缩小，走过陷阱后，再踩踏一下，人物变大之后，快速移动 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-9-2 | 往后走，人物变大→再跳一下，人物变大→跳过陷阱后，人物再次变大→往回跳过陷阱，使人物变成正常 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-9-3 | 往后走，人物变扁→往后走，跳过陷阱踩踏，人物变宽→跳过陷阱后一直跳跃 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-9-4 | 往后走，人物变宽后一直跳跃，最后跳到终点的平台上后，一直按左键往前走 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-9-5 | 往回走，人物变小跳下陷阱，人物变化三次（中→左→右），最后跳到弹跳台上 | 初始几何、触发参数、按键时序、判定和重试 |

#### 第10门：逃生门移动

| 编号 | 原文操作 | 未核实 |
| --- | --- | --- |
| 1-10-1 | 接近门时会有钉子出现且逃生门会向前移动，跳过两个钉子后，往回移动跳跃到第二个逃生门（完全跳过后快速移动，后面钉子会移动） | 初始几何、触发参数、按键时序、判定和重试 |
| 1-10-2 | 移动跳跃到逃生门，门不会动，返回走时，快速移动跳跃通过逃生门（逃生门会被压低） | 初始几何、触发参数、按键时序、判定和重试 |
| 1-10-3 | 到有钉子那一层后，慢点移动（会出现钉子），跳过钉子后，再跳到逃生门 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-10-4 | 跟着逃生门一直移动跳跃，最后跳到最终的逃生门 | 初始几何、触发参数、按键时序、判定和重试 |
| 1-10-5 | 按左键使逃生门移动跳跃至你自己面前 | 初始几何、触发参数、按键时序、判定和重试 |

### 4.2 第11–16门：本轮录像补充

以下是已观察路线，不等同于有按键日志的实测解法。布局采用相对位置；每条都保留未知项。观看证据联系表在`../research/evidence/`。

#### 1-11-1：越过停锯后大锯追来

指定基准：[Poki](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"room": {"left": 30, "right": 930, "ceiling": 36}, "floor": {"x": 66, "y": 360, "w": 828, "h": 108}, "idle_black_player": {"x": 142, "y": 331, "w": 11, "h": 29}, "door_outer": {"x": 822, "y": 324, "w": 36, "h": 36}}`。

**原作主要解法**：随往返锯接近，距约90时跳越；锯停顿、变大后从身后追来，继续向右进入门。

**失败**：地面直接冲锯会死；越锯后停留会被变大后追击赶上。

**旧稿问题**：旧稿是两个固定圆锯，位置、数量与越过后的停顿变大追击均不符。

**证据**：[记录1](../research/poki-live/eleventh-door-raw/poki11-1-approach-and-stop.json)、[记录2](../research/poki-live/eleventh-door-raw/poki11-1-idle-cycle.json)、[记录3](../research/poki-live/eleventh-door-raw/poki11-1-first-crossing.json)、[记录4](../research/poki-live/eleventh-door-raw/poki11-1-exit-confirmation.json)、[记录5](../research/../../only-one-door-replica/tests/1-11-1-saws-start.png)、[记录6](../research/../../only-one-door-replica/tests/1-11-1-saws-event-0.png)、[记录7](../research/../../only-one-door-replica/tests/poki-saws-browser.json)、[记录8](../research/../../only-one-door-replica/tests/poki-saws-fidelity-second.log)、[记录9](../research/poki-saws-jump-comparison.json)、[记录10](../research/poki-saws-terrain-comparison.json)。

**当前范围**：原作主要路线与本地浏览器过门、死亡反例及像素/跳弧对照。精确1:1仍未完成：圆锯齿形与碰撞比例、原始速度常量、触发边界和重开相位未精标；第三关右下横条/底座只核外观，弹跳支路未实测；第五关轮侧接触和第二次原作换乘未确认；恶魔脸/地图过渡、全部主线、真实总数及手机待验。 `ready_for_1_to_1=false`。

#### 1-11-2：停锯再从背后高速冲刺

指定基准：[Poki](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"room": {"left": 30, "right": 930, "ceiling": 36}, "floor": {"x": 102, "y": 360, "w": 756, "h": 108}, "idle_black_player": {"x": 142, "y": 331, "w": 11, "h": 29}, "door_outer": {"x": 822, "y": 324, "w": 36, "h": 36}}`。

**原作主要解法**：在锯左侧等它向右接近折返点，再跑到约310起跳；锯停住，越过约564释放高速后追，约636再次跳过后追锯，向右进门。

**失败**：过早跳、迎着左折返锯跳都可能落在锯上；只跳第一下会被高速背后冲刺撞死。

**旧稿问题**：旧稿是三个固定圆锯，缺窄往返、第一次越过停住和高速背后冲刺。

**证据**：[记录1](../research/poki-live/eleventh-door-raw/poki11-2-first-crossing.json)、[记录2](../research/poki-live/eleventh-door-raw/poki11-2-head-on-crossing.json)、[记录3](../research/poki-live/eleventh-door-raw/poki11-2-wait-turn-crossing.json)、[记录4](../research/poki-live/eleventh-door-raw/poki11-2-double-crossing.json)、[记录5](../research/poki-live/eleventh-door-raw/poki11-2-successor-confirmation.json)、[记录6](../research/../../only-one-door-replica/tests/1-11-2-saws-start.png)、[记录7](../research/../../only-one-door-replica/tests/1-11-2-saws-event-0.png)、[记录8](../research/../../only-one-door-replica/tests/1-11-2-saws-event-1.png)、[记录9](../research/../../only-one-door-replica/tests/1-11-2-saws-event-2.png)、[记录10](../research/../../only-one-door-replica/tests/1-11-2-saws-event-3.png)、[记录11](../research/../../only-one-door-replica/tests/poki-saws-browser.json)、[记录12](../research/../../only-one-door-replica/tests/poki-saws-fidelity-second.log)、[记录13](../research/poki-saws-jump-comparison.json)、[记录14](../research/poki-saws-terrain-comparison.json)。

**当前范围**：原作主要路线与本地浏览器过门、死亡反例及像素/跳弧对照。精确1:1仍未完成：圆锯齿形与碰撞比例、原始速度常量、触发边界和重开相位未精标；第三关右下横条/底座只核外观，弹跳支路未实测；第五关轮侧接触和第二次原作换乘未确认；恶魔脸/地图过渡、全部主线、真实总数及手机待验。 `ready_for_1_to_1=false`。

#### 1-11-3：靠近缩锯稍后暴长左移

指定基准：[Poki](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"room": {"left": 30, "right": 930, "ceiling": 36}, "left_floor": {"x": 0, "y": 288, "w": 138}, "middle_platform": {"x": 174, "y": 288, "w": 612, "h": 72}, "lower_floor": {"x": 138, "y": 396, "w": 684}, "right_floor": {"x": 822, "y": 288, "w": 138}, "idle_black_player": {"x": 70, "y": 259, "w": 11, "h": 29}, "door_outer": {"x": 858, "y": 252, "w": 36, "h": 36}, "saw_center": {"x": 480, "y": 288}, "lower_right_unverified_spring_glyph": {"bar": [786, 389, 36, 2], "base": [800, 391, 8, 5]}}`。

**原作主要解法**：108附近跨首个36宽缝，330附近等锯缩到18；427附近跨锯，757附近跨末缝，到右门。等待会暴长并向左冲。

**失败**：接近后只等不跨，会被重新暴长和左移的锯撞死。

**旧稿问题**：旧稿是两个大坑加末锯，缺中部近身缩小、暴长与左移。

**证据**：[记录1](../research/poki-live/eleventh-door-raw/poki11-3-large-saw-approach.json)、[记录2](../research/poki-live/eleventh-door-raw/poki11-3-small-saw-crossing-final.png)、[记录3](../research/poki-live/eleventh-door-raw/poki11-3-shrink-and-left-charge.json)、[记录4](../research/poki-live/eleventh-door-raw/poki11-3-continuous-top-route.json)、[记录5](../research/poki-live/eleventh-door-raw/poki11-3-maze-retry-confirmation.json)、[记录6](../research/poki-live/eleventh-door-raw/poki11-maze-stable-progress.json)、[记录7](../research/../../only-one-door-replica/tests/1-11-3-saws-start.png)、[记录8](../research/../../only-one-door-replica/tests/1-11-3-saws-event-0.png)、[记录9](../research/../../only-one-door-replica/tests/1-11-3-saws-event-1.png)、[记录10](../research/../../only-one-door-replica/tests/poki-saws-browser.json)、[记录11](../research/../../only-one-door-replica/tests/poki-saws-fidelity-second.log)、[记录12](../research/poki-saws-jump-comparison.json)、[记录13](../research/poki-saws-terrain-comparison.json)。

**当前范围**：原作主要路线与本地浏览器过门、死亡反例及像素/跳弧对照。精确1:1仍未完成：圆锯齿形与碰撞比例、原始速度常量、触发边界和重开相位未精标；第三关右下横条/底座只核外观，弹跳支路未实测；第五关轮侧接触和第二次原作换乘未确认；恶魔脸/地图过渡、全部主线、真实总数及手机待验。 `ready_for_1_to_1=false`。

#### 1-11-4：下井换边爬梯躲伏击

指定基准：[Poki](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"ceiling": 36, "start_corridor": {"x": 30, "y": 36, "w": 180, "h": 36}, "left_shaft": {"x": 138, "y": 72, "w": 72, "h": 360}, "bottom_corridor": {"x": 138, "y": 396, "w": 432, "h": 36}, "right_ladder": {"x": 534, "y": 288, "w": 36, "bar_tops": [288, 324, 360, 396]}, "middle_corridor": {"x": 246, "y": 252, "w": 324, "h": 36}, "left_ladder": {"x": 246, "y": 144, "w": 36, "bar_tops": [144, 180, 216, 252]}, "upper_corridor": {"x": 246, "y": 108, "w": 396, "h": 36}, "right_drop": {"x": 606, "y": 144, "w": 36, "h": 288}, "exit_room": {"x": 606, "y": 324, "w": 324, "h": 108}, "idle_black_player_visible_under_hud": {"x": 106, "y": 61, "w": 11, "h": 11}, "physical_spawn_inferred": {"x": 106, "y": 43}, "door_outer": {"x": 858, "y": 396, "w": 36, "h": 36}}`。

**原作主要解法**：下井时先靠右，204附近换到左侧；底廊向右，逐次跳爬四层横条，顶端立即左转；爬左梯后向右落井，落地后立即跳过714地锯，再进门。

**失败**：下井不换边撞下锯；右梯顶停留会被上移锯追到；落到出口房间不跳会撞714地锯。

**旧稿问题**：旧稿是宽台阶，缺三层蛇形窄廊、换边下井、横条爬梯及三处伏击。

**证据**：[记录1](../research/poki-live/eleventh-door-raw/poki11-4-idle-saw-positions.json)、[记录2](../research/poki-live/eleventh-door-raw/poki11-4-shaft-side-switching.json)、[记录3](../research/poki-live/eleventh-door-raw/poki11-4-continuous-maze-route.json)、[记录4](../research/poki-live/eleventh-door-raw/poki11-4-top-ladder-immediate-turn.json)、[记录5](../research/poki-live/eleventh-door-raw/poki11-4-ready-gated-complete-route.json)、[记录6](../research/../../only-one-door-replica/tests/1-11-4-saws-start.png)、[记录7](../research/../../only-one-door-replica/tests/1-11-4-saws-event-0.png)、[记录8](../research/../../only-one-door-replica/tests/1-11-4-saws-event-1.png)、[记录9](../research/../../only-one-door-replica/tests/1-11-4-saws-event-2.png)、[记录10](../research/../../only-one-door-replica/tests/1-11-4-saws-event-3.png)、[记录11](../research/../../only-one-door-replica/tests/poki-saws-browser.json)、[记录12](../research/../../only-one-door-replica/tests/poki-saws-fidelity-second.log)、[记录13](../research/poki-saws-jump-comparison.json)、[记录14](../research/poki-saws-terrain-comparison.json)。

**当前范围**：原作主要路线与本地浏览器过门、死亡反例及像素/跳弧对照。精确1:1仍未完成：圆锯齿形与碰撞比例、原始速度常量、触发边界和重开相位未精标；第三关右下横条/底座只核外观，弹跳支路未实测；第五关轮侧接触和第二次原作换乘未确认；恶魔脸/地图过渡、全部主线、真实总数及手机待验。 `ready_for_1_to_1=false`。

#### 1-11-5：上层折返落到下层载轮

指定基准：[Poki](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"upper_left_ceiling": {"x": 0, "y": 0, "w": 174, "h": 108}, "upper_left_floor": {"x": 0, "y": 144, "w": 210, "h": 252}, "lower_left_floor": {"x": 0, "y": 432, "w": 210}, "room_ceiling": {"x": 174, "y": 0, "w": 612, "h": 36}, "upper_right_ceiling": {"x": 786, "y": 0, "w": 174, "h": 180}, "middle_right_wall": {"x": 786, "y": 216, "w": 174, "h": 144}, "lower_right_wall_extension": {"x": 930, "y": 360, "w": 30, "h": 36}, "exit_floor": {"x": 822, "y": 432, "w": 138}, "idle_black_player": {"x": 142, "y": 115, "w": 11, "h": 29}, "door_outer": {"x": 858, "y": 396, "w": 36, "h": 36}}`。

**原作主要解法**：到左平台边缘约190停住，等上轮接近约116后原地跳上，松键随轮右行及折返；下轮位于身后约百像素时短促右走离开上轮，松键落到下轮，随下轮到约795再右行进门。

**失败**：直接向右跑落空；左边界不能穿越；只坐上轮往返不能到下层出口。

**旧稿问题**：旧稿用一块往返矩形台，缺上下三排独立圆轮与上轮折返时换乘下轮。

**证据**：[记录1](../research/poki-live/eleventh-door-raw/poki11-5-current-state-final.png)、[记录2](../research/poki-live/eleventh-door-raw/poki11-5-restart-spawn.json)、[记录3](../research/poki-live/eleventh-door-raw/poki11-5-left-corridor-probe.json)、[记录4](../research/poki-live/eleventh-door-raw/poki11-5-first-gap-jump.json)、[记录5](../research/poki-live/eleventh-door-raw/poki11-5-wheel-contact-probe.json)、[记录6](../research/poki-live/eleventh-door-raw/poki11-5-full-wheel-route.json)、[记录7](../research/poki-live/eleventh-door-raw/poki11-5-jump-launched-wheel-route.json)、[记录8](../research/poki-live/eleventh-door-raw/poki11-5-wheel-rows-separate-tracking.json)、[记录9](../research/poki-live/eleventh-door-raw/poki11-5-upper-to-lower-transfer.json)、[记录10](../research/poki-live/eleventh-door-raw/poki11-5-upper-to-lower-transfer-final.png)、[记录11](../research/../../only-one-door-replica/tests/1-11-5-saws-start.png)、[记录12](../research/../../only-one-door-replica/tests/1-11-5-saws-event-0.png)、[记录13](../research/../../only-one-door-replica/tests/1-11-5-saws-upper-ride.png)、[记录14](../research/../../only-one-door-replica/tests/1-11-5-saws-event-1.png)、[记录15](../research/../../only-one-door-replica/tests/1-11-5-saws-transfer.png)、[记录16](../research/../../only-one-door-replica/tests/1-11-5-saws-lower-ride.png)、[记录17](../research/../../only-one-door-replica/tests/poki-saws-browser.json)、[记录18](../research/../../only-one-door-replica/tests/poki-saws-fidelity-second.log)、[记录19](../research/poki-saws-jump-comparison.json)、[记录20](../research/poki-saws-terrain-comparison.json)。

**当前范围**：原作主要路线与本地浏览器过门、死亡反例及像素/跳弧对照。精确1:1仍未完成：圆锯齿形与碰撞比例、原始速度常量、触发边界和重开相位未精标；第三关右下横条/底座只核外观，弹跳支路未实测；第五关轮侧接触和第二次原作换乘未确认；恶魔脸/地图过渡、全部主线、真实总数及手机待验。 `ready_for_1_to_1=false`。

#### 1-12-1：飞向门台时出口抬高

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"ceiling": {"x": 0, "y": 0, "w": 960, "h": 36}, "left_wall": {"x": 0, "y": 36, "w": 30, "h": 504}, "platforms": [{"x": 0, "y": 360, "w": 102, "h": 36}, {"x": 822, "y": 360, "w": 108, "h": 36}], "idle_black_player": {"x": 79, "y": 331, "w": 11, "h": 29}, "door_outer": {"x": 858, "y": 324, "w": 36, "h": 36}, "raised_exit_platform": {"x": 822, "y": 252, "w": 108, "h": 36}, "raised_door": {"x": 858, "y": 216, "w": 36, "h": 36}}`。

**主要解法**：跳跃变鸟，反复松开再按拍翅飞过全空区；右门台上抬108，提前升高进入新门。

**失败/阻挡**：只长按跳只拍一次会掉下去；一直维持初始门高度会从抬高门台下方飞过。

**旧稿问题**：旧稿是三块上升台和两次空中跳，缺全空飞行和门台抬高。

**证据**：[记录1](../research/poki-live/twelfth-door-raw/poki12-1-hold-probe.json)、[记录2](../research/poki-live/twelfth-door-raw/poki12-1-hold-only-restarted.json)、[记录3](../research/poki-live/twelfth-door-raw/poki12-1-hold-only-restarted-final.png)、[记录4](../research/poki-live/twelfth-door-raw/poki12-1-first-route.json)、[记录5](../research/poki-live/twelfth-door-raw/poki12-1-first-route-3-landing.png)、[记录6](../research/poki-live/twelfth-door-raw/poki12-1-raised-exit-route.json)、[记录7](../research/poki-live/twelfth-door-raw/poki12-1-raised-exit-route-2-mid-flight.png)、[记录8](../research/poki-live/twelfth-door-raw/poki12-2-ready.json)、[记录9](../research/poki-live/twelfth-door-raw/poki12-2-ready-final.png)、[记录10](../research/../../only-one-door-replica/tests/1-12-1-flappy-start.png)、[记录11](../research/../../only-one-door-replica/tests/1-12-1-flappy-event-0.png)、[记录12](../research/../../only-one-door-replica/tests/poki-flappy-browser.json)、[记录13](../research/../../only-one-door-replica/tests/poki-flappy-fidelity-final.log)、[记录14](../research/poki-flappy-jump-comparison.json)、[记录15](../research/poki-flappy-squeeze-comparison.json)、[记录16](../research/poki-flappy-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：按钮碰撞/缓转、飞鸟碰撞盒和动画、触发边界、末块运动、收刺与减速的精确常量/端点和门内墙色区域的非主线碰撞仍待验；先前门的缺失支路、恶魔脸/地图过渡、其余主线、真实总数和手机仍未验收。 `ready_for_1_to_1=false`。

#### 1-12-2：三次碰壁转向后回左门

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"ceiling": {"x": 0, "y": 0, "w": 960, "h": 36}, "left_wall": {"x": 0, "y": 252, "w": 30, "h": 144}, "left_door_platform": {"x": 30, "y": 252, "w": 72, "h": 36}, "spawn_column": {"x": 66, "y": 108, "w": 36, "h": 180}, "right_blocks": [{"x": 750, "y": 144, "w": 36, "h": 36}, {"x": 750, "y": 252, "w": 36, "h": 36}, {"x": 750, "y": 360, "w": 36, "h": 36}], "idle_black_player": {"x": 81, "y": 79, "w": 11, "h": 29}, "door_outer": {"x": 30, "y": 216, "w": 36, "h": 36}, "button_centers_visible": [[750, 270], [30, 342], [750, 162]]}`。

**主要解法**：碰右中按钮左转，从出生柱下绕回碰左下按钮；柱收回，飞往右上按钮再左转，返回左门。

**失败/阻挡**：第一按钮飞行高度错误会掠过按钮；返程不从柱下穿过会被出生柱阻挡。

**旧稿问题**：旧稿只有左右大平台，缺三按钮转向和出生柱回缩。

**证据**：[记录1](../research/poki-live/twelfth-door-raw/poki12-2-ready-final.png)、[记录2](../research/poki-live/twelfth-door-raw/poki12-2-right-gap-route.json)、[记录3](../research/poki-live/twelfth-door-raw/poki12-2-right-gap-route-final.png)、[记录4](../research/poki-live/twelfth-door-raw/poki12-2-two-buttons-route.json)、[记录5](../research/poki-live/twelfth-door-raw/poki12-2-two-buttons-route-final.png)、[记录6](../research/poki-live/twelfth-door-raw/poki12-2-three-reversals-restarted.json)、[记录7](../research/poki-live/twelfth-door-raw/poki12-2-three-reversals-restarted-3-left-door-flight.png)、[记录8](../research/poki-live/twelfth-door-raw/poki12-3-initial-restart.json)、[记录9](../research/poki-live/twelfth-door-raw/poki12-3-initial-restart-final.png)、[记录10](../research/../../only-one-door-replica/tests/1-12-2-flappy-start.png)、[记录11](../research/../../only-one-door-replica/tests/1-12-2-flappy-button-right-middle.png)、[记录12](../research/../../only-one-door-replica/tests/1-12-2-flappy-button-left-low.png)、[记录13](../research/../../only-one-door-replica/tests/1-12-2-flappy-button-right-high.png)、[记录14](../research/../../only-one-door-replica/tests/poki-flappy-browser.json)、[记录15](../research/../../only-one-door-replica/tests/poki-flappy-fidelity-final.log)、[记录16](../research/poki-flappy-jump-comparison.json)、[记录17](../research/poki-flappy-squeeze-comparison.json)、[记录18](../research/poki-flappy-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：按钮碰撞/缓转、飞鸟碰撞盒和动画、触发边界、末块运动、收刺与减速的精确常量/端点和门内墙色区域的非主线碰撞仍待验；先前门的缺失支路、恶魔脸/地图过渡、其余主线、真实总数和手机仍未验收。 `ready_for_1_to_1=false`。

#### 1-12-3：返程变慢夹刺且门再右移

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"ceiling_spike_visible_bottom_initial": 83, "floor_spike_visible_top_initial": 457, "spawn_platform": {"x": 750, "y": 288, "w": 108, "h": 36}, "remaining_door_base": {"x": 786, "y": 288, "w": 36, "h": 36}, "idle_black_player": {"x": 760, "y": 259, "w": 11, "h": 29}, "door_outer": {"x": 786, "y": 252, "w": 36, "h": 36}, "shifted_door_outer": {"x": 822, "y": 252, "w": 36, "h": 36}, "left_button_center_visible": [30, 270], "left_button_block": {"x": 0, "y": 252, "w": 30, "h": 36}}`。

**主要解法**：起飞自动向左，出生台缩成门底；碰左按钮折返，持续拍翅穿过渐慢且内收的上下刺，追到右移一格的门。

**失败/阻挡**：折返后停拍翅会撞下刺；停在旧门位置会错过向右移动的门。

**旧稿问题**：旧稿是地面三段刺，缺起飞向左、返程渐慢、上下内收刺和移门。

**证据**：[记录1](../research/poki-live/twelfth-door-raw/poki12-3-initial-restart.json)、[记录2](../research/poki-live/twelfth-door-raw/poki12-3-initial-restart-final.png)、[记录3](../research/poki-live/twelfth-door-raw/poki12-3-left-return-route.json)、[记录4](../research/poki-live/twelfth-door-raw/poki12-3-left-return-route-2-door-landing.png)、[记录5](../research/poki-live/twelfth-door-raw/poki12-3-squeezed-return-route.json)、[记录6](../research/poki-live/twelfth-door-raw/poki12-3-squeezed-return-route-1-right-door-flight.png)、[记录7](../research/poki-live/twelfth-door-raw/poki12-4-initial-restart.json)、[记录8](../research/poki-live/twelfth-door-raw/poki12-4-initial-restart-final.png)、[记录9](../research/../../only-one-door-replica/tests/1-12-3-flappy-start.png)、[记录10](../research/../../only-one-door-replica/tests/1-12-3-flappy-event-0.png)、[记录11](../research/../../only-one-door-replica/tests/1-12-3-flappy-button-left-turn.png)、[记录12](../research/../../only-one-door-replica/tests/1-12-3-flappy-event-1.png)、[记录13](../research/../../only-one-door-replica/tests/poki-flappy-browser.json)、[记录14](../research/../../only-one-door-replica/tests/poki-flappy-fidelity-final.log)、[记录15](../research/poki-flappy-jump-comparison.json)、[记录16](../research/poki-flappy-squeeze-comparison.json)、[记录17](../research/poki-flappy-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：按钮碰撞/缓转、飞鸟碰撞盒和动画、触发边界、末块运动、收刺与减速的精确常量/端点和门内墙色区域的非主线碰撞仍待验；先前门的缺失支路、恶魔脸/地图过渡、其余主线、真实总数和手机仍未验收。 `ready_for_1_to_1=false`。

#### 1-12-4：门换到左边再穿七管

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"left_upper": {"x": 0, "y": 0, "w": 30, "h": 252}, "left_spawn_platform": {"x": 0, "y": 288, "w": 66, "h": 36}, "left_lower": {"x": 0, "y": 324, "w": 30, "h": 216}, "pipe_x": [174, 282, 390, 498, 606, 714, 822], "pipe_width": 36, "pipe_gaps": [[216, 288], [252, 324], [144, 216], [360, 432], [216, 288], [252, 324], [252, 324]], "idle_black_player": {"x": 43, "y": 259, "w": 11, "h": 29}, "door_outer": {"x": 894, "y": 252, "w": 36, "h": 36}, "swapped_door_outer": {"x": 30, "y": 252, "w": 36, "h": 36}, "right_button_center_inferred": [912, 288], "right_exit_base": {"x": 894, "y": 288, "w": 66, "h": 36}}`。

**主要解法**：从左穿过七组高低交替的72高缺口；右出口换到左边，碰右端按钮折返，按反序再穿七管回左门。

**失败/阻挡**：固定高度飞行会卡在不同高度的管壁；只单程飞往右端不能进入已换到左边的门。

**旧稿问题**：旧稿是上升台阶，缺七管去返程和门换到左边。

**证据**：[记录1](../research/poki-live/twelfth-door-raw/poki12-4-initial-restart-final.png)、[记录2](../research/poki-live/twelfth-door-raw/poki12-4-visible-pipe-route.json)、[记录3](../research/poki-live/twelfth-door-raw/poki12-4-visible-pipe-route-7-pipe-6.png)、[记录4](../research/poki-live/twelfth-door-raw/poki12-4-swapped-door-return.json)、[记录5](../research/poki-live/twelfth-door-raw/poki12-4-swapped-door-return-9-pipes-return-left.png)、[记录6](../research/poki-live/twelfth-door-raw/poki12-4-swapped-door-return-15-return-pipe-1.png)、[记录7](../research/poki-live/twelfth-door-raw/poki12-4-swapped-door-return-final.png)、[记录8](../research/../../only-one-door-replica/tests/1-12-4-flappy-start.png)、[记录9](../research/../../only-one-door-replica/tests/1-12-4-flappy-event-0.png)、[记录10](../research/../../only-one-door-replica/tests/1-12-4-flappy-button-right-turn.png)、[记录11](../research/../../only-one-door-replica/tests/poki-flappy-browser.json)、[记录12](../research/../../only-one-door-replica/tests/poki-flappy-fidelity-final.log)、[记录13](../research/poki-flappy-jump-comparison.json)、[记录14](../research/poki-flappy-squeeze-comparison.json)、[记录15](../research/poki-flappy-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：按钮碰撞/缓转、飞鸟碰撞盒和动画、触发边界、末块运动、收刺与减速的精确常量/端点和门内墙色区域的非主线碰撞仍待验；先前门的缺失支路、恶魔脸/地图过渡、其余主线、真实总数和手机仍未验收。 `ready_for_1_to_1=false`。

#### 1-12-5：交替升高末按钮迎面左移

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"ceiling": {"x": 0, "y": 0, "w": 960, "h": 36}, "door_wall": {"x": 0, "y": 36, "w": 66, "h": 108}, "left_blocks": [{"x": 0, "y": 216, "w": 30, "h": 36}, {"x": 0, "y": 324, "w": 30, "h": 36}, {"x": 0, "y": 432, "w": 30, "h": 36}], "right_blocks": [{"x": 930, "y": 144, "w": 30, "h": 36}, {"x": 930, "y": 252, "w": 30, "h": 36}, {"x": 930, "y": 360, "w": 30, "h": 36}], "idle_black_player": {"x": 7, "y": 403, "w": 11, "h": 29}, "door_outer": {"x": -6, "y": 72, "w": 36, "h": 36}, "active_button_sequence_initial_centers": [[930, 378], [30, 342], [930, 270], [30, 234], [930, 126]], "left_middle_block_later": {"x": 0, "y": 288, "w": 30, "h": 36}, "right_top_block_later_inferred": {"x": 714, "y": 108, "w": 30, "h": 36}}`。

**主要解法**：先右下，再左中、右中、左上、右上逐次碰按钮升高；左中块升高，末右上块升高并迎面左移，碰它左转后飞入左上墙色区域内的门。

**失败/阻挡**：按旧固定高度找最后一个右墙按钮，会错过升高并左移的按钮；左上墙色区域若被误建为整块实心墙会堵住正确过门路线。

**旧稿问题**：旧稿是从右下向左上走台阶，缺自动飞行、五按钮折返、升块和迎面移动按钮。

**证据**：[记录1](../research/poki-live/twelfth-door-raw/poki12-4-swapped-door-return-final.png)、[记录2](../research/poki-live/twelfth-door-raw/poki12-5-wall-button-ascent.json)、[记录3](../research/poki-live/twelfth-door-raw/poki12-5-wall-button-ascent-4-leg-4-right.png)、[记录4](../research/poki-live/twelfth-door-raw/poki12-5-raised-top-button-route.json)、[记录5](../research/poki-live/twelfth-door-raw/poki12-5-visible-button-tracking.json)、[记录6](../research/poki-live/twelfth-door-raw/poki12-5-visible-button-tracking-final.png)、[记录7](../research/poki-live/twelfth-door-raw/../thirteenth-door-raw/poki13-1-initial-entry-final.png)、[记录8](../research/poki-live/twelfth-door-raw/../thirteenth-door-raw/poki13-1-dom-key-entry.json)、[记录9](../research/poki-live/twelfth-door-raw/../thirteenth-door-raw/poki13-1-dom-key-entry-final.png)、[记录10](../research/../../only-one-door-replica/tests/1-12-5-flappy-start.png)、[记录11](../research/../../only-one-door-replica/tests/1-12-5-flappy-button-right-low.png)、[记录12](../research/../../only-one-door-replica/tests/1-12-5-flappy-button-left-middle.png)、[记录13](../research/../../only-one-door-replica/tests/1-12-5-flappy-button-right-middle.png)、[记录14](../research/../../only-one-door-replica/tests/1-12-5-flappy-button-left-high.png)、[记录15](../research/../../only-one-door-replica/tests/1-12-5-flappy-event-0.png)、[记录16](../research/../../only-one-door-replica/tests/1-12-5-flappy-button-right-top.png)、[记录17](../research/../../only-one-door-replica/tests/poki-flappy-browser.json)、[记录18](../research/../../only-one-door-replica/tests/poki-flappy-fidelity-final.log)、[记录19](../research/poki-flappy-jump-comparison.json)、[记录20](../research/poki-flappy-squeeze-comparison.json)、[记录21](../research/poki-flappy-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：按钮碰撞/缓转、飞鸟碰撞盒和动画、触发边界、末块运动、收刺与减速的精确常量/端点和门内墙色区域的非主线碰撞仍待验；先前门的缺失支路、恶魔脸/地图过渡、其余主线、真实总数和手机仍未验收。 `ready_for_1_to_1=false`。

#### 1-13-1：翻转落脚后地面沉下，末顶块横推

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": {"x": 43, "y": 331, "w": 11, "h": 29}, "door_outer": {"x": 858, "y": 324, "w": 36, "h": 36}, "walls": [{"x": 0, "y": 0, "w": 30, "h": 540}, {"x": 930, "y": 0, "w": 30, "h": 540}], "floor_platforms": [[30, 360, 108, 36], [210, 360, 108, 36], [426, 360, 108, 36], [642, 360, 108, 36], [822, 360, 108, 36]], "ceiling_platforms": [[138, 0, 108, 36], [282, 0, 180, 36], [498, 0, 180, 36], [714, 0, 216, 36]], "moving_ceiling_stub": {"x": 822, "y": 36, "w": 36, "h": 36}}`。

**主要解法**：落地松按跳切重力，交替落脚215/280/420/490/630/700；跨过末顶横推块，再从右顶翻下进门。

**失败/阻挡**：直走离开首台会坠落；只长按第一次翻转会从顶面缺口掉出；回踩中台会遇到其下降，末顶块会向左推。

**旧稿问题**：旧稿一整块地面和顶面，只在x360自动翻重力，缺多段翻转、沉台和末块横推。

**证据**：[记录1](../research/poki-live/thirteenth-door-raw/poki13-1-walk-probe-0-initial.png)、[记录2](../research/poki-live/thirteenth-door-raw/poki13-1-walk-probe.json)、[记录3](../research/poki-live/thirteenth-door-raw/poki13-1-controlled-landing-route.json)、[记录4](../research/poki-live/thirteenth-door-raw/poki13-1-controlled-landing-route-16-frame-180.png)、[记录5](../research/poki-live/thirteenth-door-raw/poki13-1-air-flip-before-block.json)、[记录6](../research/poki-live/thirteenth-door-raw/poki13-1-final-grounded-flip.json)、[记录7](../research/poki-live/thirteenth-door-raw/poki13-2-initial-confirmation.json)、[记录8](../research/poki-live/thirteenth-door-raw/poki13-2-initial-confirmation-final.png)、[记录9](../research/../../only-one-door-replica/tests/1-13-1-gravity-start.png)、[记录10](../research/../../only-one-door-replica/tests/1-13-1-gravity-event-0.png)、[记录11](../research/../../only-one-door-replica/tests/1-13-1-gravity-event-1.png)、[记录12](../research/../../only-one-door-replica/tests/poki-gravity-browser.json)、[记录13](../research/../../only-one-door-replica/tests/poki-gravity-fidelity-final.log)、[记录14](../research/../../only-one-door-replica/tests/poki-gravity-routes-final.log)、[记录15](../research/poki-gravity-physics-comparison.json)、[记录16](../research/poki-gravity-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：原碰撞盒、跑动/翻转动画、输入缓冲/离台宽限、机关触发顺序与边界、沉台/缩顶/升降/追锯速度与端点仍有重建参数；地形残余像素边缘与所有可选支路待验。前门缺失支路、恶魔脸/地图过渡、其余主线、真实总数及手机验证仍未完成。 `ready_for_1_to_1=false`。

#### 1-13-2：天花板收窄，末柱前开坑

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": {"x": 43, "y": 331, "w": 11, "h": 29}, "door_outer": {"x": 876, "y": 324, "w": 36, "h": 36}, "walls": [[0, 0, 30, 540], [930, 0, 30, 540]], "initial_ceiling": [30, 0, 900, 36], "ceiling_extensions": [[66, 36, 108, 36], [246, 36, 108, 36], [426, 36, 108, 36], [606, 36, 108, 36]], "floor": [30, 360, 900, 180], "floor_posts": [[102, 288, 36, 72], [282, 288, 36, 72], [462, 288, 36, 72], [642, 288, 36, 72], [822, 288, 36, 72]], "left_inset": [30, 288, 36, 36], "observed_late_pit": [714, 360, 72, 180], "observed_reduced_second_ceiling": [282, 36, 36, 36]}`。

**主要解法**：交替落脚145/220/296/400/505/580/第四顶台；沿顶台右跑到边缘再翻下，先落末柱再走进门。

**失败/阻挡**：第二顶台变窄；最后不跑到边缘便翻下会落入新坑或落在柱前，无法沿原路线进门。

**旧稿问题**：旧稿是三段地面和顶面刺，缺四个下伸顶台、五柱、缩顶和门前坑。

**证据**：[记录1](../research/poki-live/thirteenth-door-raw/poki13-2-initial-confirmation-final.png)、[记录2](../research/poki-live/thirteenth-door-raw/poki13-2-ready-gated-columns-route.json)、[记录3](../research/poki-live/thirteenth-door-raw/poki13-2-shrinking-ceiling-route.json)、[记录4](../research/poki-live/thirteenth-door-raw/poki13-2-shrinking-ceiling-route-14-frame-150.png)、[记录5](../research/poki-live/thirteenth-door-raw/poki13-2-last-pillar-crossing-route.json)、[记录6](../research/poki-live/thirteenth-door-raw/poki13-2-full-speed-last-drop.json)、[记录7](../research/poki-live/thirteenth-door-raw/poki13-2-full-speed-last-drop-6-frame-40.png)、[记录8](../research/poki-live/thirteenth-door-raw/poki13-3-initial-confirmation.json)、[记录9](../research/poki-live/thirteenth-door-raw/poki13-3-initial-confirmation-final.png)、[记录10](../research/../../only-one-door-replica/tests/1-13-2-gravity-start.png)、[记录11](../research/../../only-one-door-replica/tests/1-13-2-gravity-event-0.png)、[记录12](../research/../../only-one-door-replica/tests/1-13-2-gravity-event-1.png)、[记录13](../research/../../only-one-door-replica/tests/poki-gravity-browser.json)、[记录14](../research/../../only-one-door-replica/tests/poki-gravity-fidelity-final.log)、[记录15](../research/../../only-one-door-replica/tests/poki-gravity-routes-final.log)、[记录16](../research/poki-gravity-physics-comparison.json)、[记录17](../research/poki-gravity-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：原碰撞盒、跑动/翻转动画、输入缓冲/离台宽限、机关触发顺序与边界、沉台/缩顶/升降/追锯速度与端点仍有重建参数；地形残余像素边缘与所有可选支路待验。前门缺失支路、恶魔脸/地图过渡、其余主线、真实总数及手机验证仍未完成。 `ready_for_1_to_1=false`。

#### 1-13-3：载顶台下降，向右重力追上升门

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": {"x": 43, "y": 367, "w": 11, "h": 29}, "door_outer": {"x": 858, "y": 360, "w": 36, "h": 36}, "left_wall": [0, 0, 30, 540], "start_ledge": [30, 396, 36, 36], "upper_platforms": [[66, 36, 108, 36], [282, 36, 108, 36], [498, 36, 108, 36], [714, 36, 108, 36]], "lower_platforms": [[174, 432, 108, 36], [390, 432, 108, 36], [606, 432, 108, 36]], "door_base": [858, 396, 36, 36], "right_wall": null}`。

**主要解法**：交替落脚125/230/338/448/555/660；搭末顶台在796下降到角色顶约228，松开方向并跳，向右重力撞入上升门。

**失败/阻挡**：末台刚到即向右发射会从门上方错过；等角色约287再发射又从门下方错过。

**旧稿问题**：旧稿固定位置上下自动翻转，缺悬空交错台、承载下降、门升高和横向重力。

**证据**：[记录1](../research/poki-live/thirteenth-door-raw/poki13-3-initial-confirmation-final.png)、[记录2](../research/poki-live/thirteenth-door-raw/poki13-3-floating-stairs-route.json)、[记录3](../research/poki-live/thirteenth-door-raw/poki13-3-native-retry-falling-ceiling-route.json)、[记录4](../research/poki-live/thirteenth-door-raw/poki13-3-ride-down-horizontal-gravity-route.json)、[记录5](../research/poki-live/thirteenth-door-raw/poki13-3-grounded-entry-door-interception.json)、[记录6](../research/poki-live/thirteenth-door-raw/poki13-3-grounded-entry-door-interception-18-down-4.png)、[记录7](../research/poki-live/thirteenth-door-raw/poki13-4-initial-confirmation.json)、[记录8](../research/poki-live/thirteenth-door-raw/poki13-4-initial-confirmation-final.png)、[记录9](../research/../../only-one-door-replica/tests/1-13-3-gravity-start.png)、[记录10](../research/../../only-one-door-replica/tests/1-13-3-gravity-event-0.png)、[记录11](../research/../../only-one-door-replica/tests/1-13-3-gravity-horizontal.png)、[记录12](../research/../../only-one-door-replica/tests/poki-gravity-browser.json)、[记录13](../research/../../only-one-door-replica/tests/poki-gravity-fidelity-final.log)、[记录14](../research/../../only-one-door-replica/tests/poki-gravity-routes-final.log)、[记录15](../research/poki-gravity-physics-comparison.json)、[记录16](../research/poki-gravity-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：原碰撞盒、跑动/翻转动画、输入缓冲/离台宽限、机关触发顺序与边界、沉台/缩顶/升降/追锯速度与端点仍有重建参数；地形残余像素边缘与所有可选支路待验。前门缺失支路、恶魔脸/地图过渡、其余主线、真实总数及手机验证仍未完成。 `ready_for_1_to_1=false`。

#### 1-13-4：左墙开新顶台，落回绕开下伸齿块

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": {"x": 475, "y": 475, "w": 10, "h": 29}, "door_outer": {"x": 858, "y": 360, "w": 36, "h": 36}, "walls": [[0, 0, 30, 540], [930, 0, 30, 540]], "left_ledge": [30, 396, 144, 36], "right_ledge": [786, 396, 144, 36], "middle_upper": [318, 432, 288, 36], "middle_lower": [318, 504, 288, 36], "initial_upper_left": [138, 0, 108, 36], "left_wall_round_object": {"x": 30, "y": 198, "r": 12}, "late_new_upper_center": [462, 0, 36, 36], "late_new_upper_right": [678, 0, 108, 36], "late_new_center_round_object": {"x": 480, "y": 36, "r": 12}, "observed_hidden_left_ceiling": [30, 0, 36, 36], "hidden_left_ceiling_initially_visible": false}`。

**主要解法**：中央下出生处翻上绕左到166，下125，上左墙34；再下125回上196，经中央400/顶479/中央560/顶730，最后下右875进门。

**失败/阻挡**：落上左顶台靠齿块一侧会死；左墙触发后从最左顶直接往右跨缺口会向上坠死，需要下去再返回原左顶。

**旧稿问题**：旧稿是平地顶面两组刺，缺中央双层出生、左墙触发、新顶台和下降齿块。

**证据**：[记录1](../research/poki-live/thirteenth-door-raw/poki13-4-initial-confirmation-final.png)、[记录2](../research/poki-live/thirteenth-door-raw/poki13-4-avoid-ceiling-spike-second-flip.json)、[记录3](../research/poki-live/thirteenth-door-raw/poki13-4-third-flip-away-from-edge.json)、[记录4](../research/poki-live/thirteenth-door-raw/poki13-4-continuous-left-wall-button-route.json)、[记录5](../research/poki-live/thirteenth-door-raw/poki13-4-ready-pulsed-wall-button-route.json)、[记录6](../research/poki-live/thirteenth-door-raw/poki13-4-native-space-visible-state-final.png)、[记录7](../research/poki-live/thirteenth-door-raw/poki13-4-hud-player-recovery.json)、[记录8](../research/poki-live/thirteenth-door-raw/poki13-4-hud-aware-expanded-route.json)、[记录9](../research/poki-live/thirteenth-door-raw/poki13-4-clean-ready-upper-left.json)、[记录10](../research/poki-live/thirteenth-door-raw/poki13-4-delayed-grounded-wall-flip.json)、[记录11](../research/poki-live/thirteenth-door-raw/poki13-4-delayed-grounded-wall-flip-8-delayed-flip.png)、[记录12](../research/poki-live/thirteenth-door-raw/poki13-4-wall-return-central-ceiling-route.json)、[记录13](../research/poki-live/thirteenth-door-raw/poki13-4-wall-return-central-ceiling-route-28-exit-transition.png)、[记录14](../research/poki-live/thirteenth-door-raw/poki13-5-independent-successor-confirmation.json)、[记录15](../research/poki-live/thirteenth-door-raw/poki13-5-independent-successor-confirmation-final.png)、[记录16](../research/../../only-one-door-replica/tests/1-13-4-gravity-start.png)、[记录17](../research/../../only-one-door-replica/tests/1-13-4-gravity-event-0.png)、[记录18](../research/../../only-one-door-replica/tests/1-13-4-gravity-button-left-button.png)、[记录19](../research/../../only-one-door-replica/tests/1-13-4-gravity-button-center-button.png)、[记录20](../research/../../only-one-door-replica/tests/poki-gravity-browser.json)、[记录21](../research/../../only-one-door-replica/tests/poki-gravity-fidelity-final.log)、[记录22](../research/../../only-one-door-replica/tests/poki-gravity-routes-final.log)、[记录23](../research/poki-gravity-physics-comparison.json)、[记录24](../research/poki-gravity-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：原碰撞盒、跑动/翻转动画、输入缓冲/离台宽限、机关触发顺序与边界、沉台/缩顶/升降/追锯速度与端点仍有重建参数；地形残余像素边缘与所有可选支路待验。前门缺失支路、恶魔脸/地图过渡、其余主线、真实总数及手机验证仍未完成。 `ready_for_1_to_1=false`。

#### 1-13-5：六轮穿廊，右顶开洞后返程逃追锯

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": {"x": 79, "y": 367, "w": 11, "h": 29}, "door_outer": {"x": 66, "y": 144, "w": 36, "h": 36}, "walls": [[0, 0, 30, 540], [930, 0, 30, 540]], "initial_ceiling": [30, 0, 900, 72], "ceiling_extensions": [[318, 72, 36, 36], [534, 72, 36, 36], [750, 72, 36, 36]], "middle_block": [30, 180, 792, 108], "upper_floor_posts": [[210, 144, 36, 36], [426, 144, 36, 36], [642, 144, 36, 36]], "lower_floor": [30, 396, 900, 144], "lower_saws": [{"x": 264, "y": 396, "r": 18}, {"x": 480, "y": 396, "r": 18}, {"x": 696, "y": 396, "r": 18}], "middle_underside_saws": [{"x": 372, "y": 288, "r": 18}, {"x": 588, "y": 288, "r": 18}, {"x": 804, "y": 288, "r": 18}], "late_ceiling_hole": {"early_visible_span": [857, 882], "later_visible_span": [857, 930], "vertical_span": [0, 72], "note": "Raster spans; exact opening trigger and target/collider still pending."}, "upper_pursuit_saw": {"observed_radius": 54, "observed_center_y": 126, "motion": "right-to-left; later center_y152 near the exit"}, "late_door_approach_pit": [102, 180, 72, 72]}`。

**主要解法**：下廊交替翻转绕六个半埋锯，先移409/621再翻上；到875后回834上顶避开新洞。连续左跑交替翻转，最后约145翻下抢进门前坑左侧的门。

**失败/阻挡**：下廊翻转位置错误会撞半埋锯；右侧891冲顶会穿过新洞坠死；上廊停顿会被追锯抓到，过早在门前翻下会落入坑内。

**旧稿问题**：旧稿只右走再左返且有一个锯，缺双廊六轮、右顶开洞、上廊追锯与门前坑。

**证据**：[记录1](../research/poki-live/thirteenth-door-raw/poki13-5-independent-successor-confirmation.json)、[记录2](../research/poki-live/thirteenth-door-raw/poki13-5-independent-successor-confirmation-final.png)、[记录3](../research/poki-live/thirteenth-door-raw/poki13-5-corridor-controlled-flips.json)、[记录4](../research/poki-live/thirteenth-door-raw/poki13-5-corridor-forward-grounded-launches.json)、[记录5](../research/poki-live/thirteenth-door-raw/poki13-5-upper-corridor-left-return.json)、[记录6](../research/poki-live/thirteenth-door-raw/poki13-5-continuous-left-return-pursuit-route.json)、[记录7](../research/poki-live/thirteenth-door-raw/poki13-5-continuous-left-return-pursuit-route-40-frame-280.png)、[记录8](../research/poki-live/thirteenth-door-raw/poki13-5-late-door-drop-avoiding-hidden-pit.json)、[记录9](../research/poki-live/thirteenth-door-raw/poki13-5-early-rise-before-upper-pillars.json)、[记录10](../research/poki-live/thirteenth-door-raw/poki13-5-early-rise-before-upper-pillars-41-exit-transition.png)、[记录11](../research/poki-live/thirteenth-door-raw/poki13-5-completed-map-independent-confirmation.json)、[记录12](../research/poki-live/thirteenth-door-raw/poki13-5-completed-map-independent-confirmation-final.png)、[记录13](../research/../../only-one-door-replica/tests/1-13-5-gravity-start.png)、[记录14](../research/../../only-one-door-replica/tests/1-13-5-gravity-event-0.png)、[记录15](../research/../../only-one-door-replica/tests/1-13-5-gravity-event-1.png)、[记录16](../research/../../only-one-door-replica/tests/1-13-5-gravity-event-2.png)、[记录17](../research/../../only-one-door-replica/tests/poki-gravity-browser.json)、[记录18](../research/../../only-one-door-replica/tests/poki-gravity-fidelity-final.log)、[记录19](../research/../../only-one-door-replica/tests/poki-gravity-routes-final.log)、[记录20](../research/poki-gravity-physics-comparison.json)、[记录21](../research/poki-gravity-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：原碰撞盒、跑动/翻转动画、输入缓冲/离台宽限、机关触发顺序与边界、沉台/缩顶/升降/追锯速度与端点仍有重建参数；地形残余像素边缘与所有可选支路待验。前门缺失支路、恶魔脸/地图过渡、其余主线、真实总数及手机验证仍未完成。 `ready_for_1_to_1=false`。

#### 1-14-1：弹上右侧后折返，连跳三刺和暗洞

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": [70, 331, 11, 29], "door_outer": [66, 216, 36, 36], "walls": [[0, 0, 30, 540], [930, 0, 30, 540]], "ceiling": [30, 0, 900, 36], "middle_platform": [30, 252, 828, 36], "lower_floor": [30, 360, 900, 72], "right_spring_visible_bar": [894, 354, 36, 6], "hidden_spikes": [[462, 348, 36, 12], [534, 240, 36, 12], [102, 240, 36, 12]], "upper_opening": [426, 252, 36, 36]}`。

**主要解法**：下层右跑约428跳暗刺；右条自动弹起，升段早左转落上层。约605跳上刺，约491跳暗洞，约170再跳门前刺。

**失败/阻挡**：直跑撞下层暗刺；弹起太晚左转上不去；漏最后一次跳会撞门前暗刺。

**旧稿问题**：旧稿直接上层出生，只有塌块与一刺，缺弹起、三刺和暗洞。

**证据**：[记录1](../research/poki-live/fourteenth-door-raw/poki14-1-initial-entry-final.png)、[记录2](../research/poki-live/fourteenth-door-raw/poki14-1-floor-plate-probe.json)、[记录3](../research/poki-live/fourteenth-door-raw/poki14-1-two-spikes-spring-route.json)、[记录4](../research/poki-live/fourteenth-door-raw/poki14-1-early-spring-return-route.json)、[记录5](../research/poki-live/fourteenth-door-raw/poki14-1-upper-gap-complete-route-14-frame-270.png)、[记录6](../research/poki-live/fourteenth-door-raw/poki14-1-door-spike-complete-route.json)、[记录7](../research/poki-live/fourteenth-door-raw/poki14-1-door-spike-complete-route-action.js)、[记录8](../research/poki-live/fourteenth-door-raw/poki14-2-successor-check.json)、[记录9](../research/poki-live/fourteenth-door-raw/poki14-2-successor-check-final.png)、[记录10](../research/../../only-one-door-replica/tests/1-14-1-changing-start.png)、[记录11](../research/../../only-one-door-replica/tests/1-14-1-changing-support-floor.png)、[记录12](../research/../../only-one-door-replica/tests/1-14-1-changing-support-null.png)、[记录13](../research/../../only-one-door-replica/tests/1-14-1-changing-event-0.png)、[记录14](../research/../../only-one-door-replica/tests/1-14-1-changing-support-upper.png)、[记录15](../research/../../only-one-door-replica/tests/1-14-1-changing-event-1.png)、[记录16](../research/../../only-one-door-replica/tests/1-14-1-changing-event-2.png)、[记录17](../research/../../only-one-door-replica/tests/1-14-1-changing-event-3.png)、[记录18](../research/../../only-one-door-replica/tests/1-14-1-changing-end.png)、[记录19](../research/../../only-one-door-replica/tests/poki-changing-browser.json)、[记录20](../research/../../only-one-door-replica/tests/poki-changing-fidelity-final.log)、[记录21](../research/../../only-one-door-replica/tests/poki-changing-routes-final.log)、[记录22](../research/poki-changing-physics-comparison.json)、[记录23](../research/poki-changing-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：碰撞盒、输入缓冲/离台宽限、动画、按钮触发域、升降/横移/缩台/锯的速度端点与全部支路仍待校准。轨迹对照中第一关360候选比当前400在单个下跳片段更贴近，但上层避刺仍使用400；第五关残余轨迹误差约7像素。静态地形IoU约0.971..0.995仅覆盖初始形状；其余主线、前门支路、恶魔脸/地图、真实全量计数和手机尚未验收。 `ready_for_1_to_1=false`。

#### 1-14-2：侧柱沉下，避升降锯再跳消失台

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": [43, 367, 11, 29], "door_outer": [894, 72, 36, 36], "walls": [[0, 0, 30, 540], [930, 0, 30, 540]], "ceiling": [30, 0, 900, 36], "initial_platforms": [[30, 396, 36, 36], [426, 432, 72, 108], [858, 108, 72, 36]], "hidden_side_columns": [[300, 441, 72, 99], [552, 441, 72, 99]], "center_spike": [426, 420, 72, 12], "left_lift": {"x": 174, "initial_y": 432, "final_y": 140, "w": 108, "h": 36}, "left_lift_saws": {"x_centers": [192, 228, 264], "radius_approximately": 18, "motion": "appear above the rising platform, then travel down below it"}, "first_right_lift": {"x": 642, "w": 108, "h": 36, "motion": "rises from below viewport, continues beyond ceiling"}, "second_right_lift": {"x": 750, "w": 108, "h": 36, "motion": "rises after the first right lift; narrows to zero near the upper part of the room"}}`。

**主要解法**：跳隐藏左柱，落地再跳右到414折回约203，搭新升台。角色顶约200时右跳离开三锯、再回左236；跳第二右升台，等顶约200先原地跳到顶小于75，再向右落门台。

**失败/阻挡**：直接落中央撞刺；一直搭左台会被三锯杀；末升台消失，过早横跳撞门台底面会错失出口。

**旧稿问题**：旧稿普通上坡台阶，缺隐藏双柱、升台三锯、两次右升台和缩台。

**证据**：[记录1](../research/poki-live/fourteenth-door-raw/poki14-2-successor-check-final.png)、[记录2](../research/poki-live/fourteenth-door-raw/poki14-2-central-platform-route.json)、[记录3](../research/poki-live/fourteenth-door-raw/poki14-2-side-column-jump-probe.json)、[记录4](../research/poki-live/fourteenth-door-raw/poki14-2-left-saw-hop-right-transfer.json)、[记录5](../research/poki-live/fourteenth-door-raw/poki14-2-second-right-lift-route.json)、[记录6](../research/poki-live/fourteenth-door-raw/poki14-2-shrinking-platform-door-jump.json)、[记录7](../research/poki-live/fourteenth-door-raw/poki14-2-rise-before-door-step.json)、[记录8](../research/poki-live/fourteenth-door-raw/poki14-2-rise-before-door-step-action.js)、[记录9](../research/poki-live/fourteenth-door-raw/poki14-3-successor-check.json)、[记录10](../research/poki-live/fourteenth-door-raw/poki14-3-successor-check-final.png)、[记录11](../research/../../only-one-door-replica/tests/1-14-2-changing-start.png)、[记录12](../research/../../only-one-door-replica/tests/1-14-2-changing-support-null.png)、[记录13](../research/../../only-one-door-replica/tests/1-14-2-changing-event-0.png)、[记录14](../research/../../only-one-door-replica/tests/1-14-2-changing-support-left-column.png)、[记录15](../research/../../only-one-door-replica/tests/1-14-2-changing-event-1.png)、[记录16](../research/../../only-one-door-replica/tests/1-14-2-changing-event-2.png)、[记录17](../research/../../only-one-door-replica/tests/1-14-2-changing-support-left-lift.png)、[记录18](../research/../../only-one-door-replica/tests/1-14-2-changing-event-3.png)、[记录19](../research/../../only-one-door-replica/tests/1-14-2-changing-event-4.png)、[记录20](../research/../../only-one-door-replica/tests/1-14-2-changing-support-right-lift-2.png)、[记录21](../research/../../only-one-door-replica/tests/1-14-2-changing-event-5.png)、[记录22](../research/../../only-one-door-replica/tests/1-14-2-changing-support-door-base.png)、[记录23](../research/../../only-one-door-replica/tests/1-14-2-changing-end.png)、[记录24](../research/../../only-one-door-replica/tests/poki-changing-browser.json)、[记录25](../research/../../only-one-door-replica/tests/poki-changing-fidelity-final.log)、[记录26](../research/../../only-one-door-replica/tests/poki-changing-routes-final.log)、[记录27](../research/poki-changing-physics-comparison.json)、[记录28](../research/poki-changing-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：碰撞盒、输入缓冲/离台宽限、动画、按钮触发域、升降/横移/缩台/锯的速度端点与全部支路仍待校准。轨迹对照中第一关360候选比当前400在单个下跳片段更贴近，但上层避刺仍使用400；第五关残余轨迹误差约7像素。静态地形IoU约0.971..0.995仅覆盖初始形状；其余主线、前门支路、恶魔脸/地图、真实全量计数和手机尚未验收。 `ready_for_1_to_1=false`。

#### 1-14-3：按钮减速追锯，右端按钮才开回程洞

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": [70, 79, 11, 29], "door_outer": [858, 360, 36, 36], "initial_horizontal_platforms": [[30, 108, 72, 36], [68, 180, 826, 36], [68, 288, 862, 36], [68, 396, 862, 36]], "central_stubs": [[462, 72, 36, 72], [462, 216, 36, 36], [462, 324, 36, 36]], "center_button_x": 480, "middle_right_button_x": 912, "middle_hidden_spike": [642, 276, 36, 12], "left_openings": [[68, 180, 35, 36], [68, 288, 35, 36]], "ceiling": [30, 0, 900, 72], "left_inset": [30, 144, 38, 288], "lower_left_inset": [30, 432, 36, 108], "lower_right_inset": [894, 432, 36, 108], "upper_saw": {"initial_center_approximately": [984, 162], "radius_approximately": 36}}`。

**主要解法**：上层中央按钮立即左返，从左洞落中层；中层跑动变快，跳642刺，按右端按钮再返回左洞；落下层往右跨下层按钮与追锯进门。

**失败/阻挡**：按钮后不及时返左被追锯追上；中层中央按钮不能开第二洞，必须到右端。

**旧稿问题**：旧稿三层往右落，缺按钮减速、追锯、右端开洞和逐层折返。

**证据**：[记录1](../research/poki-live/fourteenth-door-raw/poki14-3-successor-check-final.png)、[记录2](../research/poki-live/fourteenth-door-raw/poki14-3-upper-corridor-right-probe.json)、[记录3](../research/poki-live/fourteenth-door-raw/poki14-3-upper-left-drop-renew-input.json)、[记录4](../research/poki-live/fourteenth-door-raw/poki14-3-upper-saw-hop-left-drop.json)、[记录5](../research/poki-live/fourteenth-door-raw/poki14-3-late-held-saw-hop.json)、[记录6](../research/poki-live/fourteenth-door-raw/poki14-3-middle-left-drop-lower-run.json)、[记录7](../research/poki-live/fourteenth-door-raw/poki14-3-immediate-button-retreat.json)、[记录8](../research/poki-live/fourteenth-door-raw/poki14-3-immediate-button-retreat-action.js)、[记录9](../research/poki-live/fourteenth-door-raw/poki14-3-middle-end-button-return.json)、[记录10](../research/poki-live/fourteenth-door-raw/poki14-3-middle-end-button-return-action.js)、[记录11](../research/poki-live/fourteenth-door-raw/poki14-3-lower-door-route.json)、[记录12](../research/poki-live/fourteenth-door-raw/poki14-3-lower-door-route-action.js)、[记录13](../research/poki-live/fourteenth-door-raw/poki14-4-successor-check.json)、[记录14](../research/poki-live/fourteenth-door-raw/poki14-4-successor-check-final.png)、[记录15](../research/../../only-one-door-replica/tests/1-14-3-changing-start.png)、[记录16](../research/../../only-one-door-replica/tests/1-14-3-changing-support-start.png)、[记录17](../research/../../only-one-door-replica/tests/1-14-3-changing-support-null.png)、[记录18](../research/../../only-one-door-replica/tests/1-14-3-changing-support-upper.png)、[记录19](../research/../../only-one-door-replica/tests/1-14-3-changing-button-upper-button.png)、[记录20](../research/../../only-one-door-replica/tests/1-14-3-changing-support-middle.png)、[记录21](../research/../../only-one-door-replica/tests/1-14-3-changing-event-0.png)、[记录22](../research/../../only-one-door-replica/tests/1-14-3-changing-button-middle-button.png)、[记录23](../research/../../only-one-door-replica/tests/1-14-3-changing-button-right-button.png)、[记录24](../research/../../only-one-door-replica/tests/1-14-3-changing-support-lower.png)、[记录25](../research/../../only-one-door-replica/tests/1-14-3-changing-event-1.png)、[记录26](../research/../../only-one-door-replica/tests/1-14-3-changing-button-lower-button.png)、[记录27](../research/../../only-one-door-replica/tests/1-14-3-changing-end.png)、[记录28](../research/../../only-one-door-replica/tests/poki-changing-browser.json)、[记录29](../research/../../only-one-door-replica/tests/poki-changing-fidelity-final.log)、[记录30](../research/../../only-one-door-replica/tests/poki-changing-routes-final.log)、[记录31](../research/poki-changing-physics-comparison.json)、[记录32](../research/poki-changing-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：碰撞盒、输入缓冲/离台宽限、动画、按钮触发域、升降/横移/缩台/锯的速度端点与全部支路仍待校准。轨迹对照中第一关360候选比当前400在单个下跳片段更贴近，但上层避刺仍使用400；第五关残余轨迹误差约7像素。静态地形IoU约0.971..0.995仅覆盖初始形状；其余主线、前门支路、恶魔脸/地图、真实全量计数和手机尚未验收。 `ready_for_1_to_1=false`。

#### 1-14-4：慢落中按右左右右，缩锯露出底门

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": [475, 43, 10, 29], "starting_platform": [462, 72, 36, 36], "giant_saw": {"center": [480, 486], "initial_radius_approximately": 150}, "wall_button_centers_in_order": [[930, 162], [30, 234], [930, 306], [930, 378]], "revealed_center_door_approximately": [462, 468, 36, 36], "center_bottom_support_approximately": [462, 504, 36, 36], "ceiling": [30, 0, 900, 36], "door_outer": [462, 468, 36, 36], "door_initially_visible_inside_saw": true}`。

**主要解法**：从顶块右走接右墙第一按钮，左到第二、右到第三，在右墙继续下降按第四；再左回中央慢落到底门。

**失败/阻挡**：左先或来回交替三次的路线不足；等待不会自动移除锯，未完成按钮顺序落中央仍失败。

**旧稿问题**：旧稿平地等待计时缩锯，缺慢落高速横移和右左右右四按钮。

**证据**：[记录1](../research/poki-live/fourteenth-door-raw/poki14-4-successor-check-final.png)、[记录2](../research/poki-live/fourteenth-door-raw/poki14-4-left-wall-giant-probe.json)、[记录3](../research/poki-live/fourteenth-door-raw/poki14-4-right-wall-button-probe.json)、[记录4](../research/poki-live/fourteenth-door-raw/poki14-4-wall-button-zigzag.json)、[记录5](../research/poki-live/fourteenth-door-raw/poki14-4-four-buttons-center-route.json)、[记录6](../research/poki-live/fourteenth-door-raw/poki14-4-four-buttons-center-route-action.js)、[记录7](../research/poki-live/fourteenth-door-raw/poki14-5-successor-check.json)、[记录8](../research/poki-live/fourteenth-door-raw/poki14-5-successor-check-final.png)、[记录9](../research/../../only-one-door-replica/tests/1-14-4-changing-start.png)、[记录10](../research/../../only-one-door-replica/tests/1-14-4-changing-support-null.png)、[记录11](../research/../../only-one-door-replica/tests/1-14-4-changing-button-right-1.png)、[记录12](../research/../../only-one-door-replica/tests/1-14-4-changing-button-left-2.png)、[记录13](../research/../../only-one-door-replica/tests/1-14-4-changing-button-right-3.png)、[记录14](../research/../../only-one-door-replica/tests/1-14-4-changing-button-right-4.png)、[记录15](../research/../../only-one-door-replica/tests/1-14-4-changing-support-bottom-support.png)、[记录16](../research/../../only-one-door-replica/tests/1-14-4-changing-end.png)、[记录17](../research/../../only-one-door-replica/tests/poki-changing-browser.json)、[记录18](../research/../../only-one-door-replica/tests/poki-changing-fidelity-final.log)、[记录19](../research/../../only-one-door-replica/tests/poki-changing-routes-final.log)、[记录20](../research/poki-changing-physics-comparison.json)、[记录21](../research/poki-changing-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：碰撞盒、输入缓冲/离台宽限、动画、按钮触发域、升降/横移/缩台/锯的速度端点与全部支路仍待校准。轨迹对照中第一关360候选比当前400在单个下跳片段更贴近，但上层避刺仍使用400；第五关残余轨迹误差约7像素。静态地形IoU约0.971..0.995仅覆盖初始形状；其余主线、前门支路、恶魔脸/地图、真实全量计数和手机尚未验收。 `ready_for_1_to_1=false`。

#### 1-14-5：五跳下阶，再换乘五块独立平台回门

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": [717, 151, 11, 29], "door_outer": [822, 144, 36, 36], "right_initial_columns": [[678, 180, 72, 360], [786, 180, 108, 360]], "left_descending_stairs": [[606, 216, 36, 36], [534, 252, 36, 36], [462, 288, 36, 36], [390, 324, 36, 36], [318, 360, 36, 36]], "ceiling_right": [246, 0, 684, 36], "observed_changed_right_column": "The first right column sinks while the lower left-going raft separates from it. The original stairs later descend, rather than remaining as an upward return route.", "moving_platforms_observed": [{"label": "A lower right-to-left raft", "w": 108, "h": 36, "top_y": 396, "initial_x_approximately": 678, "motion": "travels left past x102 and continues out of the left side"}, {"label": "B first left lift", "x": 102, "w": 108, "h": 36, "motion": "appears from below y540, rises through raft A, then continues above the top"}, {"label": "C middle right-to-left raft", "w": 108, "h": 36, "top_y": 252, "initial_x_approximately": 786, "motion": "travels left across the room and out of the left side"}, {"label": "D second left lift", "x": 102, "w": 108, "h": 36, "motion": "appears from below y540, rises and stops at y72"}, {"label": "E final left-to-right raft", "w": 108, "h": 36, "top_y": 108, "motion": "enters through the left wall, passes beneath lift D, then travels to the doorway"}]}`。

**主要解法**：五次左短跳下阶，等待台阶下沉落A；B升起穿过A换乘。B顶约125时右跳到244落C，C将出左墙时保持164落D；D升停72，等E露出210以右的悬出部分再右跳，搭E到762后右走离台落门。

**失败/阻挡**：近门早跳失败；不下阶错过A；留在C被送入左墙；E尚未露出右悬出部分就跳会掉下。

**旧稿问题**：旧稿普通上坡台阶，缺五跳下阶及A/B/C/D/E五台换乘。

**证据**：[记录1](../research/poki-live/fourteenth-door-raw/poki14-5-successor-check.json)、[记录2](../research/poki-live/fourteenth-door-raw/poki14-5-successor-check-final.png)、[记录3](../research/poki-live/fourteenth-door-raw/poki14-5-apparent-close-door-probe.json)、[记录4](../research/poki-live/fourteenth-door-raw/poki14-5-short-gap-edge-jump.json)、[记录5](../research/poki-live/fourteenth-door-raw/poki14-5-left-stair-descent.json)、[记录6](../research/poki-live/fourteenth-door-raw/poki14-5-return-stair-power-probe.json)、[记录7](../research/poki-live/fourteenth-door-raw/poki14-5-beyond-left-stair-probe.json)、[记录8](../research/poki-live/fourteenth-door-raw/poki14-5-beyond-left-grounded-retry.json)、[记录9](../research/poki-live/fourteenth-door-raw/poki14-5-early-jump-supported-landings.json)、[记录10](../research/poki-live/fourteenth-door-raw/poki14-5-full-automatic-platform-route-probe.json)、[记录11](../research/poki-live/fourteenth-door-raw/poki14-5-earlier-edge-full-platform-route.json)、[记录12](../research/poki-live/fourteenth-door-raw/poki14-5-second-platform-visible-transfer.json)、[记录13](../research/poki-live/fourteenth-door-raw/poki14-5-reloaded-third-high-platform-route.json)、[记录14](../research/poki-live/fourteenth-door-raw/poki14-5-left-stair-edge-jumps.json)、[记录15](../research/poki-live/fourteenth-door-raw/poki14-5-left-stair-edge-jumps-action.js)、[记录16](../research/poki-live/fourteenth-door-raw/poki14-5-left-stair-edge-jumps-final.png)、[记录17](../research/poki-live/fourteenth-door-raw/poki14-5-fast-pixel-supported-descent.json)、[记录18](../research/poki-live/fourteenth-door-raw/poki14-5-continuous-leftmost-platform-watch.json)、[记录19](../research/poki-live/fourteenth-door-raw/poki14-5-third-platform-neutral-drop-route.json)、[记录20](../research/poki-live/fourteenth-door-raw/poki14-5-emerging-right-platform-complete-route.json)、[记录21](../research/poki-live/fourteenth-door-raw/poki14-5-emerging-right-platform-complete-route-action.js)、[记录22](../research/poki-live/fourteenth-door-raw/poki14-5-emerging-right-platform-complete-route-final.png)、[记录23](../research/poki-live/fourteenth-door-raw/poki14-5-independent-completed-map.png)、[记录24](../research/poki-live/fourteenth-door-raw/independent-bilibili-14-5-906-925.jpg)、[记录25](../research/poki-live/fourteenth-door-raw/independent-bilibili-14-5-926-931.jpg)、[记录26](../research/../../only-one-door-replica/tests/1-14-5-changing-start.png)、[记录27](../research/../../only-one-door-replica/tests/1-14-5-changing-support-start.png)、[记录28](../research/../../only-one-door-replica/tests/1-14-5-changing-support-null.png)、[记录29](../research/../../only-one-door-replica/tests/1-14-5-changing-support-stair-0.png)、[记录30](../research/../../only-one-door-replica/tests/1-14-5-changing-support-stair-1.png)、[记录31](../research/../../only-one-door-replica/tests/1-14-5-changing-support-stair-2.png)、[记录32](../research/../../only-one-door-replica/tests/1-14-5-changing-event-0.png)、[记录33](../research/../../only-one-door-replica/tests/1-14-5-changing-support-stair-3.png)、[记录34](../research/../../only-one-door-replica/tests/1-14-5-changing-support-stair-4.png)、[记录35](../research/../../only-one-door-replica/tests/1-14-5-changing-event-2.png)、[记录36](../research/../../only-one-door-replica/tests/1-14-5-changing-event-1.png)、[记录37](../research/../../only-one-door-replica/tests/1-14-5-changing-support-raft-a.png)、[记录38](../research/../../only-one-door-replica/tests/1-14-5-changing-event-3.png)、[记录39](../research/../../only-one-door-replica/tests/1-14-5-changing-support-lift-b.png)、[记录40](../research/../../only-one-door-replica/tests/1-14-5-changing-support-raft-c.png)、[记录41](../research/../../only-one-door-replica/tests/1-14-5-changing-event-4.png)、[记录42](../research/../../only-one-door-replica/tests/1-14-5-changing-support-lift-d.png)、[记录43](../research/../../only-one-door-replica/tests/1-14-5-changing-event-5.png)、[记录44](../research/../../only-one-door-replica/tests/1-14-5-changing-support-raft-e.png)、[记录45](../research/../../only-one-door-replica/tests/1-14-5-changing-end.png)、[记录46](../research/../../only-one-door-replica/tests/poki-changing-browser.json)、[记录47](../research/../../only-one-door-replica/tests/poki-changing-fidelity-final.log)、[记录48](../research/../../only-one-door-replica/tests/poki-changing-routes-final.log)、[记录49](../research/poki-changing-physics-comparison.json)、[记录50](../research/poki-changing-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：碰撞盒、输入缓冲/离台宽限、动画、按钮触发域、升降/横移/缩台/锯的速度端点与全部支路仍待校准。轨迹对照中第一关360候选比当前400在单个下跳片段更贴近，但上层避刺仍使用400；第五关残余轨迹误差约7像素。静态地形IoU约0.971..0.995仅覆盖初始形状；其余主线、前门支路、恶魔脸/地图、真实全量计数和手机尚未验收。 `ready_for_1_to_1=false`。

#### 1-15-1：门换到柱后，开刺逼玩家再绕回来

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": [510, 186, 12, 30], "central_column": [462, 0, 36, 540], "crossbar": [426, 216, 108, 36], "door_outer": [426, 180, 36, 36], "changed_door_outer": [498, 180, 36, 36], "new_left_spikes_approximately": [426, 204, 36, 12], "continuous_floor": false, "raster_column_color_bounds": [461, 0, 38, 540]}`。

**主要解法**：离开右台往右绕到左侧，接近418诱门换右并冒左刺；立即左退绕回右侧，约510停稳并落右门台。

**失败/阻挡**：门换位后继续进原左台会撞新刺。

**旧稿问题**：旧稿连续地板、一根柱、横绕屏和单次冒刺，缺无地板双轴循环及门换位。

**证据**：[记录1](../research/poki-live/fifteenth-door-raw/poki15-1-door-swap-return-route.json)、[记录2](../research/poki-live/fifteenth-door-raw/poki15-2-left-door-probe-0-initial.png)、[记录3](../research/poki-live/fifteenth-door-raw/poki15-1-wrap-to-door-route.json)、[记录4](../research/../../only-one-door-replica/tests/1-15-1-loop-start.png)、[记录5](../research/../../only-one-door-replica/tests/1-15-1-loop-support-null.png)、[记录6](../research/../../only-one-door-replica/tests/1-15-1-loop-event-0.png)、[记录7](../research/../../only-one-door-replica/tests/1-15-1-loop-support-crossbar.png)、[记录8](../research/../../only-one-door-replica/tests/1-15-1-loop-end.png)、[记录9](../research/../../only-one-door-replica/tests/poki-loop-browser.json)、[记录10](../research/../../only-one-door-replica/tests/poki-loop-fidelity-final.log)、[记录11](../research/../../only-one-door-replica/tests/poki-loop-routes-final.log)、[记录12](../research/poki-loop-physics-comparison.json)、[记录13](../research/poki-loop-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：按钮/门/锯触发域、锯升入与横移端点时序、巨锯成长、碰撞盒、缓冲、摩擦与全部支路仍待标定。三个等x轨迹片段约6..14像素误差，仅拟合可见路径；地形IoU仅覆盖静态起始形状。原作第三关去程有三次跳输入，本地简化左行也可到安全台，替代路线是否一致尚未核实。主路线通过不等于精确1:1；剩余主线、前门支路、恶魔脸/地图、真实全量计数和手机未验收。 `ready_for_1_to_1=false`。

#### 1-15-2：逃出右侧笼子，在横锯间循环落回左门

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player_approximately": [890, 187, 12, 29], "right_wall": [930, 0, 30, 540], "cage_roof": [786, 108, 174, 36], "cage_left_wall": [786, 144, 36, 108], "start_ledge": [858, 216, 72, 36], "door_outer": [30, 324, 36, 36], "door_base": [0, 360, 66, 36], "saws": {"count": 5, "row_y": 450, "radius_approximately": 18, "spacing": 108, "initial_visible_centers_x": [12, 120, 228, 336, 444], "entry": "Rise vertically from below the bottom; after the player approaches the left third, slide right."}, "revealed_roof_spikes_approximately": [786, 96, 144, 12]}`。

**主要解法**：左退出生笼，避开从底部升起的五锯；约134停在锯缝中，等待竖向绕屏，再左移约42落门台。

**失败/阻挡**：持续左跑撞横锯；必须留在锯缝中等待竖向循环。

**旧稿问题**：旧稿连续地板中央柱与门前刺，缺右笼、升锯、横移五锯和左门落台。

**证据**：[记录1](../research/poki-live/fifteenth-door-raw/poki15-2-saw-gap-loop-route.json)、[记录2](../research/poki-live/fifteenth-door-raw/poki15-3-blocked-right-probe-0-initial.png)、[记录3](../research/poki-live/fifteenth-door-raw/poki15-2-left-door-probe.json)、[记录4](../research/../../only-one-door-replica/tests/1-15-2-loop-start.png)、[记录5](../research/../../only-one-door-replica/tests/1-15-2-loop-support-start.png)、[记录6](../research/../../only-one-door-replica/tests/1-15-2-loop-support-null.png)、[记录7](../research/../../only-one-door-replica/tests/1-15-2-loop-event-0.png)、[记录8](../research/../../only-one-door-replica/tests/1-15-2-loop-event-1.png)、[记录9](../research/../../only-one-door-replica/tests/1-15-2-loop-support-door-base.png)、[记录10](../research/../../only-one-door-replica/tests/1-15-2-loop-end.png)、[记录11](../research/../../only-one-door-replica/tests/poki-loop-browser.json)、[记录12](../research/../../only-one-door-replica/tests/poki-loop-fidelity-final.log)、[记录13](../research/../../only-one-door-replica/tests/poki-loop-routes-final.log)、[记录14](../research/poki-loop-physics-comparison.json)、[记录15](../research/poki-loop-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：按钮/门/锯触发域、锯升入与横移端点时序、巨锯成长、碰撞盒、缓冲、摩擦与全部支路仍待标定。三个等x轨迹片段约6..14像素误差，仅拟合可见路径；地形IoU仅覆盖静态起始形状。原作第三关去程有三次跳输入，本地简化左行也可到安全台，替代路线是否一致尚未核实。主路线通过不等于精确1:1；剩余主线、前门支路、恶魔脸/地图、真实全量计数和手机未验收。 `ready_for_1_to_1=false`。

#### 1-15-3：到最后安全台，再折返绕回打开的出生笼

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player_approximately": [43, 331, 12, 29], "left_upper_wall": [0, 0, 30, 324], "left_lower_wall": [0, 396, 30, 144], "right_upper_wall": [930, 0, 30, 324], "right_lower_wall": [930, 396, 30, 144], "left_roof": [0, 288, 138, 36], "cage_partition": [102, 324, 36, 36], "door_base": [0, 360, 210, 36], "door_outer": [174, 324, 36, 36], "floating_platforms": [[318, 360, 72, 36], [498, 360, 72, 36], [678, 360, 72, 36], [858, 360, 102, 36]], "revealed_spikes": [[498, 348, 72, 12], [678, 348, 72, 12], [858, 348, 36, 12]], "revealed_lower_trap_approximately": [174, 432, 180, 36]}`。

**主要解法**：从左窗口绕到右侧，经过平台区和竖向循环到318安全台；笼隔板打开且其他台出刺，向右返回并绕入左窗，经开笼进门。

**失败/阻挡**：起手往右被出生笼挡住；继续从门下左穿会撞174..354的宽暗刺。

**旧稿问题**：旧稿连续地板和中央柱，缺出生笼、四平台、回安全台开笼与下方宽刺。

**证据**：[记录1](../research/poki-live/fifteenth-door-raw/poki15-3-last-platform-return-through-opened-cage.json)、[记录2](../research/poki-live/fifteenth-door-raw/poki15-4-first-column-gap-probe-0-initial.png)、[记录3](../research/poki-live/fifteenth-door-raw/poki15-3-blocked-right-probe.json)、[记录4](../research/poki-live/fifteenth-door-raw/poki15-3-left-window-four-jumps.json)、[记录5](../research/poki-live/fifteenth-door-raw/poki15-3-final-gap-vertical-loop.json)、[记录6](../research/../../only-one-door-replica/tests/1-15-3-loop-start.png)、[记录7](../research/../../only-one-door-replica/tests/1-15-3-loop-support-door-base.png)、[记录8](../research/../../only-one-door-replica/tests/1-15-3-loop-support-platform-4.png)、[记录9](../research/../../only-one-door-replica/tests/1-15-3-loop-support-null.png)、[记录10](../research/../../only-one-door-replica/tests/1-15-3-loop-event-0.png)、[记录11](../research/../../only-one-door-replica/tests/1-15-3-loop-support-safe.png)、[记录12](../research/../../only-one-door-replica/tests/1-15-3-loop-end.png)、[记录13](../research/../../only-one-door-replica/tests/poki-loop-browser.json)、[记录14](../research/../../only-one-door-replica/tests/poki-loop-fidelity-final.log)、[记录15](../research/../../only-one-door-replica/tests/poki-loop-routes-final.log)、[记录16](../research/poki-loop-physics-comparison.json)、[记录17](../research/poki-loop-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：按钮/门/锯触发域、锯升入与横移端点时序、巨锯成长、碰撞盒、缓冲、摩擦与全部支路仍待标定。三个等x轨迹片段约6..14像素误差，仅拟合可见路径；地形IoU仅覆盖静态起始形状。原作第三关去程有三次跳输入，本地简化左行也可到安全台，替代路线是否一致尚未核实。主路线通过不等于精确1:1；剩余主线、前门支路、恶魔脸/地图、真实全量计数和手机未验收。 `ready_for_1_to_1=false`。

#### 1-15-4：四按钮开柱洞，交错横台与底部追锯

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player_approximately": [43, 187, 12, 29], "left_wall": [0, 0, 30, 540], "columns_initial": [[210, 0, 36, 540], [426, 0, 36, 540], [642, 0, 36, 540], [858, 0, 36, 540]], "top_ledges": [[246, 36, 144, 36], [462, 36, 144, 36], [678, 36, 144, 36]], "middle_ledges": [[0, 108, 138, 36], [318, 108, 108, 36], [498, 108, 144, 36], [714, 108, 144, 36]], "lower_ledges": [[246, 180, 72, 36], [462, 180, 144, 36], [678, 180, 144, 36]], "start_ledge": [0, 216, 138, 36], "door_outer": [912, 252, 36, 36], "door_base": [894, 288, 66, 36], "right_lower_wall": [930, 324, 30, 216], "button_centers_approximately": [[43, 102], [372, 102], [552, 174], [768, 102]], "column_openings_approximately": {"top": 324, "bottom": 432, "note": "First two settled openings measured from fresh-four-button-maze-route-final.png. The opening animates: initial top endpoints398/409 precede the settled324."}}`。

**主要解法**：首台右下再左对准43，经竖向循环按第一按钮；从柱下324..432洞进下一室。后二、四室上台右下到中台、左按按钮再左下到低台；第三室中台左下到低台、右按按钮。连续过四柱后约922对门并落台。

**失败/阻挡**：未按按钮柱洞不开；在下层通道长停会被底锯追上。顶部安全台暂停不是一律致死。

**旧稿问题**：旧稿连续地板和一柱，缺四按钮柱洞、交错横台和底锯。

**证据**：[记录1](../research/poki-live/fifteenth-door-raw/poki15-4-continuous-four-button-maze.json)、[记录2](../research/poki-live/fifteenth-door-raw/poki15-4-final-door-align-success.json)、[记录3](../research/poki-live/fifteenth-door-raw/poki15-5-observed-original-initial-0-initial.png)、[记录4](../research/poki-live/fifteenth-door-raw/poki15-4-alternating-ledge-buttons-maze-route.json)、[记录5](../research/poki-live/fifteenth-door-raw/poki15-4-fourth-gap-to-door-success.json)、[记录6](../research/../../only-one-door-replica/tests/1-15-4-loop-start.png)、[记录7](../research/../../only-one-door-replica/tests/1-15-4-loop-support-start.png)、[记录8](../research/../../only-one-door-replica/tests/1-15-4-loop-support-null.png)、[记录9](../research/../../only-one-door-replica/tests/1-15-4-loop-button-button-1.png)、[记录10](../research/../../only-one-door-replica/tests/1-15-4-loop-support-middle-1.png)、[记录11](../research/../../only-one-door-replica/tests/1-15-4-loop-support-column-1.png)、[记录12](../research/../../only-one-door-replica/tests/1-15-4-loop-support-top-2.png)、[记录13](../research/../../only-one-door-replica/tests/1-15-4-loop-support-middle-2.png)、[记录14](../research/../../only-one-door-replica/tests/1-15-4-loop-button-button-2.png)、[记录15](../research/../../only-one-door-replica/tests/1-15-4-loop-support-lower-2.png)、[记录16](../research/../../only-one-door-replica/tests/1-15-4-loop-support-column-2.png)、[记录17](../research/../../only-one-door-replica/tests/1-15-4-loop-support-top-3.png)、[记录18](../research/../../only-one-door-replica/tests/1-15-4-loop-support-middle-3.png)、[记录19](../research/../../only-one-door-replica/tests/1-15-4-loop-support-lower-3.png)、[记录20](../research/../../only-one-door-replica/tests/1-15-4-loop-button-button-3.png)、[记录21](../research/../../only-one-door-replica/tests/1-15-4-loop-support-column-3.png)、[记录22](../research/../../only-one-door-replica/tests/1-15-4-loop-support-top-4.png)、[记录23](../research/../../only-one-door-replica/tests/1-15-4-loop-support-middle-4.png)、[记录24](../research/../../only-one-door-replica/tests/1-15-4-loop-button-button-4.png)、[记录25](../research/../../only-one-door-replica/tests/1-15-4-loop-support-lower-4.png)、[记录26](../research/../../only-one-door-replica/tests/1-15-4-loop-event-0.png)、[记录27](../research/../../only-one-door-replica/tests/1-15-4-loop-support-column-4.png)、[记录28](../research/../../only-one-door-replica/tests/1-15-4-loop-support-door-base.png)、[记录29](../research/../../only-one-door-replica/tests/1-15-4-loop-end.png)、[记录30](../research/../../only-one-door-replica/tests/poki-loop-browser.json)、[记录31](../research/../../only-one-door-replica/tests/poki-loop-fidelity-final.log)、[记录32](../research/../../only-one-door-replica/tests/poki-loop-routes-final.log)、[记录33](../research/poki-loop-physics-comparison.json)、[记录34](../research/poki-loop-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：按钮/门/锯触发域、锯升入与横移端点时序、巨锯成长、碰撞盒、缓冲、摩擦与全部支路仍待标定。三个等x轨迹片段约6..14像素误差，仅拟合可见路径；地形IoU仅覆盖静态起始形状。原作第三关去程有三次跳输入，本地简化左行也可到安全台，替代路线是否一致尚未核实。主路线通过不等于精确1:1；剩余主线、前门支路、恶魔脸/地图、真实全量计数和手机未验收。 `ready_for_1_to_1=false`。

#### 1-15-5：双层单向跳口、前后锯夹行、诱巨锯后绕屏回门

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player_approximately": [476, 404, 8, 28], "door_outer": [210, 72, 36, 36], "start_support": [426, 432, 108, 72], "solid_rows": [[0, 108, 714, 36], [822, 108, 138, 36], [0, 180, 426, 36], [534, 180, 426, 36], [0, 252, 210, 36], [318, 252, 642, 36], [0, 324, 642, 36], [750, 324, 210, 36], [0, 396, 426, 36], [534, 396, 426, 36]], "dashed_hatches_bottom_to_top": [[426, 396, 108, 36], [642, 324, 108, 36], [210, 252, 108, 36], [426, 180, 108, 36], [714, 108, 108, 36]], "hatch_support_observation": "Four upper hatches catch the player at their bottom line after the first jump and at their top after a second jump. Settled visible player tops: second332/296, third260/224, fourth188/152, fifth116/80. Exact line thickness/collider remains unknown.", "observed_small_saw_rows_approximately": [306, 234, 162], "third_corridor_saws": {"count_observed": 2, "row_y": 162, "radius_approximately": 18, "front_wait_center_approximately": 480, "front_path_observed": "Enters from right, moves left to480, waits, then moves right.", "rear_path_observed": "Enters from left later and moves right; faster than the running player in these sampled traces."}, "top_giant_saw": {"center_y_approximately": 0, "radius_approximately": 108, "path_observed": "Emerges/grows near the left and rolls right through the top corridor.", "trigger": "Uncalibrated; turning at visible682 was too early to yield a safe route, waiting for a wide visible footprint was too late; turning near590 succeeded."}, "dashed_pixel_profile": {"tile_width": 36, "starts": [3, 14, 25], "width": 8, "height": 4}}`。

**主要解法**：出生凹槽跳上396层，左绕屏到694；上四个跳口各跳下沿、松开、再跳上沿。第二层左到402诱锯右撤绕到264；第三层右到480；第四层左到216，后锯刚露左边就右跑到730双跳。顶层左到590诱巨锯立即右撤，绕回左边右走进210门。

**失败/阻挡**：第二层直接向左撞锯；等后锯到70才返右会失败。顶层682过早折返或直接左返门均失败，必须先诱巨锯并右绕回来。

**旧稿问题**：旧稿连续地板和一柱，缺五层两段单向跳口、前后锯夹行与诱巨锯绕屏。

**证据**：[记录1](../research/poki-live/fifteenth-door-raw/poki15-5-earlier-giant-trigger-retreat.json)、[记录2](../research/poki-live/fifteenth-door-raw/poki15-5-independent-completed-map-and-sixteenth-successor-0-completed-fifteenth-door-map.png)、[记录3](../research/poki-live/fifteenth-door-raw/poki15-5-independent-sixteenth-layout.png)、[记录4](../research/poki-live/fifteenth-door-raw/poki15-5-double-jump-hatches-and-saws.json)、[记录5](../research/poki-live/fifteenth-door-raw/poki15-5-wrapped-hatch-route-first.json)、[记录6](../research/poki-live/fifteenth-door-raw/poki15-5-two-saw-baits-and-top-exit.json)、[记录7](../research/poki-live/fifteenth-door-raw/poki15-5-rear-saw-synchronized-return.json)、[记录8](../research/poki-live/fifteenth-door-raw/poki15-5-earlier-gap-and-fifth-hatch.json)、[记录9](../research/poki-live/fifteenth-door-raw/poki15-5-giant-bait-right-wrap-door-route.json)、[记录10](../research/poki-live/fifteenth-door-raw/poki15-5-visible-giant-trigger-right-wrap.json)、[记录11](../research/../../only-one-door-replica/tests/1-15-5-loop-start.png)、[记录12](../research/../../only-one-door-replica/tests/1-15-5-loop-support-hatch-0-upper.png)、[记录13](../research/../../only-one-door-replica/tests/1-15-5-loop-support-row-0-left.png)、[记录14](../research/../../only-one-door-replica/tests/1-15-5-loop-support-row-0-right.png)、[记录15](../research/../../only-one-door-replica/tests/1-15-5-loop-support-null.png)、[记录16](../research/../../only-one-door-replica/tests/1-15-5-loop-support-hatch-1-lower.png)、[记录17](../research/../../only-one-door-replica/tests/1-15-5-loop-support-hatch-1-upper.png)、[记录18](../research/../../only-one-door-replica/tests/1-15-5-loop-support-row-1-left.png)、[记录19](../research/../../only-one-door-replica/tests/1-15-5-loop-event-0.png)、[记录20](../research/../../only-one-door-replica/tests/1-15-5-loop-support-row-1-right.png)、[记录21](../research/../../only-one-door-replica/tests/1-15-5-loop-support-hatch-2-lower.png)、[记录22](../research/../../only-one-door-replica/tests/1-15-5-loop-support-hatch-2-upper.png)、[记录23](../research/../../only-one-door-replica/tests/1-15-5-loop-support-row-2-right.png)、[记录24](../research/../../only-one-door-replica/tests/1-15-5-loop-event-1.png)、[记录25](../research/../../only-one-door-replica/tests/1-15-5-loop-support-hatch-3-lower.png)、[记录26](../research/../../only-one-door-replica/tests/1-15-5-loop-support-hatch-3-upper.png)、[记录27](../research/../../only-one-door-replica/tests/1-15-5-loop-event-2.png)、[记录28](../research/../../only-one-door-replica/tests/1-15-5-loop-support-row-3-left.png)、[记录29](../research/../../only-one-door-replica/tests/1-15-5-loop-event-3.png)、[记录30](../research/../../only-one-door-replica/tests/1-15-5-loop-support-row-3-right.png)、[记录31](../research/../../only-one-door-replica/tests/1-15-5-loop-support-hatch-4-lower.png)、[记录32](../research/../../only-one-door-replica/tests/1-15-5-loop-support-hatch-4-upper.png)、[记录33](../research/../../only-one-door-replica/tests/1-15-5-loop-support-row-4-left.png)、[记录34](../research/../../only-one-door-replica/tests/1-15-5-loop-event-4.png)、[记录35](../research/../../only-one-door-replica/tests/1-15-5-loop-support-row-4-right.png)、[记录36](../research/../../only-one-door-replica/tests/1-15-5-loop-end.png)、[记录37](../research/../../only-one-door-replica/tests/poki-loop-browser.json)、[记录38](../research/../../only-one-door-replica/tests/poki-loop-fidelity-final.log)、[记录39](../research/../../only-one-door-replica/tests/poki-loop-routes-final.log)、[记录40](../research/poki-loop-physics-comparison.json)、[记录41](../research/poki-loop-terrain-comparison.json)。

**当前范围**：精确1:1仍未完成：按钮/门/锯触发域、锯升入与横移端点时序、巨锯成长、碰撞盒、缓冲、摩擦与全部支路仍待标定。三个等x轨迹片段约6..14像素误差，仅拟合可见路径；地形IoU仅覆盖静态起始形状。原作第三关去程有三次跳输入，本地简化左行也可到安全台，替代路线是否一致尚未核实。主路线通过不等于精确1:1；剩余主线、前门支路、恶魔脸/地图、真实全量计数和手机未验收。 `ready_for_1_to_1=false`。

#### 1-16-1：低顶阶梯谷里的双锯、顶刺传送、移门和返程坑

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": [80, 260, 10, 28], "estimated_player_collision_not_measured": [82, 259, 12, 29], "door_outer": [858, 252, 36, 36], "left_shifted_door_outer": [30, 252, 36, 36], "floor": [30, 288, 900, 252], "left_wall": [0, 0, 30, 540], "right_wall": [930, 0, 30, 540], "ceiling_steps": [[30, 0, 900, 144], [66, 144, 828, 36], [102, 180, 756, 36], [138, 216, 684, 36]], "return_pit": [66, 288, 36, 252], "floor_saw_radius_approximately": 18, "first_saw_pause_center_approximately": 552, "second_saw_entry_center": 840, "second_saw_pause_center_approximately": 192, "revealed_ceiling_spikes": [174, 252, 612, 12], "revealed_portal_outer_approximately": [786, 252, 36, 36]}`。

**主要解法**：走近200诱双锯，退到128外起跳并在左阶梯等回锯；再跳避回锯，向右跑过顶刺波进786传送门，回出生后再诱门左移；左返128起跳跨66..102新坑，进30左门。

**失败/阻挡**：最低顶下跳不过地锯；门移位后必须返左跨新坑，本地禁止移动门掠过身体就提前通关。

**旧稿问题**：旧稿只有平地、一个静态锯和移门，缺低顶四级阶梯、两锯、顶刺波、传送返程及新坑。

**证据**：[记录1](../research/poki-live/sixteenth-door-raw/poki16-1-safe-wait-whole-trap-sequence.json)、[记录2](../research/poki-live/sixteenth-door-raw/poki16-1-uninterrupted-wave-portal-door-route.json)、[记录3](../research/poki-live/sixteenth-door-raw/poki16-1-post-portal-return-and-pit.json)、[记录4](../research/poki-live/sixteenth-door-raw/poki16-1-independent-after-door-animation-0-initial.png)、[记录5](../research/poki-live/sixteenth-door-raw/poki16-1-direct-right-probe.json)、[记录6](../research/poki-live/sixteenth-door-raw/poki16-1-jump-at-door-probe.json)、[记录7](../research/poki-live/sixteenth-door-raw/poki16-1-lure-first-saw-to-stairs.json)、[记录8](../research/poki-live/sixteenth-door-raw/poki16-1-clear-stairs-jump-first-saw.json)、[记录9](../research/poki-live/sixteenth-door-raw/poki16-1-after-two-saws-return-route.json)、[记录10](../research/../../only-one-door-replica/tests/1-16-1-finale-start.png)、[记录11](../research/../../only-one-door-replica/tests/1-16-1-finale-support-p7.png)、[记录12](../research/../../only-one-door-replica/tests/1-16-1-finale-event-0.png)、[记录13](../research/../../only-one-door-replica/tests/1-16-1-finale-support-null.png)、[记录14](../research/../../only-one-door-replica/tests/1-16-1-finale-event-1.png)、[记录15](../research/../../only-one-door-replica/tests/1-16-1-finale-event-2.png)、[记录16](../research/../../only-one-door-replica/tests/1-16-1-finale-event-3.png)、[记录17](../research/../../only-one-door-replica/tests/1-16-1-finale-event-4.png)、[记录18](../research/../../only-one-door-replica/tests/1-16-1-finale-portal-return-portal-1.png)、[记录19](../research/../../only-one-door-replica/tests/1-16-1-finale-event-5.png)、[记录20](../research/../../only-one-door-replica/tests/1-16-1-finale-end.png)、[记录21](../research/../../only-one-door-replica/tests/poki-finale-browser.json)、[记录22](../research/../../only-one-door-replica/tests/poki-finale-browser-negative.json)、[记录23](../research/../../only-one-door-replica/tests/poki-finale-fidelity-final.log)、[记录24](../research/../../only-one-door-replica/tests/poki-finale-all-routes-final.log)、[记录25](../research/poki-finale-terrain-comparison.json)。

**当前范围**：主机关与本地主要路线已通过，精确1:1仍未完成。16-1原作成功仍是三段连续记录，整段重录待补；16-2本地采用明确等待及填回时序，原作横推的两种时机、额外落块和门速度需标定；16-3升台一侧碰撞、隐形台边界和下门轨迹未精确量取；16-4锯端点/周期、末门柱缩去方式与源画面108高可见头部尚有差异，本地最后等0.3秒，原作等24采样帧，二者不得写成相同参数；16-5当前只降低跑速，原作是否整体时间缩放、巨型轮廓、抖屏和门动画未标定；未编号结尾返回的是本地选关，原作地图/恶魔眼动画尚未完整复刻。剩余PartII及后续主线、全量清点、前门支路和手机未验收。 `ready_for_1_to_1=false`。

#### 1-16-2：切开又填回的长台、横推柱和末段扩坑

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": [80, 188, 10, 28], "door_outer": [858, 180, 36, 36], "ceiling": [0, 0, 960, 108], "initial_main_platform": [66, 216, 828, 180], "first_floor_cut": [102, 216, 36, 180], "middle_floor_cut": [282, 216, 36, 180], "last_floor_cut": [642, 216, 72, 180], "extra_falling_block_at_last_cut": [606, 216, 36, 180], "first_column_initial_x": 210, "first_column_width": 36, "first_column_sampled_top_y": 180, "first_column_left_destination_approximately": 102, "second_column_initial": [498, 144, 36, 252], "second_column_left_destination_approximately": 102, "last_column_revealed": [714, 144, 36, 252], "exit_floor_cut": [858, 216, 36, 180], "right_shifted_door_outer": [894, 180, 36, 36]}`。

**主要解法**：早跳第一切口，被210柱回推后再跳；跨282切口，498柱回推时切口已填回；近627反向跳诱606落块和714柱，等填回后跳642..714；822附近再跳入894移后门。

**失败/阻挡**：直走掉102切口；横推柱、606额外落块与门原支撑开坑需等待或重跳。

**旧稿问题**：旧稿两块碎地和短暂藏门，缺矩形台五次切口、三柱横推、填回、扩坑和右移出口。

**证据**：[记录1](../research/poki-live/sixteenth-door-raw/poki16-2-complete-column-lure-and-shifted-door.json)、[记录2](../research/poki-live/sixteenth-door-raw/poki16-2-independent-successor-16-3-0-next-stage-initial.png)、[记录3](../research/poki-live/sixteenth-door-raw/poki16-2-direct-floor-probe.json)、[记录4](../research/poki-live/sixteenth-door-raw/poki16-2-stationary-retry-then-two-jumps.json)、[记录5](../research/poki-live/sixteenth-door-raw/poki16-2-jump-during-pushing-column.json)、[记录6](../research/poki-live/sixteenth-door-raw/poki16-2-early-last-floor-jump.json)、[记录7](../research/poki-live/sixteenth-door-raw/poki16-2-lean-first-push-jump.json)、[记录8](../research/poki-live/sixteenth-door-raw/poki16-2-long-jump-after-last-column.json)、[记录9](../research/poki-live/sixteenth-door-raw/poki16-2-back-jump-lure-last-column.json)、[记录10](../research/poki-live/sixteenth-door-raw/poki16-2-cached-pixel-moving-door-route.json)、[记录11](../research/../../only-one-door-replica/tests/1-16-2-finale-start.png)、[记录12](../research/../../only-one-door-replica/tests/1-16-2-finale-support-null.png)、[记录13](../research/../../only-one-door-replica/tests/1-16-2-finale-event-0.png)、[记录14](../research/../../only-one-door-replica/tests/1-16-2-finale-event-1.png)、[记录15](../research/../../only-one-door-replica/tests/1-16-2-finale-support-main-platform.png)、[记录16](../research/../../only-one-door-replica/tests/1-16-2-finale-event-2.png)、[记录17](../research/../../only-one-door-replica/tests/1-16-2-finale-event-3.png)、[记录18](../research/../../only-one-door-replica/tests/1-16-2-finale-event-4.png)、[记录19](../research/../../only-one-door-replica/tests/1-16-2-finale-event-5.png)、[记录20](../research/../../only-one-door-replica/tests/1-16-2-finale-event-6.png)、[记录21](../research/../../only-one-door-replica/tests/1-16-2-finale-support-exit-support.png)、[记录22](../research/../../only-one-door-replica/tests/1-16-2-finale-end.png)、[记录23](../research/../../only-one-door-replica/tests/poki-finale-browser.json)、[记录24](../research/../../only-one-door-replica/tests/poki-finale-browser-negative.json)、[记录25](../research/../../only-one-door-replica/tests/poki-finale-fidelity-final.log)、[记录26](../research/../../only-one-door-replica/tests/poki-finale-all-routes-final.log)、[记录27](../research/poki-finale-terrain-comparison.json)。

**当前范围**：主机关与本地主要路线已通过，精确1:1仍未完成。16-1原作成功仍是三段连续记录，整段重录待补；16-2本地采用明确等待及填回时序，原作横推的两种时机、额外落块和门速度需标定；16-3升台一侧碰撞、隐形台边界和下门轨迹未精确量取；16-4锯端点/周期、末门柱缩去方式与源画面108高可见头部尚有差异，本地最后等0.3秒，原作等24采样帧，二者不得写成相同参数；16-5当前只降低跑速，原作是否整体时间缩放、巨型轮廓、抖屏和门动画未标定；未编号结尾返回的是本地选关，原作地图/恶魔眼动画尚未完整复刻。剩余PartII及后续主线、全量清点、前门支路和手机未验收。 `ready_for_1_to_1=false`。

#### 1-16-3：圆点标记、弹跳升台、隐形阶梯和多次下落传送

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player": [26, 368, 10, 28], "ceiling": [0, 0, 960, 36], "left_floor": [0, 396, 246, 144], "right_floor": [714, 396, 246, 144], "door_outer": [858, 360, 36, 36], "initial_upper_platform": [318, 180, 324, 36], "upper_opening": [462, 180, 36, 36], "rising_bounce_tile": [246, 432, 36, 36], "rising_tile_destination_top": 180, "ground_marker_centers": [[84, 378], [156, 378], [228, 378]], "upper_marker_centers": [[552, 162], [588, 162], [624, 162], [588, 126], [624, 126], [624, 90]], "upper_portal_outer": [642, 36, 36, 36], "lower_portal_top": 468, "first_portal_arrival_black_player": [327, 258, 18, 24], "second_portal_arrival_black_player": [435, 258, 18, 24], "third_portal_arrival_black_player": [543, 258, 18, 24], "fourth_portal_arrival_black_player": [651, 258, 18, 24], "invisible_step_tops_from_player_support": [144, 108, 72], "invisible_step_colliders_not_measured": [[534, 144, 36, 36], [570, 108, 36, 36], [606, 72, 36, 36]]}`。

**主要解法**：左地面三段跳，上246升台自动弹起到318长台；跳462缺口，分跳144/108/72隐形台进上门；追468移动底门，三次下落到435/543/651后右进858出口。

**失败/阻挡**：第一、二圆点可直走，第三附近地面接触致死；离开上门后一直向右会错过移动下门。

**旧稿问题**：旧稿三浮台与直接右传送，缺地面标记区别、升台连续弹跳、隐形三阶和反复追移动下门。

**证据**：[记录1](../research/poki-live/sixteenth-door-raw/poki16-3-track-antialiased-moving-portal.json)、[记录2](../research/poki-live/sixteenth-door-raw/poki16-3-independent-successor-16-4-0-next-stage-initial.png)、[记录3](../research/../../only-one-door-replica/tests/1-16-3-finale-start.png)、[记录4](../research/../../only-one-door-replica/tests/1-16-3-finale-support-p2.png)、[记录5](../research/../../only-one-door-replica/tests/1-16-3-finale-support-null.png)、[记录6](../research/../../only-one-door-replica/tests/1-16-3-finale-event-0.png)、[记录7](../research/../../only-one-door-replica/tests/1-16-3-finale-support-upper-platform.png)、[记录8](../research/../../only-one-door-replica/tests/1-16-3-finale-event-1.png)、[记录9](../research/../../only-one-door-replica/tests/1-16-3-finale-support-hidden-step-3.png)、[记录10](../research/../../only-one-door-replica/tests/1-16-3-finale-portal-upper-portal-1.png)、[记录11](../research/../../only-one-door-replica/tests/1-16-3-finale-portal-lower-portal-1.png)、[记录12](../research/../../only-one-door-replica/tests/1-16-3-finale-portal-lower-portal-2.png)、[记录13](../research/../../only-one-door-replica/tests/1-16-3-finale-portal-lower-portal-3.png)、[记录14](../research/../../only-one-door-replica/tests/1-16-3-finale-support-p3.png)、[记录15](../research/../../only-one-door-replica/tests/1-16-3-finale-end.png)、[记录16](../research/../../only-one-door-replica/tests/poki-finale-browser.json)、[记录17](../research/../../only-one-door-replica/tests/poki-finale-browser-negative.json)、[记录18](../research/../../only-one-door-replica/tests/poki-finale-fidelity-final.log)、[记录19](../research/../../only-one-door-replica/tests/poki-finale-all-routes-final.log)、[记录20](../research/poki-finale-terrain-comparison.json)。

**当前范围**：主机关与本地主要路线已通过，精确1:1仍未完成。16-1原作成功仍是三段连续记录，整段重录待补；16-2本地采用明确等待及填回时序，原作横推的两种时机、额外落块和门速度需标定；16-3升台一侧碰撞、隐形台边界和下门轨迹未精确量取；16-4锯端点/周期、末门柱缩去方式与源画面108高可见头部尚有差异，本地最后等0.3秒，原作等24采样帧，二者不得写成相同参数；16-5当前只降低跑速，原作是否整体时间缩放、巨型轮廓、抖屏和门动画未标定；未编号结尾返回的是本地选关，原作地图/恶魔眼动画尚未完整复刻。剩余PartII及后续主线、全量清点、前门支路和手机未验收。 `ready_for_1_to_1=false`。

#### 1-16-4：反转重力绕横梁、六按钮连锁、折返新刺和门槽追锯

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player_approximately": [42, 222, 12, 30], "left_wall": [0, 0, 30, 540], "beam_top_and_bottom": [252, 288], "initial_right_inner_column": [858, 36, 36, 252], "initial_right_outer_column": [894, 0, 36, 324], "revealed_door_outer": [894, 216, 36, 36], "door_shaft_visible_top_in_successful_route": 108, "button_centers_in_activation_order": [[228, 288], [336, 252], [840, 288], [228, 252], [444, 288], [606, 252]], "unpressed_button_visible_width_and_height_approximately": [24, 12], "top_spikes_revealed_on_return": [246, 240, 36, 12], "lower_spikes_left_of_fifth_button": [390, 288, 36, 12], "lower_spikes_right_of_fifth_button": [462, 288, 36, 12], "saw_center_rows": [252, 288], "saw_radius_initial_approximately": 24, "saw_radius_late_approximately": 42}`。

**主要解法**：上下翻重力绕横梁，按下228、上336、下840、上228、下444、上606；回程绕开246顶刺，444两侧新刺通过原地绕屏直落按钮；绕过最后上下大锯，等间隙再绕屏下落到894门槽。

**失败/阻挡**：未按六钮不能走通；下侧横走444前新刺致死；本地延长最后等待到0.82秒会撞返回上锯。

**旧稿问题**：旧稿平地顶板及一次自动翻重力，缺绕屏横梁、六钮链、新刺和门槽追锯。

**证据**：[记录1](../research/poki-live/sixteenth-door-raw/poki16-4-delayed-last-wall-wrap.json)、[记录2](../research/poki-live/sixteenth-door-raw/poki16-4-independent-successor-16-5-0-next-stage-initial.png)、[记录3](../research/poki-live/sixteenth-door-raw/poki16-4-beam-up-probe.json)、[记录4](../research/poki-live/sixteenth-door-raw/poki16-4-wrap-past-right-wall.json)、[记录5](../research/poki-live/sixteenth-door-raw/poki16-4-three-buttons-route.json)、[记录6](../research/poki-live/sixteenth-door-raw/poki16-4-grounded-sequential-buttons.json)、[记录7](../research/poki-live/sixteenth-door-raw/poki16-4-fourth-button-early-air-alignment.json)、[记录8](../research/poki-live/sixteenth-door-raw/poki16-4-six-buttons-last-saw-avoidance.json)、[记录9](../research/poki-live/sixteenth-door-raw/poki16-4-door-shaft-wait-for-upper-saw.json)、[记录10](../research/../../only-one-door-replica/tests/1-16-4-finale-start.png)、[记录11](../research/../../only-one-door-replica/tests/1-16-4-finale-support-beam.png)、[记录12](../research/../../only-one-door-replica/tests/1-16-4-finale-support-null.png)、[记录13](../research/../../only-one-door-replica/tests/1-16-4-finale-button-button-0.png)、[记录14](../research/../../only-one-door-replica/tests/1-16-4-finale-button-button-1.png)、[记录15](../research/../../only-one-door-replica/tests/1-16-4-finale-button-button-2.png)、[记录16](../research/../../only-one-door-replica/tests/1-16-4-finale-button-button-3.png)、[记录17](../research/../../only-one-door-replica/tests/1-16-4-finale-button-button-4.png)、[记录18](../research/../../only-one-door-replica/tests/1-16-4-finale-button-button-5.png)、[记录19](../research/../../only-one-door-replica/tests/1-16-4-finale-support-door-base.png)、[记录20](../research/../../only-one-door-replica/tests/1-16-4-finale-end.png)、[记录21](../research/../../only-one-door-replica/tests/poki-finale-browser.json)、[记录22](../research/../../only-one-door-replica/tests/poki-finale-browser-negative.json)、[记录23](../research/../../only-one-door-replica/tests/poki-finale-fidelity-final.log)、[记录24](../research/../../only-one-door-replica/tests/poki-finale-all-routes-final.log)、[记录25](../research/poki-finale-terrain-comparison.json)。

**当前范围**：主机关与本地主要路线已通过，精确1:1仍未完成。16-1原作成功仍是三段连续记录，整段重录待补；16-2本地采用明确等待及填回时序，原作横推的两种时机、额外落块和门速度需标定；16-3升台一侧碰撞、隐形台边界和下门轨迹未精确量取；16-4锯端点/周期、末门柱缩去方式与源画面108高可见头部尚有差异，本地最后等0.3秒，原作等24采样帧，二者不得写成相同参数；16-5当前只降低跑速，原作是否整体时间缩放、巨型轮廓、抖屏和门动画未标定；未编号结尾返回的是本地选关，原作地图/恶魔眼动画尚未完整复刻。剩余PartII及后续主线、全量清点、前门支路和手机未验收。 `ready_for_1_to_1=false`。

#### 1-16-5：六凸钮逐次减速抖屏、左移出口和右侧巨型锯齿压墙

指定[Poki](https://poki.com/zh/g/level-devil)构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"idle_black_player_approximately": [78, 258, 12, 30], "floor": [0, 288, 960, 252], "initial_door_outer": [858, 252, 36, 36], "shifted_left_door_outer": [30, 252, 36, 36], "initial_button_centers": [228, 336, 444, 552, 660, 768], "initial_button_visible_top": 276, "initial_button_visible_width_approximately": 24}`。

**主要解法**：右行逐个踩六凸钮，移动变慢、抖屏增强；出口移到30左边后立即左返，赶在右侧巨大锯齿压墙前进门；进入未编号景色门场景，拒绝传送后走左紫门回选关。

**失败/阻挡**：门左移后继续右行会被巨大锯齿追上。

**旧稿问题**：旧稿开场从右向左跨三刺，缺从左开始六钮减速抖屏、临末移门、巨型压墙和景色门后继。

**证据**：[记录1](../research/poki-live/sixteenth-door-raw/poki16-5-walk-buttons-and-left-door-return.json)、[记录2](../research/poki-live/sixteenth-door-raw/poki16-5-independent-completed-successor-0-next-stage-initial.png)、[记录3](../research/poki-live/sixteenth-door-raw/poki16-5-continue-right-after-six-buttons.json)、[记录4](../research/../../only-one-door-replica/tests/1-16-5-finale-start.png)、[记录5](../research/../../only-one-door-replica/tests/1-16-5-finale-support-p1.png)、[记录6](../research/../../only-one-door-replica/tests/1-16-5-finale-button-slow-button-0.png)、[记录7](../research/../../only-one-door-replica/tests/1-16-5-finale-button-slow-button-1.png)、[记录8](../research/../../only-one-door-replica/tests/1-16-5-finale-button-slow-button-2.png)、[记录9](../research/../../only-one-door-replica/tests/1-16-5-finale-button-slow-button-3.png)、[记录10](../research/../../only-one-door-replica/tests/1-16-5-finale-button-slow-button-4.png)、[记录11](../research/../../only-one-door-replica/tests/1-16-5-finale-button-slow-button-5.png)、[记录12](../research/../../only-one-door-replica/tests/1-16-5-finale-event-0.png)、[记录13](../research/../../only-one-door-replica/tests/1-16-5-finale-end.png)、[记录14](../research/../../only-one-door-replica/tests/poki-finale-browser.json)、[记录15](../research/../../only-one-door-replica/tests/poki-finale-browser-negative.json)、[记录16](../research/../../only-one-door-replica/tests/poki-finale-fidelity-final.log)、[记录17](../research/../../only-one-door-replica/tests/poki-finale-all-routes-final.log)、[记录18](../research/poki-finale-terrain-comparison.json)。

**当前范围**：主机关与本地主要路线已通过，精确1:1仍未完成。16-1原作成功仍是三段连续记录，整段重录待补；16-2本地采用明确等待及填回时序，原作横推的两种时机、额外落块和门速度需标定；16-3升台一侧碰撞、隐形台边界和下门轨迹未精确量取；16-4锯端点/周期、末门柱缩去方式与源画面108高可见头部尚有差异，本地最后等0.3秒，原作等24采样帧，二者不得写成相同参数；16-5当前只降低跑速，原作是否整体时间缩放、巨型轮廓、抖屏和门动画未标定；未编号结尾返回的是本地选关，原作地图/恶魔眼动画尚未完整复刻。剩余PartII及后续主线、全量清点、前门支路和手机未验收。 `ready_for_1_to_1=false`。

### 4.3 第1–10门：录像与文字对照

以下50条补入同编号录像的相对布局、变化与可见路线。文字原文仍保留；编号吻合不代表不同构建的触发与输入完全相同。

#### 1-1-1：地面突开深缝

证据：[00:09–00:15](https://www.bilibili.com/video/BV1gzGA64EvM/?t=9)。适用版本：2024光环助手文字攻略与2026录像的同编号对照；二者版本未显示为同一构建，逐关相同不能推广为整包一致。

**相对布局**：矩形横房左起点，右门，起初平地。

**可见机关变化**：15秒门左側地面突然开直达下边界深缝；上下边出现巨齿转场。

**录像路线**：
1. 沿地面向右
2. 临近右门时须处理新缝，跳跃瞬间未覆盖。

**文字攻略对照（S16原文）**：前面可以走快一点，后面走慢一点看到陷阱之后直接跳过去

文字与录像分别保留；原文按键说法未被无按键日志的录像独立验证。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 1-1-2：门前双深缝

证据：[00:18–00:21](https://www.bilibili.com/video/BV1gzGA64EvM/?t=18)。适用版本：2024光环助手文字攻略与2026录像的同编号对照；二者版本未显示为同一构建，逐关相同不能推广为整包一致。

**相对布局**：长平房左起点右门。

**可见机关变化**：右侧地面先后开两竖缝，中间只留细柱。

**录像路线**：
1. 向右经过平地
2. 门前跨两新缝，完整落点未覆盖。

**文字攻略对照（S16原文）**：连跳

文字与录像分别保留；原文按键说法未被无按键日志的录像独立验证。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 1-1-3：深缝换位

证据：[00:24–00:27](https://www.bilibili.com/video/BV1gzGA64EvM/?t=24)。适用版本：2024光环助手文字攻略与2026录像的同编号对照；二者版本未显示为同一构建，逐关相同不能推广为整包一致。

**相对布局**：短横房右门，门左深缝。

**可见机关变化**：深缝由门左转到房中；门随后不再可见。

**录像路线**：
1. 从左向右
2. 绕换位深缝到原右門位置，成功触门未覆盖。

**文字攻略对照（S16原文）**：陷阱会向前移动

文字与录像分别保留；原文按键说法未被无按键日志的录像独立验证。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 1-1-4：身后深坑

证据：[00:30–00:33](https://www.bilibili.com/video/BV1gzGA64EvM/?t=30)。适用版本：2024光环助手文字攻略与2026录像的同编号对照；二者版本未显示为同一构建，逐关相同不能推广为整包一致。

**相对布局**：横房左起点右门，初始平地。

**可见机关变化**：角色从左到中部后，左侧地面开宽深坑。

**录像路线**：
1. 向右移动避开身后新坑
2. 继续到右门。钥匙补录单独记录。

**文字攻略对照（S16原文）**：陷阱会加大，跳过陷阱后快速移动

文字与录像分别保留；原文按键说法未被无按键日志的录像独立验证。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 1-1-5：大坑停止后门前再开坑

证据：[00:37–00:42](https://www.bilibili.com/video/BV1gzGA64EvM/?t=37)、S16 独立 GIF，以及 2026-11-24 指定 Poki 构建实跑。该关共通顺序已核对，不能推广为整包一致；原始碰撞和物理参数仍未取得。

**相对布局**：起初是左出生、右门的平直走廊。撤回旧稿的初始高台与台阶描述；那是大坑扩张后的地形。

**可见机关变化**：左墙侧缺口向右扩大，至中部停止；门前随后单独开窄缝。屏幕归一化测量：大坑终点约 498，末坑约 678–714，地面 y=360。

**录像路线**：
1. 向右持续走，保持在大坑扩张的前方。
2. 大坑停止后，可在剩余平地停住。
3. 靠近门前窄缝后跳过，落地进门。原作成功后返回地图。

**文字攻略对照（S16原文）**：等待陷阱范围停止加大时，可以在原地保持不动，等待第二个陷阱出现后跳过陷阱

文字与录像分别保留；原文按键说法未被无按键日志的录像独立验证。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 1-2-1：落台后地刺向左挪

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，2026-11-24 构建 `1cadebb3-d6cc-49ba-872b-a78291c7b895`。辅助录像与原文字攻略仅作逐关对照，不据此推定整包一致。

**可见布局**：右上短平台 x498..642、顶面216；左侧实心顶面压到252；下层地面360，左门246。 坐标按960×540截图取整，非原作碰撞数据。

**原作机关**：下到右侧后向左走。第一组刺606..642固定，第二组426..462在接近时向左挪一格到390..426。

**实玩路线**：
1. 向右离开上平台，落到右侧下层。
2. 向左靠近并跨过第一组刺。
3. 触发第二组左移，留好距离再跨过去，走进左门。

**文字攻略对照（S16原文）**：第二个碰钉会向前移动，快走到第二个碰钉，可以走慢一点，等待碰钉移动完成后，再跳过碰钉

**过门证据**：原作正常按方向键与W过门，后继关或地图已观察。 截图见 [1-2-1-initial.png](../research/poki-live/1-2-1-initial.png)、[1-2-1-second-spike-moved.png](../research/poki-live/1-2-1-second-spike-moved.png)、[1-2-1-exit.png](../research/poki-live/1-2-1-exit.png)、[1-2-2-initial.png](../research/poki-live/1-2-2-initial.png)。

**复刻修正**：旧稿是右起点的单层平地，第二组刺仅隐藏后升起，没有上平台和左移。 已替换为上述布局和机关路线。

**核验边界**：原作失败已观察；复刻错误路线、正确路线与重开已检查。触发范围、速度、物理和精确碰撞仍为复刻调校值，`ready_for_1_to_1=false`。

#### 1-2-2：中刺退来末刺挪走

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，2026-11-24 构建 `1cadebb3-d6cc-49ba-872b-a78291c7b895`。辅助录像与原文字攻略仅作逐关对照，不据此推定整包一致。

**可见布局**：低顶长房间，三组初始地刺246、462、678，各宽36；地面324，右门822。 坐标按960×540截图取整，非原作碰撞数据。

**原作机关**：中间刺向左退到426，逼近玩家；末刺则向右移到714。按原位置贸然起跳或贴住后退刺会死亡。

**实玩路线**：
1. 跨过固定的第一组刺。
2. 触发中刺后退，退开并观察它的位置，再跳过去。
3. 触发末刺向右挪动，调整起跳距离，跨过去进右门。

**文字攻略对照（S16原文）**：第二个碰钉会向后移动，进行小范围前后移动，等待碰钉加载完成。第三个碰钉停止向前移动后，往回走一步，再跳过碰钉

**过门证据**：原作正常按方向键与W过门，后继关或地图已观察。 截图见 [1-2-2-initial.png](../research/poki-live/1-2-2-initial.png)、[1-2-2-retreat.png](../research/poki-live/1-2-2-retreat.png)、[1-2-2-last-spike-moved.png](../research/poki-live/1-2-2-last-spike-moved.png)、[1-2-2-exit.png](../research/poki-live/1-2-2-exit.png)、[1-2-3-initial.png](../research/poki-live/1-2-3-initial.png)。

**复刻修正**：旧稿宽刺、自动往返中刺及末刺坐标均为近似，未重建原作房间。 已替换为上述布局和机关路线。

**核验边界**：原作失败已观察；复刻错误路线、正确路线与重开已检查。触发范围、速度、物理和精确碰撞仍为复刻调校值，`ready_for_1_to_1=false`。

#### 1-2-3：退到柱外跨过追刺

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，2026-11-24 构建 `1cadebb3-d6cc-49ba-872b-a78291c7b895`。辅助录像与原文字攻略仅作逐关对照，不据此推定整包一致。

**可见布局**：出生在中间高柱顶。三柱位于390、462、534，各宽36、底面360，柱底通道到地面396仅36高；左侧有开阔处，右门在低顶凹位。 坐标按960×540截图取整，非原作碰撞数据。

**原作机关**：从中柱右边落下，首刺从498向左移，第二组随后从右侧追来；柱底无法正常跳过刺，必须退到柱外开阔处。

**实玩路线**：
1. 从中柱右侧落到下层。
2. 向左沿柱底跟随前方刺，赶在后方刺到达前离开柱区。
3. 在开阔处等后刺靠近，短向右跳后留在柱外，让刺过去，再向右进门。

**文字攻略对照（S16原文）**：往碰钉方向跳下去，等待第二个碰钉出现后，跟着碰钉移动，在没有遮挡物的情况下进行跳过碰钉

**过门证据**：原作正常按方向键与W过门，后继关或地图已观察。 截图见 [1-2-3-initial.png](../research/poki-live/1-2-3-initial.png)、[1-2-3-follow-spikes.png](../research/poki-live/1-2-3-follow-spikes.png)、[1-2-3-jump-passed.png](../research/poki-live/1-2-3-jump-passed.png)、[1-2-3-exit.png](../research/poki-live/1-2-3-exit.png)、[1-2-4-initial.png](../research/poki-live/1-2-4-initial.png)。

**复刻修正**：旧稿从左侧地面出发，三组刺和柱位近似，没有从柱顶下落、撤退和反向绕刺。 已替换为上述布局和机关路线。

**核验边界**：原作失败已观察；复刻错误路线、正确路线与重开已检查。触发范围、速度、物理和精确碰撞仍为复刻调校值，`ready_for_1_to_1=false`。

#### 1-2-4：下谷后追刺爬上阶梯

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，2026-11-24 构建 `1cadebb3-d6cc-49ba-872b-a78291c7b895`。辅助录像与原文字攻略仅作逐关对照，不据此推定整包一致。

**可见布局**：两侧地面252；五级各36高的阶梯通向432深的谷底，谷底354..606，右阶梯606..750。 坐标按960×540截图取整，非原作碰撞数据。

**原作机关**：从左侧开始的连续长刺沿下坡、谷底和右阶梯追来；直走会卡在第一上升台阶，等待会被后刺赶上。

**实玩路线**：
1. 向右下到谷底。
2. 连续跳上右侧五级阶梯，不能卡在台阶前等待。
3. 在刺波追到前进右门。

**文字攻略对照（S16原文）**：上楼梯时，后面会有碰钉跟着你，快速移动跳跃上完楼梯

**过门证据**：原作正常按方向键与W过门，后继关或地图已观察。 截图见 [1-2-4-initial.png](../research/poki-live/1-2-4-initial.png)、[1-2-4-wave-and-first-riser.png](../research/poki-live/1-2-4-wave-and-first-riser.png)、[1-2-4-wait-failure.png](../research/poki-live/1-2-4-wait-failure.png)、[1-2-4-exit.png](../research/poki-live/1-2-4-exit.png)、[1-2-5-initial.png](../research/poki-live/1-2-5-initial.png)。

**复刻修正**：旧稿只有三层谷底、五段分开触发的刺，没有原作五级阶梯和连续追刺。 已替换为上述布局和机关路线。

**核验边界**：原作失败已观察；复刻错误路线、正确路线与重开已检查。触发范围、速度、物理和精确碰撞仍为复刻调校值，`ready_for_1_to_1=false`。

#### 1-2-5：回凹槽避刺再冲左门

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，2026-11-24 构建 `1cadebb3-d6cc-49ba-872b-a78291c7b895`。辅助录像与原文字攻略仅作逐关对照，不据此推定整包一致。

**可见布局**：主通道288..324仅36高，左门在较高凹位；右侧894..930有36宽、地面360的下凹避险槽。 坐标按960×540截图取整，非原作碰撞数据。

**原作机关**：靠左推进后短刺带向右扫过，低顶阻止直接跳过；回头躲进右侧凹槽，等它经过后出槽向左跑，随后另有刺波从右向左追来。

**实玩路线**：
1. 向左触发短刺带，立刻反向回右侧。
2. 落入凹槽，等第一条刺带从头顶经过。
3. 向左跳出凹槽并持续跑到左门，赶在第二条追刺填满通道前过门。

**文字攻略对照（S16原文）**：看见碰钉后，停止向前，快速往回走到初始地，等待碰钉移动完之后，再快速移动（后面也会有碰钉跟着）

**过门证据**：原作正常按方向键与W过门，后继关或地图已观察。 截图见 [1-2-5-initial.png](../research/poki-live/1-2-5-initial.png)、[1-2-5-moving-spike.png](../research/poki-live/1-2-5-moving-spike.png)、[1-2-5-refuge.png](../research/poki-live/1-2-5-refuge.png)、[1-2-5-exit.png](../research/poki-live/1-2-5-exit.png)、[door2-complete-map.png](../research/poki-live/door2-complete-map.png)。

**复刻修正**：旧稿是单层平地、四段隐藏刺和连续左跳，缺少低顶、凹槽、反向避险及两个不同刺波。 已替换为上述布局和机关路线。

**核验边界**：原作失败本轮未专门验证；复刻错误路线、正确路线与重开已检查。触发范围、速度、物理和精确碰撞仍为复刻调校值，`ready_for_1_to_1=false`。

#### 1-3-1：退过窄坑让柱子过去

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，2026-11-24构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。辅助录像与攻略仅作逐关对照。

**可见布局**：开局仅有462..498的36宽窄坑。柱初始埋在570处，出现后顶面约288、宽36；右門714。 坐标按960×540截图取整，非碰撞数据。

**原作机关**：越坑后走近右侧，柱子从地面出现，再往坑的方向移动并沉下。停在坑右边等待会被柱子赶回坑内。

**实玩路线**：
1. 从坑左侧跳到右侧，触发柱子。
2. 退回坑边并向左跳过坑，留在左侧等柱子沉下。
3. 再次向右跨坑，走进右门。

**文字攻略对照（S16原文）**：跳过陷阱后，往前移动两步，等到高柱出来后，往回跳过陷阱，再次跳过陷阱

**过门及失败证据**：原作以方向键与W正常操作，错误路线、过门和后继关/地图均已观察。[1-3-1-initial.png](../research/poki-live/1-3-1-initial.png)、[1-3-1-column-emerged.png](../research/poki-live/1-3-1-column-emerged.png)、[1-3-1-wait-failure.png](../research/poki-live/1-3-1-wait-failure.png)、[1-3-1-retreated.png](../research/poki-live/1-3-1-retreated.png)、[1-3-1-column-down.png](../research/poki-live/1-3-1-column-down.png)、[1-3-1-exit.png](../research/poki-live/1-3-1-exit.png)、[1-3-2-initial.png](../research/poki-live/1-3-2-initial.png)。

**复刻修正**：旧稿初始就摆放致死柱，坑宽80、地面450，并用柱右移代替埋柱的出现、左扫和沉下。 当前按上述机关和路线重建。

**核验边界**：复刻错误路线、正确路线、载人、等待和重开已检查；原作精确物理、轨迹及触发窗口未标定，`ready_for_1_to_1=false`。

#### 1-3-2：跑赢后柱跨过新坑

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，2026-11-24构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。辅助录像与攻略仅作逐关对照。

**可见布局**：开局平地，后来门前570..642开72宽坑；462附近出现36宽、约36高的柱。 坐标按960×540截图取整，非碰撞数据。

**原作机关**：靠近后柱从身后升起并向右追来，门前另开坑。停在坑前会被追柱赶入坑；正确方向是持续向右。

**实玩路线**：
1. 持续向右前进，越过追柱最初的位置。
2. 赶在柱子到达前从新坑左沿起跳。
3. 落到坑右侧，再走进右门。

**文字攻略对照（S16原文）**：快速移动前进

**过门及失败证据**：原作以方向键与W正常操作，错误路线、过门和后继关/地图均已观察。[1-3-2-initial.png](../research/poki-live/1-3-2-initial.png)、[1-3-2-column-and-pit.png](../research/poki-live/1-3-2-column-and-pit.png)、[1-3-2-wait-failure.png](../research/poki-live/1-3-2-wait-failure.png)、[1-3-2-pit-crossed.png](../research/poki-live/1-3-2-pit-crossed.png)、[1-3-2-exit-transition.png](../research/poki-live/1-3-2-exit-transition.png)、[1-3-3-initial.png](../research/poki-live/1-3-3-initial.png)。

**复刻修正**：旧稿只有一段塌落地板，没有从身后出现并前进的柱，也没有原作72宽坑。 当前按上述机关和路线重建。

**核验边界**：复刻错误路线、正确路线、载人、等待和重开已检查；原作精确物理、轨迹及触发窗口未标定，`ready_for_1_to_1=false`。

#### 1-3-3：越过扫柱再借柱跨坑

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，2026-11-24构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。辅助录像与攻略仅作逐关对照。

**可见布局**：左沿174..210为窄坑，门前642..714为72宽坑。一根36宽柱从210出发，停在606处，柱顶324。 坐标按960×540截图取整，非碰撞数据。

**原作机关**：出生附近的柱突然升起并横扫到右坑边；原地走会被赶回左坑。柱子停下后可站立，作为跨过末坑的起跳台。

**实玩路线**：
1. 从出生点立刻向右跳，让扫柱从下方经过。
2. 跟进到末坑前，跳上已停止的柱。
3. 再从柱顶向右跳过72宽坑，落地进门。

**文字攻略对照（S16原文）**：跳过高柱后，快速跳动移过

**过门及失败证据**：原作以方向键与W正常操作，错误路线、过门和后继关/地图均已观察。[1-3-3-initial.png](../research/poki-live/1-3-3-initial.png)、[1-3-3-left-pit-failure.png](../research/poki-live/1-3-3-left-pit-failure.png)、[1-3-3-sweep-cleared.png](../research/poki-live/1-3-3-sweep-cleared.png)、[1-3-3-standing-on-column.png](../research/poki-live/1-3-3-standing-on-column.png)、[1-3-3-exit.png](../research/poki-live/1-3-3-exit.png)、[1-3-4-initial.png](../research/poki-live/1-3-4-initial.png)。

**复刻修正**：旧稿把单根横扫柱拆成多个升降平台和一个门前塌落地板，缺少左侧坠落陷阱与借柱二次起跳。 当前按上述机关和路线重建。

**核验边界**：复刻错误路线、正确路线、载人、等待和重开已检查；原作精确物理、轨迹及触发窗口未标定，`ready_for_1_to_1=false`。

#### 1-3-4：跳回移动柱上再换乘门台

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，2026-11-24构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。辅助录像与攻略仅作逐关对照。

**可见布局**：出生地174..354、顶面432；埋柱210处，露出后宽72、顶面396。右门台起初714处，之后伸到642，顶面360。 坐标按960×540截图取整，非碰撞数据。

**原作机关**：靠近坑边后，身后短柱升起并向右移动，起点地板消失。向左跳回柱顶，柱会携带玩家渡过大坑；快到右台时必须跳离柱子。

**实玩路线**：
1. 走到起点平台右边，触发身后短柱。
2. 短向左跳回柱上，停止方向输入并随柱向右移动。
3. 在柱进入门台下方之前向右跳，落在门台后进门。

**文字攻略对照（S16原文）**：快到陷阱时跳到高柱上站着，快到平台时就跳上去

**过门及失败证据**：原作以方向键与W正常操作，错误路线、过门和后继关/地图均已观察。[1-3-4-initial.png](../research/poki-live/1-3-4-initial.png)、[1-3-4-wait-failure.png](../research/poki-live/1-3-4-wait-failure.png)、[1-3-4-boarded.png](../research/poki-live/1-3-4-boarded.png)、[1-3-4-riding.png](../research/poki-live/1-3-4-riding.png)、[1-3-4-exit-approach.png](../research/poki-live/1-3-4-exit-approach.png)、[1-3-4-exit.png](../research/poki-live/1-3-4-exit.png)、[1-3-5-initial.png](../research/poki-live/1-3-5-initial.png)。

**复刻修正**：旧稿用独立升降柱和接板连续三跳，缺少跳回身后载人柱、起点消失和右台左伸。 当前按上述机关和路线重建。

**核验边界**：复刻错误路线、正确路线、载人、等待和重开已检查；原作精确物理、轨迹及触发窗口未标定，`ready_for_1_to_1=false`。

#### 1-3-5：停在窄地等挡柱沉下

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，2026-11-24构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。辅助录像与攻略仅作逐关对照。

**可见布局**：从右侧834起跑，左门66；210..282是72宽坑。左坑沿174..210的柱升到288，右墙最后停在318，留下282..318的36宽落脚地。 坐标按960×540截图取整，非碰撞数据。

**原作机关**：向左推进时身后整面墙向左压缩房间，坑左柱同时升起挡路。先在坑右窄地停住，待柱沉下后再靠近坑沿向左跳。

**实玩路线**：
1. 快速向左到坑右侧的窄地，避免直接走进坑。
2. 停止移动，等挡柱沉下；墙会停在身后并留下落脚地。
3. 靠近坑沿向左跳，落到左平台后进门，完成整道门。

**文字攻略对照（S16原文）**：快速移动到陷阱前面站着不动，高柱下去后，跳过陷阱（后面会有钉子）

网页本轮可见推进物是整面墙；没有依据攻略文字的“钉子”另加未观察到的刺波。

**过门及失败证据**：原作以方向键与W正常操作，错误路线、过门和后继关/地图均已观察。[1-3-5-initial.png](../research/poki-live/1-3-5-initial.png)、[1-3-5-raised-column-and-fall.png](../research/poki-live/1-3-5-raised-column-and-fall.png)、[1-3-5-rear-wall-moving.png](../research/poki-live/1-3-5-rear-wall-moving.png)、[1-3-5-refuge.png](../research/poki-live/1-3-5-refuge.png)、[1-3-5-column-down.png](../research/poki-live/1-3-5-column-down.png)、[1-3-5-final-pit-crossed.png](../research/poki-live/1-3-5-final-pit-crossed.png)、[1-3-5-exit.png](../research/poki-live/1-3-5-exit.png)、[door3-complete-map.png](../research/poki-live/door3-complete-map.png)。

**复刻修正**：旧稿为六段塌落地面和一个100宽坑，缺少升沉挡柱、压来的右墙与窄地等待。 当前按上述机关和路线重建。

**核验边界**：复刻错误路线、正确路线、载人、等待和重开已检查；原作精确物理、轨迹及触发窗口未标定，`ready_for_1_to_1=false`。

#### 1-4-1：坑里圆点诱人回头

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：无外墙，整宽平台顶288、厚108；圆点中心300..660每36一颗，中心高度270。

**原作机关**：接近倒数第二颗时606..642开窄坑，最后一颗移回坑上方，坑内再出现三颗圆点，形成竖列。

**实玩路线**：
1. 在坑前向右跳，落到右平台。
2. 不回头收集坑上和坑内剩余圆点，直接进右门。

**原作失败、过门及后继关证据**：[截图0](../research/poki-live/1-4-1-audit-00.png)、[截图1](../research/poki-live/1-4-1-audit-01.png)、[截图2](../research/poki-live/1-4-1-audit-02.png)、[截图3](../research/poki-live/1-4-1-audit-03.png)、[截图4](../research/poki-live/1-4-1-audit-04.png)、[截图5](../research/poki-live/1-4-1-audit-05.png)、[截图6](../research/poki-live/1-4-1-audit-06.png)。

**旧稿修正**：旧稿把可收集圆点替成两个致死锯齿和一块塌落地面。

**核验边界**：复刻浏览器路线与错误分支已检查，原作物理与触发窗口未标定，`ready_for_1_to_1=false`。

#### 1-4-2：最后两颗承重圆点消失

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：平台0..282与606..960，顶252、厚108；九个圆点中心300..588，高234，圆点上的角色比平台上高约28。

**原作机关**：圆点排可承重，直接走会被第一颗侧面挡住；最后两颗在接近时消失，普通持续走会落坑。

**实玩路线**：
1. 从左平台起跳到圆点排，沿前七颗走。
2. 在末两颗消失前提前跳，落到右平台进门。

**原作失败、过门及后继关证据**：[截图0](../research/poki-live/1-4-2-audit-00.png)、[截图1](../research/poki-live/1-4-2-audit-01.png)、[截图2](../research/poki-live/1-4-2-audit-02.png)、[截图3](../research/poki-live/1-4-2-audit-03.png)、[截图4](../research/poki-live/1-4-2-audit-04.png)、[截图5](../research/poki-live/1-4-2-audit-05.png)、[截图6](../research/poki-live/1-4-2-audit-06.png)。

**旧稿修正**：旧稿仅有四块80宽圆台和一个无依据的门前锯齿。

**核验边界**：复刻浏览器路线与错误分支已检查，原作物理与触发窗口未标定，`ready_for_1_to_1=false`。

#### 1-4-3：高处圆点让中段整块掉落

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：整宽平台顶252、厚108；十一颗圆点中516这一颗抬到198，其余中心高度234。

**原作机关**：跳起来碰高处那颗，中段210..750整块地板会下沉并掉出画面；沿地面跑不会碰它。

**实玩路线**：
1. 沿地面持续向右，收集低处圆点。
2. 留下高处圆点，直接进门。

**原作失败、过门及后继关证据**：[截图0](../research/poki-live/1-4-3-audit-00.png)、[截图1](../research/poki-live/1-4-3-audit-01.png)、[截图2](../research/poki-live/1-4-3-audit-02.png)、[截图3](../research/poki-live/1-4-3-audit-03.png)、[截图4](../research/poki-live/1-4-3-audit-04.png)、[截图5](../research/poki-live/1-4-3-audit-05.png)、[截图6](../research/poki-live/1-4-3-audit-06.png)。

**旧稿修正**：旧稿拆成六块逐个坍塌的圆台，缺少高点诱饵和整段地板掉落。

**核验边界**：复刻浏览器路线与错误分支已检查，原作物理与触发窗口未标定，`ready_for_1_to_1=false`。

#### 1-4-4：最后一颗圆点向右逃开

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：左平台0..354，右平台606..960，顶252；三颗圆点中心408、480、552，高234。

**原作机关**：三颗圆点提供窄落脚位置，接触后圆点不可见但支持仍在。最后一颗在接近时移到588，同样长度的第三跳会落空。

**实玩路线**：
1. 跳到第一、第二颗的窄落脚位置。
2. 从第二处右沿跳得更远，经过移到588的最后一颗或直接落右台。
3. 走进右门。

**原作失败、过门及后继关证据**：[截图0](../research/poki-live/1-4-4-audit-00.png)、[截图1](../research/poki-live/1-4-4-audit-01.png)、[截图2](../research/poki-live/1-4-4-audit-02.png)、[截图3](../research/poki-live/1-4-4-audit-03.png)、[截图4](../research/poki-live/1-4-4-audit-04.png)、[截图5](../research/poki-live/1-4-4-audit-05.png)、[截图6](../research/poki-live/1-4-4-audit-06.png)、[截图7](../research/poki-live/1-4-4-audit-07.png)。

**旧稿修正**：旧稿为三块160宽连续坍塌圆台，没有稀疏落脚和末点右移。

**核验边界**：复刻浏览器路线与错误分支已检查，原作物理与触发窗口未标定，`ready_for_1_to_1=false`。

#### 1-4-5：圆点追着玩家翻过阶梯

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：整宽地面顶324。阶梯从138、318、498起，各三级，宽36，顶面288/252/216；末组从678起，共五级，顶面288/252/216/180/144。门894，顶288。

**原作机关**：初始六颗圆点接触死亡；三颗中心156/336/516，高198，三颗48/444/660，高306。推进第三组后圆点整体向右移动并变快，后方出现中心高度90..306、每36一颗的七点竖列。

**实玩路线**：
1. 逐级跳过阶梯，避开空中圆点。第二组右侧的地面点需要从高台跳过后在空隙落地。
2. 末组第二级台阶低于高处圆点，可暂等前方圆点经过，再跳上更高的台阶；不能一直等，竖列会追来。
3. 在最高级上观察圆点间隔，向右落到门底；落地后角色进入门，随后返回地图并选中第五门。

**原作过门与失败证据**：[截图0](../research/poki-live/1-4-5-native-door-entry.png)、[截图1](../research/poki-live/1-4-5-completed-map.png)、[截图2](../research/poki-live/1-4-5-failed-descent.png)、[截图3](../research/poki-live/1-4-5-replica.png)、[截图4](../research/poki-live/1-5-1-original-spawn.png)；[连续成功画面](../research/poki-live/1-4-5-success-recording/frames.json)。

**修正与边界**：删除旧宽台近似，恢复四组36格阶梯与致死圆点波。复刻路线、错误分支与可见浏览器过门通过。运动参数、触发中心与玩家物理仍是重建值，`ready_for_1_to_1=false`。

#### 1-5-1：按右掉下柱顶，按左进门

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：左右墙30/930，顶36；高柱390..570，顶252；人物394/223，门534/216，宽高36。

**原作机关**：左右输入反转。出生与门同在柱顶；按右向左走会从柱边掉落，按左向右走即可过门。

**实玩路线**：
1. 按左向柱顶右门走，无需增加跳台或跨坑。

**原作过门、失败与复刻浏览器证据**：[截图1](../research/poki-live/1-5-1-replica-native-exit.png)、[截图2](../research/poki-live/1-5-1-failed-right.png)、[截图3](../research/poki-live/1-5-1-door-entry.png)、[截图4](../research/poki-live/1-5-1-next-stage.png)、[截图5](../research/poki-live/1-5-1-replica-start.png)、[截图6](../research/poki-live/1-5-1-replica-end.png)。

**修正与边界**：旧稿从低地出发并跨额外坑、跳到柱顶，改变了短路上的操作误判。 当前复刻错误分支、重开与可见浏览器过门通过；参数仍是重建值，`ready_for_1_to_1=false`。

#### 1-5-2：反向跨刺，第一组向人滑来

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：顶72；浮起的长地面102..858，顶324；人物834/295，左门102/288。四组36宽、12高地刺从246、390、534、678起。

**原作机关**：按右向左走。靠近右侧第一组地刺时，它向右挪36至714..750，迎着人物；其余三组保持原位。

**实玩路线**：
1. 从右侧接近，跳过向人挪来的第一组刺。
2. 继续按右向左，在各组刺前重新起跳；到左门过门。

**原作过门、失败与复刻浏览器证据**：[截图1](../research/poki-live/1-5-2-original-spawn.png)、[截图2](../research/poki-live/1-5-2-failed-first-spike.png)、[截图3](../research/poki-live/1-5-2-first-spike-flight.png)、[截图4](../research/poki-live/1-5-2-last-spike-cleared.png)、[截图5](../research/poki-live/1-5-2-next-stage.png)、[截图6](../research/poki-live/1-5-2-replica-start.png)、[截图7](../research/poki-live/1-5-2-replica-end.png)。

**修正与边界**：旧稿为整宽地面和四个52宽大刺，没有第一组向人滑动。 当前复刻错误分支、重开与可见浏览器过门通过；参数仍是重建值，`ready_for_1_to_1=false`。

#### 1-5-3：跳跃键让地刺升起，门前还有一组

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：顶144；长台102..858，顶288；人物114/259，右门822/252。初始三刺282、462、642，门前786另藏一组，各宽36高12。

**原作机关**：按左向右走。跳跃键控制整组地刺快速向上往返，人物保持在地面；长按不会使地刺永久悬空。推进到第三刺附近，门前第四刺出现，并共用整组位移。

**实玩路线**：
1. 接近每组刺前触发跳跃键，在地刺上移时从下面走过去。
2. 站在两刺之间等整组落回，再重新触发；门前出现的第四组也要抬起后通过。
3. 进入右门。只抬起初始三组后直接跑向门会撞到新增刺。

**原作过门、失败与复刻浏览器证据**：[截图1](../research/poki-live/1-5-3-original-spawn.png)、[截图2](../research/poki-live/1-5-3-spikes-lifted.png)、[截图3](../research/poki-live/1-5-3-spikes-returned.png)、[截图4](../research/poki-live/1-5-3-failed-ordinary-walk.png)、[截图5](../research/poki-live/1-5-3-failed-late-spike.png)、[截图6](../research/poki-live/1-5-3-next-stage.png)、[截图7](../research/poki-live/1-5-3-replica-start.png)、[截图8](../research/poki-live/1-5-3-replica-end.png)。

**修正与边界**：旧稿把人物跳跃与三组隐藏刺代替了控刺往返，缺少门前新增刺。 当前复刻错误分支、重开与可见浏览器过门通过；参数仍是重建值，`ready_for_1_to_1=false`。

#### 1-5-4：先竖直冲顶，再下降跨刺

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：墙30/930，主顶36，出生处30..210的低顶324；地面360，末坑678..786。地刺282、534；顶刺282..354、480..516、588..624。人物42/331，门858/324。

**原作机关**：本关恢复正常左右控制；人物迅速竖直上冲，撞到顶面后下降。边上冲边向右跑会撞到顶刺，不能沿用之前的普通跳跃或反向输入。

**实玩路线**：
1. 到第一组地刺前、顶刺左侧间隙竖直跳起；下降到顶刺下方再向右走，跨过地刺。
2. 在第二组地刺左边、顶刺右边的窄隙再次竖直跳起；下降时向右跨刺。
3. 在末坑左边直接向右跳，利用上冲和下降的全程横移跨过宽坑，到右门。

**原作过门、失败与复刻浏览器证据**：[截图1](../research/poki-live/1-5-4-original-spawn.png)、[截图2](../research/poki-live/1-5-4-failed-ceiling.png)、[截图3](../research/poki-live/1-5-4-first-spike-cleared.png)、[截图4](../research/poki-live/1-5-4-second-spike-cleared.png)、[截图5](../research/poki-live/1-5-4-pit-cleared.png)、[截图6](../research/poki-live/1-5-4-next-stage.png)、[截图7](../research/poki-live/1-5-4-replica-start.png)、[截图8](../research/poki-live/1-5-4-replica-end.png)。

**修正与边界**：旧稿保持反向控制，用普通跳跃、错误顶刺范围和大地刺近似，遗漏出生低顶与下降横移。 当前复刻错误分支、重开与可见浏览器过门通过；参数仍是重建值，`ready_for_1_to_1=false`。

#### 1-5-5：前三段换向，最后仍按右

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：墙30/930，顶36，地面顶180。五台为30..246、282..390、426..534、570..678、714..930，四缝各36；人物66/151，门858/144。

**原作机关**：开始按左向右走。第一、二、三段跨越后，横向输入依次变回正常、反向、正常，继续用旧键会倒退落坑。偏移起跳实验显示变化可发生在空中；原地起跳没有观察到同样变化。第四条缝之后不会再反转：左键会退回坑，右键继续到门。

**实玩路线**：
1. 四条缝依次使用左、右、左、右键配合跳跃。
2. 跨缝后及时释放旧方向键再使用下一段方向；最后一台保持按右到门，不能按规律再换成左。

**原作过门、失败与复刻浏览器证据**：[截图1](../research/poki-live/1-5-5-original-spawn.png)、[截图2](../research/poki-live/1-5-5-failed-old-direction.png)、[截图3](../research/poki-live/1-5-5-failed-extra-last-reversal.png)、[截图4](../research/poki-live/1-5-5-final-left-probe.png)、[截图5](../research/poki-live/1-5-5-final-right-probe.png)、[截图6](../research/poki-live/1-5-5-completed-map.png)、[截图7](../research/poki-live/1-5-5-replica-start.png)、[截图8](../research/poki-live/1-5-5-replica-end.png)。

**修正与边界**：旧稿仅四台、全程固定反向控制，缺少三次方向变化；首次重建又误加第四次反转，已被最终平台左右输入实测否定。 当前复刻错误分支、重开与可见浏览器过门通过；参数仍是重建值，`ready_for_1_to_1=false`。

#### 1-6-1：走上薄舌后向右载人

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：{"walls": [66, 894], "ceiling": 144, "floor": 360, "left_floor": [66, 174], "right_floor": [786, 894], "initial_bridge": [174, 360, 108, 36]}。

**原作机关**：初始左台伸出108宽薄舌。走上去后薄舌右移、携带玩家，松开方向键仍移动；最终左边缘到750，与右台接合。

**实玩解法**：站在薄舌较靠中部的位置随它右移，接近右台后向右进门。

**失败观察**：第一轮将人物移到薄舌前端后长等，出现PRESS ANY KEY；失败的具体承载边界仍待进一步分辨。旧文字攻略的前后块掉落还未由这次连续画面独立确认。

**证据**：[画面或记录1](../research/poki-live/sixth-door-raw/poki6-1-first-probe.json)、[画面或记录2](../research/poki-live/sixth-door-raw/poki6-1-second-probe.json)、[画面或记录3](../research/poki-live/sixth-door-raw/poki6-1-ride-trace.json)、[画面或记录4](../research/poki-live/sixth-door-raw/poki6-1-arrived.png)、[画面或记录5](../research/poki-live/sixth-door-raw/poki6-1-end-trace.json)、[画面或记录6](../research/poki-live/sixth-door-raw/poki6-2-actual-spawn.png)、[画面或记录7](../research/poki-live/1-6-1-replica-start.png)、[画面或记录8](../research/poki-live/1-6-1-replica-end.png)、[画面或记录9](../research/poki-live/1-6-1-replica-native-carried.png)、[画面或记录10](../research/poki-live/1-6-1-replica-native-door.png)。

**修订与边界**：旧稿是自动往返的普通平台；实际需要先走上薄舌，松键后继续载人直到右台。 五关复刻可见浏览器、全量路线与反例通过；参数尚未标定，`ready_for_1_to_1=false`。

#### 1-6-2：先向左载人，折返时向左跳

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：{"walls": [66, 894], "ceiling": 144, "floor": 360, "left_floor": [66, 174], "bridges_x": [246, 426, 606, 786], "bridge_size": [108, 36]}。

**原作机关**：出生后静置不移动。开始方向操作后整组薄台先向左运动并载人，随后折返向右；折返阶段薄台逐渐变窄。连续画面中间隙随整列位移周期变化。

**实玩解法**：初期沿台向左走少许后停住，乘台到左侧折返点；向右折返时向左跳到前台，走到其左沿再次向左跳，进入左门。

**失败观察**：跟随左移阶段提前跳会掉进缝里；一直被动乘坐，在折返、变窄及回到右侧后掉落。

**证据**：[画面或记录1](../research/poki-live/sixth-door-raw/poki6-2-oscillation.json)、[画面或记录2](../research/poki-live/sixth-door-raw/poki6-2-motion.json)、[画面或记录3](../research/poki-live/sixth-door-raw/poki6-2-safe-first.json)、[画面或记录4](../research/poki-live/sixth-door-raw/poki6-2-passive-full.json)、[画面或记录5](../research/poki-live/sixth-door-raw/poki6-2-complete-route.json)、[画面或记录6](../research/poki-live/sixth-door-raw/poki6-3-spawn-check.png)、[画面或记录7](../research/poki-live/1-6-2-replica-start.png)、[画面或记录8](../research/poki-live/1-6-2-replica-end.png)。

**修订与边界**：旧稿用上下升降台代替了整列向左载人、折返向右与逐渐缩窄。 五关复刻可见浏览器、全量路线与反例通过；参数尚未标定，`ready_for_1_to_1=false`。

#### 1-6-3：两侧轮流叠台，末层立即离开

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：{"walls": [174, 786], "ceiling": 144, "floor": 252, "left_floor": [174, 354], "right_floor": [606, 786], "base_bridge": [426, 432, 108, 36], "stack_tops": [396, 360, 324, 288, 252]}。

**原作机关**：跳落中间低台后，新薄台从右、左、右、左、右轮流横移进来，叠高五层，每层36。新台侧面会把人物挤下去；最高层到252后整个叠台下沉。

**实玩解法**：落到低台后在每块薄台接近时跳上新层，保持在台上；最后一次跳向右侧落脚，随后立即向右再跳，进入右门。

**失败观察**：不跳被新台挤落；起跳早于新台到脚下会落回旧层；上到最高层后继续等待，塔下沉后无法跳到门台。

**证据**：[画面或记录1](../research/poki-live/sixth-door-raw/poki6-3-first-route.json)、[画面或记录2](../research/poki-live/sixth-door-raw/poki6-3-stack-arrival-route.json)、[画面或记录3](../research/poki-live/sixth-door-raw/poki6-3-stack-verified-route.json)、[画面或记录4](../research/poki-live/sixth-door-raw/poki6-3-controller-route.json)、[画面或记录5](../research/poki-live/sixth-door-raw/poki6-3-controller-035.png)、[画面或记录6](../research/poki-live/sixth-door-raw/poki6-4-actual-spawn.png)、[画面或记录7](../research/poki-live/1-6-3-replica-start.png)、[画面或记录8](../research/poki-live/1-6-3-replica-end.png)。

**修订与边界**：旧稿只有升降台与固定小台，漏掉左右轮流横移叠台、侧面挤落与末层整塔下沉。 五关复刻可见浏览器、全量路线与反例通过；参数尚未标定，`ready_for_1_to_1=false`。

#### 1-6-4：窄台依次重现，后方台再消失

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：{"walls": [102, 858], "ceiling": 36, "floor": 252, "left_floor": [102, 282], "right_floor": [678, 858], "bridges_x": [318, 390, 462, 534, 606], "bridge_size": [36, 36]}。

**原作机关**：开始操作后五块窄台消失，然后从左向右依次重现，后方用过的台还会消失。台的重现有宽度变化。当前过门路线中在第四台及末台分别停留，末台保持可见。

**实玩解法**：等第一块台出现再起跳；每到一块台就等待下一块重现，跨过五块台后跳到右门台。

**失败观察**：在台仍未重现时直接跨越没有落脚点。早期跨台失败还受到浏览器长帧停顿影响，不能将所有失败归于机关。

**版本对照**：旧文字攻略称末台会第二次消失；本次在第四台长等及在末台落脚、停留后直接到门，没有观察到该第二次消失，不据文字攻略添加机关。

**证据**：[画面或记录1](../research/poki-live/sixth-door-raw/poki6-4-actual-spawn.png)、[画面或记录2](../research/poki-live/sixth-door-raw/poki6-4-disappearance.json)、[画面或记录3](../research/poki-live/sixth-door-raw/poki6-4-after-timeout.png)、[画面或记录4](../research/poki-live/sixth-door-raw/poki6-4-last-edge-probe.json)、[画面或记录5](../research/poki-live/sixth-door-raw/poki6-4-last-land-observed.json)、[画面或记录6](../research/poki-live/sixth-door-raw/poki6-4-door-route.json)、[画面或记录7](../research/poki-live/sixth-door-raw/poki6-5-actual-spawn.png)、[画面或记录8](../research/poki-live/1-6-4-replica-start.png)、[画面或记录9](../research/poki-live/1-6-4-replica-end.png)。

**修订与边界**：旧稿只有三块宽台上下微移；实际五块窄台先消失、再依次重现，身后台再消失。 五关复刻可见浏览器、全量路线与反例通过；参数尚未标定，`ready_for_1_to_1=false`。

#### 1-6-5：阶梯下沉，留在升台上跳到门

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：{"walls": [102, 858], "ceiling": 36, "spawn_floor": 432, "left_floor": [102, 282], "stairs": [[282, 396], [354, 360], [426, 324], [498, 288], [570, 252], [642, 216], [714, 180]], "step_width": 72, "exit_floor": [786, 144]}。

**原作机关**：逐级上跳时已经过的阶梯下沉。642..714的倒数第二台向上升至144，714..786的末台下沉；按常规继续跳到末台会掉下去。

**实玩解法**：依次跳到642..714平台后停止横移，等平台升至门台高度144；从平台右侧向右跳，跳过已下沉的末台，进入门。

**失败观察**：未停在上升台上，继续按阶梯节奏跳向714..786会下坠；已保存原作失败连续画面。

**证据**：[画面或记录1](../research/poki-live/sixth-door-raw/poki6-5-actual-spawn.png)、[画面或记录2](../research/poki-live/sixth-door-raw/poki6-5-controller-route.json)、[画面或记录3](../research/poki-live/sixth-door-raw/poki6-5-controller-026.png)、[画面或记录4](../research/poki-live/sixth-door-raw/poki6-5-controller-030.png)、[画面或记录5](../research/poki-live/sixth-door-raw/poki6-completed-map-check.png)、[画面或记录6](../research/poki-live/1-6-5-replica-start.png)、[画面或记录7](../research/poki-live/1-6-5-replica-end.png)。

**修订与边界**：旧稿是普通六级固定阶梯；实际倒数第二台升至门高，末台下沉，常规续跳失败。 五关复刻可见浏览器、全量路线与反例通过；参数尚未标定，`ready_for_1_to_1=false`。

#### 1-7-1：弹簧后冒刺，最后一块弹簧要跳过

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：{"walls": [30, 930], "ceiling": 36, "floor": 432, "upper_cavity": [30, 354], "upper_floor": [66, 216, 864, 36], "springs": [[138, 216, 36], [246, 432, 36], [462, 432, 36], [678, 432, 36]], "revealed_floor_spikes": [[282, 420, 72, 12], [498, 420, 72, 12]], "revealed_ceiling_spikes": [678, 252, 108, 12]}。

**原作机关**：向左经过上层弹簧后，上层左侧冒刺；下层前两块弹簧弹起时，前方地刺出现。第三块下层弹簧上方出现顶刺，照前两块的方式直接跑过去会被顶刺杀死。

**实玩解法**：向左下到地面，向右踩前两块弹簧跨刺；到第三块前普通起跳，越过弹簧后进门。

**失败观察**：第二次下层弹起后停止横移会落在新刺上；连续向右跑过三块弹簧会撞顶刺。

**证据**：[记录1](../research/poki-live/seventh-door-raw/poki7-1-current.png)、[记录2](../research/poki-live/seventh-door-raw/poki7-1-stop-on-spikes.png)、[记录3](../research/poki-live/seventh-door-raw/poki7-2-spawn.png)、[记录4](../research/poki-live/seventh-door-raw/poki7-1-run-23.png)、[记录5](../research/poki-live/seventh-door-raw/poki7-1-skip-last-2.png)、[记录6](../research/poki-live/seventh-door-raw/poki7-1-after-solution.png)、[记录7](../research/poki-live/seventh-door-raw/poki7-2-actual-spawn.png)、[记录8](../research/poki-live/1-7-1-replica-start.png)、[记录9](../research/poki-live/1-7-1-replica-end.png)、[记录10](../research/poki-live/1-7-1-replica-native-before-last.png)、[记录11](../research/poki-live/1-7-1-replica-native-door.png)。

**重建与边界**：旧稿只有宽弹板跨坑，漏掉两层出生区、踩弹簧后冒刺与末弹簧顶刺陷阱。 五关可见浏览器、原生键盘抽查和九条失败路线通过；参数未完成标定，`ready_for_1_to_1=false`。

#### 1-7-2：第一槽救人，第二槽空，第三槽要弹回

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：{"walls": [30, 930], "ceiling": 72, "floor": 324, "pits_x": [246, 426, 606], "pit_width": 36, "initial_spikes": [[282, 72], [462, 72], [642, 72]], "saving_springs": [[246, 396, 36], [606, 396, 36]], "new_raised_spring": [570, 288, 36]}。

**原作机关**：第一槽出现弹簧托起玩家。第二槽没有救命弹簧，接近时槽后地刺消失。第三槽也有弹簧，但右侧刺变宽，左侧另升起一块弹簧；从槽直接向右弹会落刺。

**实玩解法**：第一槽直接落下随弹簧向右；普通跳过第二槽。落入第三槽后，在弹起高处向左回落到新升起弹簧；压到它之前开始向右，借更高位置越刺进门。

**失败观察**：套用第一槽经验直接跑过第二槽会摔死；第三槽直接向右会落刺。左返后加速过晚也会落到末刺。

**证据**：[记录1](../research/poki-live/seventh-door-raw/poki7-2-actual-spawn.png)、[记录2](../research/poki-live/seventh-door-raw/poki7-2-blind-result.png)、[记录3](../research/poki-live/seventh-door-raw/poki7-2-after-third.png)、[记录4](../research/poki-live/seventh-door-raw/poki7-2-controller-1795516472541.json)、[记录5](../research/poki-live/seventh-door-raw/poki7-2-controller-1795516472541-19.png)、[记录6](../research/poki-live/seventh-door-raw/poki7-3-actual-spawn.png)、[记录7](../research/poki-live/1-7-2-replica-start.png)、[记录8](../research/poki-live/1-7-2-replica-end.png)。

**重建与边界**：旧稿三个槽都有普通弹板，漏掉第二槽空、第三槽扩刺和回弹到升高弹簧。 五关可见浏览器、原生键盘抽查和九条失败路线通过；参数未完成标定，`ready_for_1_to_1=false`。

#### 1-7-3：跟随移动弹簧反复落脚

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：{"walls": [30, 930], "ceiling": 72, "floor": 432, "left_floor": [30, 180, 288], "right_floor": [750, 180, 288], "spike_floor": [210, 750], "initial_spring": [246, 396, 36], "visible_spring_bar_width": 54, "bar_base_separation": {"basis": "poki-spring-separation-measurements.json", "observed_bar_final_left": 705, "observed_base_final_visible_span": [211, 230], "runtime_detach_x_480_and_base_target_194": "reconstructed, exact trigger uncalibrated"}}。

**原作机关**：落入刺坑时有弹簧接住。弹簧随进程向右移动；人物全速向右会跑过下一次落脚点。画面中基座和弹簧横线可以分离，追踪旧基座也会失去弹簧。

**实玩解法**：下到弹簧后，空中左右微调，保持跟住弹簧横线；弹簧移到右台边时随一次弹起向右登台进门。

**失败观察**：盲目持续向右会落在弹簧前方的刺上；仅跟旧基座也会掉下去。

**证据**：[记录1](../research/poki-live/seventh-door-raw/poki7-3-actual-spawn.png)、[记录2](../research/poki-live/seventh-door-raw/poki7-3-blind-14.png)、[记录3](../research/poki-live/seventh-door-raw/poki7-3-blind-result.png)、[记录4](../research/poki-live/seventh-door-raw/poki7-3-controller-1795516747536.json)、[记录5](../research/poki-live/seventh-door-raw/poki7-3-controller-1795516826578.json)、[记录6](../research/poki-live/seventh-door-raw/poki7-3-final-right-5.png)、[记录7](../research/poki-live/seventh-door-raw/poki7-3-after-exit.png)、[记录8](../research/poki-live/seventh-door-raw/poki7-4-actual-spawn.png)、[记录9](../research/poki-live/1-7-3-replica-start.png)、[记录10](../research/poki-live/1-7-3-replica-end.png)。

**重建与边界**：旧稿用三块固定踏点代替单块移动弹簧，且未实现横线继续右行、基座中途左退。 五关可见浏览器、原生键盘抽查和九条失败路线通过；参数未完成标定，`ready_for_1_to_1=false`。

#### 1-7-4：出生弹簧左退，出口突然冒弹簧顶刺

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：{"walls": [30, 930], "ceiling": 36, "spawn_floor": [66, 72, 36, 36], "column": [138, 36, 36, 180], "first_spring": [102, 396, 36], "shifted_first_spring_x": 66, "stairs": [[174, 288, 216], [390, 216, 216], [606, 144, 216]], "other_initial_springs": [[318, 288, 36], [534, 216, 36]], "hidden_final_spring": [750, 144, 36], "hidden_ceiling_spikes": [714, 36, 108, 12], "exit_floor": [822, 468, 108]}。

**原作机关**：出生点下方的第一弹簧由102退到66。下落时向左追上，弹簧压下时及时向右可上第一阶；中间两块弹簧送上第二、第三阶。最高阶初始没有弹簧，走近末端才出现750位置弹簧和714..822顶刺，盲走被弹起撞死。

**实玩解法**：下落向左追第一弹簧，压到它前及时向右，经中间弹簧上阶。第三弹簧若提前向右而落在高阶侧墙下，返回弹簧再向右跳可登高阶。716附近普通起跳跳过新冒出的末弹簧，再从右侧落到低处门台；过门实玩从右边缘往左回到门内。

**失败观察**：出生后持续向右会错过左退弹簧；追上后向右加速过晚仍无法登上第一阶。高阶末端普通走直接接触新弹簧会撞顶刺。

**证据**：[记录1](../research/poki-live/seventh-door-raw/poki7-4-actual-spawn.png)、[记录2](../research/poki-live/seventh-door-raw/poki7-4-first-outcome.png)、[记录3](../research/poki-live/seventh-door-raw/poki7-4-controller-1795517042302.json)、[记录4](../research/poki-live/seventh-door-raw/poki7-4-controller-1795517069872.json)、[记录5](../research/poki-live/seventh-door-raw/poki7-4-controller-1795517401163.json)、[记录6](../research/poki-live/seventh-door-raw/poki7-4-high-last-reveal-b.png)、[记录7](../research/poki-live/seventh-door-raw/poki7-4-end-controller-1795517610057.json)、[记录8](../research/poki-live/seventh-door-raw/poki7-4-actual-door.png)、[记录9](../research/poki-live/seventh-door-raw/poki7-5-verified-spawn.png)、[记录10](../research/poki-live/1-7-4-replica-start.png)、[记录11](../research/poki-live/1-7-4-replica-end.png)。

**重建与边界**：旧稿只有一次高跳到门，漏掉出生弹簧左退、三阶上升及最高阶新弹簧和顶刺。 五关可见浏览器、原生键盘抽查和九条失败路线通过；参数未完成标定，`ready_for_1_to_1=false`。

#### 1-7-5：四弹簧整组错位，稳定后再换落点

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：{"walls": [30, 930], "ceiling": 108, "left_floor": [30, 216, 324], "right_floor": [714, 216, 324], "initial_springs": [[282, 396, 36], [390, 396, 36], [498, 396, 36], [606, 396, 36]], "base_height": 36, "visible_spring_bar_width": 54, "observed_group_offsets_in_order": [36, 0, 36, 72]}。

**原作机关**：起步跨入大坑时四弹簧整体右挪36；往后的路线中整组又左挪、右挪、右挪。过早追下一块会落空。当前轨迹末尾四基座从初始位置各右移72，最后基座678..714接到右台。

**实玩解法**：左台212附近起跳瞄准右移后的第一弹簧。每到一块保持跟住，等整组移动稳定后利用下一次弹起向下一块移动。经过四块，末次向右落到右门台进门。

**失败观察**：从左台直接跑下去会错过右移后的第一弹簧；在位移过程中急着换落点也会掉进大坑。早期控制器还因末弹簧横线与右墙连在一起而漏识别，属于观测方法错误，保留记录。

**证据**：[记录1](../research/poki-live/seventh-door-raw/poki7-5-verified-spawn.png)、[记录2](../research/poki-live/seventh-door-raw/poki7-5-blind-0.png)、[记录3](../research/poki-live/seventh-door-raw/poki7-5-blind-1.png)、[记录4](../research/poki-live/seventh-door-raw/poki7-5-controller-1795517779742.json)、[记录5](../research/poki-live/seventh-door-raw/poki7-5-controller-1795517834444.json)、[记录6](../research/poki-live/seventh-door-raw/poki7-5-controller-1795517886484.json)、[记录7](../research/poki-live/seventh-door-raw/poki7-5-controller-1795517935137.json)、[记录8](../research/poki-live/seventh-door-raw/poki7-completed-map.png)、[记录9](../research/poki-live/1-7-5-replica-start.png)、[记录10](../research/poki-live/1-7-5-replica-end.png)。

**重建与边界**：旧稿是两块宽板接门台，漏掉四块窄弹簧整组右、左、右、右错位和稳定后换落点。 五关可见浏览器、原生键盘抽查和九条失败路线通过；参数未完成标定，`ready_for_1_to_1=false`。

#### 1-8-1：两次上层传送后回头落入刺坑窄缝

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：walls x0..30 and930..960; ceiling y72 except left x30..210 extends to216; platforms x30..210,426..570,822..930 top252; spikes at y396 across pits210..426 and570..822; pit floor is solid from396 to540, with shaft606..642 opened after second entry

**原作机关**：entry192/234 to first center platform via air spawn around438/72; entry552/234 to air spawn around690/72; a new shaft606..642 removes spikes and exposes portal624/486

**实玩解法**：Enter both upper portals. After the second air spawn steer left to x~618 and fall down the narrow shaft into624/486. It sends to the right platform. Enter door858/216.

**失败/边界**：Keeping right after second spawn falls onto spikes before reaching right platform. Overshooting shaft x606 on its left also dies.

**旧稿问题**：旧稿两次固定传送直接进门，漏掉刺坑底部新窄缝与回头落井。

**证据**：[记录1](../research/poki-live/eighth-door-raw/poki8-1-original-win.png)、[记录2](../research/poki-live/eighth-door-raw/poki8-2-settled-spawn.png)、[记录3](../research/../../only-one-door-replica/tests/1-8-1-portal-start.png)、[记录4](../research/../../only-one-door-replica/tests/1-8-1-portal-end.png)。

**当前状态**：五关可见浏览器过门、第四关原生键盘过门、四条有来源的失败路线通过；Successful first controller reached right platform but threw in its result serializer; its detailed first-to-third trace was lost. Right-platform screenshot and subsequent door-enter/next-stage images are retained. Replaying full successful trace still needed. 精确1:1和手机真机未验收，`ready_for_1_to_1=false`。

#### 1-8-2：等旧点移到中缝再用一次，避开下逃点

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：ceiling72; platforms30..138,282..462,498..678 top108 height36; wall786..822 extends to360; right alcove822..930 floor324, shelf858..960 y216..252; door858/288; right alcove is open from72 to324 with no upper columns; its floor324..360 is only36 thick

**原作机关**：first210/378 moves right after use, stops near506/378; first use -> spawn438/79 on second platform, second use ->654/79 on third; middle480/270 flees downward after approach; third695/378 moves forward to767/378 and sends870/187 onto right shelf

**实玩解法**：Fall onto first portal. Wait on second platform until moving first portal reaches middle gap, follow its movement while dropping into it again. From third platform follow last portal's +72 shift. On right shelf step left past858, fall to324 and return right to door.

**失败/边界**：Drop onto initial middle portal position: it flees downward faster than player and disappears below screen. Multiple grounded/late jump attempts cannot cross narrow gap under low ceiling.

**旧稿问题**：旧稿上下两点直接连通，漏掉第一个移动点的两次使用、中点下逃及末点前移。

**证据**：[记录1](../research/poki-live/eighth-door-raw/poki8-2-wait-controller.json)、[记录2](../research/poki-live/eighth-door-raw/poki8-2-third-controller.json)、[记录3](../research/poki-live/eighth-door-raw/poki8-2-original-win.png)、[记录4](../research/poki-live/eighth-door-raw/poki8-3-settled-spawn.png)、[记录5](../research/../../only-one-door-replica/tests/1-8-2-portal-start.png)、[记录6](../research/../../only-one-door-replica/tests/1-8-2-portal-end.png)。

**当前状态**：五关可见浏览器过门、第四关原生键盘过门、四条有来源的失败路线通过；Portal first motion speed and flee trigger/timing require fitting; wait threshold436 in observer is a successful control choice, not original game parameter. 精确1:1和手机真机未验收，`ready_for_1_to_1=false`。

#### 1-8-3：避开下层诱饵，追左移点并跨新坑

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：lower floor30..462 y396..432; step462..498 y360..396; upper ledge30..462 y324..360 retracts end to426 on approach; upper room y252..324; fatal shaft534..606; middle shaft642..750 with ledge642..678 y108..144; right alcove822..930 floor396, shelf858..960 y288..324, door858/360

**原作机关**：lower156/378 -> air spawn in fatal left shaft~562/72; upper264/306 moves left to84/306; new pit138..174 cuts upper ledge; upper portal -> spawn656/79 on middle ledge; final695/378 shifts +36 to731/378 ->872/259 on right shelf

**实玩解法**：Avoid lower portal. Run right, jump onto36-high step, release jump then jump left onto upper ledge. Follow shifted upper portal, jump late near x204 over newly opened138..174 gap, enter84/306. Step right off middle ledge and follow last portal's +36 shift. Drop off right shelf to left then enter door.

**失败/边界**：Lower portal leads to shaft without a landing. Early jump from224 lands in upper pit and triggers lower portal. Holding jump across two steps does not produce second jump.

**旧稿问题**：旧稿只从竖井送到门台，漏掉致死下点、两级跳台、左移上点及新坑。

**证据**：[记录1](../research/poki-live/eighth-door-raw/poki8-3-route-controller.json)、[记录2](../research/poki-live/eighth-door-raw/poki8-3-last-controller.json)、[记录3](../research/poki-live/eighth-door-raw/poki8-3-original-win.png)、[记录4](../research/poki-live/eighth-door-raw/poki8-4-settled.png)、[记录5](../research/../../only-one-door-replica/tests/1-8-3-portal-start.png)、[记录6](../research/../../only-one-door-replica/tests/1-8-3-portal-end.png)。

**当前状态**：五关可见浏览器过门、第四关原生键盘过门、四条有来源的失败路线通过；Upper ledge shrink and pit-open exact trigger boundaries are reconstructed from screenshots, not calibrated. 精确1:1和手机真机未验收，`ready_for_1_to_1=false`。

#### 1-8-4：传送六次地面退走，落下后跳左回去

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：initial corridor30..930 y180..252; main floor left edge retracts during portal sequence; after sixth it reaches462; final lower platform390..462 y432..468; lower portal354/414; door858/216; upper floor252..288 is36 thick; side walls stop at252 and lower void spans full screen

**原作机关**：single upper portal starts138/227, then advances by72 per use through210,282,354,426,498,570; successive air arrivals roughly43,115,187,259,331,403 at223; sixth falls onto lower pad; lower return portal sends~729/223; pixel recheck of arrival29/69/110/149/189: floor starts30/102/174/247/318, lower pad absent/31..102/102..174/174..246/247..318; final floor462 and pad390..462

**实玩解法**：Enter successive upper portals. Stop horizontal advance at sixth to fall onto lower pad. Jump left into354/414 and return to upper route, then go right to door.

**失败/边界**：Continuous right across sixth has not yet been recorded to a final death; first blind trace was stopped during sixth transit and happened to land on pad.

**旧稿问题**：旧稿只有一次传送，漏掉六次后退、上下台同步移位与左跳返回。

**证据**：[记录1](../research/poki-live/eighth-door-raw/poki8-4-blind-controller.json)、[记录2](../research/poki-live/eighth-door-raw/poki8-4-sixth-transit-current.png)、[记录3](../research/poki-live/eighth-door-raw/poki8-4-lower-return-4.png)、[记录4](../research/poki-live/eighth-door-raw/poki8-4-return-arrival.png)、[记录5](../research/poki-live/eighth-door-raw/poki8-4-original-win.png)、[记录6](../research/poki-live/eighth-door-raw/poki8-5-spawn.png)、[记录7](../research/../../only-one-door-replica/tests/1-8-4-portal-start.png)、[记录8](../research/../../only-one-door-replica/tests/1-8-4-portal-end.png)。

**当前状态**：五关可见浏览器过门、第四关原生键盘过门、四条有来源的失败路线通过；Need full uninterrupted successful trace, true continuous-right death branch, and fit lower pad position/motion across earlier portal counts.; the replica's delay0.43 for final +72 recession is fitted, not an original parameter 精确1:1和手机真机未验收，`ready_for_1_to_1=false`。

#### 1-8-5：空中窄台按右左右选点

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：ceiling36; left wall0..66 y108..396; floating blocks390..426 and750..786 y72..108; right floor894..960 top180 with door894/144

**原作机关**：initial120/342,192/414,336/414,480/414,696/414,840/414; second192 sends405/43 to first block; right480 sends403/43 back to same block; left336 sends762/43 to second block; left696 sends player into final vertical840/414 path before exit; roaming upper portal changes positions across sequence; visible full-route trace: roaming trap120->480 after start; shifts to336 on first departure; right480 use sends trap to696; second-block departure shifts it toward840; last-left use sends it left offscreen at observed~960px/s; final air arrival first visible near830/187

**实玩解法**：Select second192 from start. First block: right480, then left336. Second block: left696. Release horizontal keys during invisible transit so high spawns remain over blocks; preserve final fall around834 into840/414, after which stage finishes and map returns.

**失败/边界**：Targeted replay skips right480 and goes straight left336 from first block. It hits the roaming trap now above336 at342 and reaches PRESS ANY KEY; therefore the old constant-portal shortcut is invalid.

**旧稿问题**：旧稿只用一个点到宽台，漏掉窄方台、右左右次序、入口消失与移动诱饵死亡。

**证据**：[记录1](../research/poki-live/eighth-door-raw/poki8-5-second-controller.json)、[记录2](../research/poki-live/eighth-door-raw/poki8-5-right-controller.json)、[记录3](../research/poki-live/eighth-door-raw/poki8-5-left-controller.json)、[记录4](../research/poki-live/eighth-door-raw/poki8-5-full-controller.json)、[记录5](../research/poki-live/eighth-door-raw/poki8-5-final-portal-result.png)、[记录6](../research/poki-live/eighth-door-raw/poki8-5-final-warp-watch-final.png)、[记录7](../research/poki-live/eighth-door-raw/poki8-5-skip-right.json)、[记录8](../research/poki-live/eighth-door-raw/poki8-5-skip-right-final.png)、[记录9](../research/../../only-one-door-replica/tests/1-8-5-portal-start.png)、[记录10](../research/../../only-one-door-replica/tests/1-8-5-portal-end.png)。

**当前状态**：五关可见浏览器过门、第四关原生键盘过门、四条有来源的失败路线通过；Final840 exit coordinates still not recorded. Last-left first visible air arrival~830/187 corrects the former43-high assumption; runtime834/187 and final906/151 remain fitted. Roaming departure triggerY72 and direct trap death animation are reconstructed. The replay to-second-block files actually show ninth-door stage one and are moved to ninth-door-raw. 精确1:1和手机真机未验收，`ready_for_1_to_1=false`。

#### 1-9-1：左下按钮逐渐拉长角色。须立即回身穿过低顶刺区，在中段跳碰顶按钮变矮，穿过柱下窄道；末段按钮再拉长并变窄，须在头部碰右上侧刺以前抵达出口。

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"spawn_visible": [115, 259], "door": [894, 360, 36, 36], "left_wall": 30, "right_wall": 930, "left_ceiling": [30, 0, 252, 180], "middle_ceiling": [282, 0, 144, 144], "hanging_column": [426, 0, 72, 360], "left_floor_top": [30, 390, 288], "right_floor_top": [390, 930, 396], "buttons": [{"center": [48, 288], "face": "up"}, {"center": [354, 144], "face": "down"}, {"center": [552, 396], "face": "up"}], "spikes": [{"span": [138, 282], "top": 180, "height": 12, "face": "down"}, {"span": [390, 426], "top": 384, "height": 12, "face": "up"}, {"span": [426, 498], "top": 360, "height": 12, "face": "down"}, {"rect": [882, 36, 48, 36], "face": "left"}]}`。

**原作解法**：先向左触碰48按钮，立刻向右；在337附近开始跳碰354顶按钮，变矮后向右连续走至门。完整成功trace在full-solution；下一关画面证明过门。

**失败/边界**：等第一次拉长完全后再向右，在顶刺起点附近死亡；末段等巨人长满再向右也死亡。

**旧稿问题**：旧稿仅踩板变矮向右走，漏掉两次抢时间拉长、碰顶缩矮及真实低顶/悬柱。

**证据**：[记录1](../research/poki-live/ninth-door-raw/poki9-1-entry-final.png)、[记录2](../research/poki-live/ninth-door-raw/poki9-1-full-solution.json)、[记录3](../research/poki-live/ninth-door-raw/poki9-1-full-solution-final.png)、[记录4](../research/poki-live/ninth-door-raw/poki9-1-waiting-tall-failure-repeat-key.json)、[记录5](../research/poki-live/ninth-door-raw/poki9-1-waiting-tall-failure-repeat-key-final.png)、[记录6](../research/poki-live/ninth-door-raw/poki9-1-giant-continue.json)、[记录7](../research/poki-live/ninth-door-raw/poki9-1-giant-continue-final.png)、[记录8](../research/poki-live/ninth-door-raw/poki9-2-entry-final.png)、[记录9](../research/../../only-one-door-replica/tests/1-9-1-scale-start.png)、[记录10](../research/../../only-one-door-replica/tests/1-9-1-scale-end.png)。

**当前状态**：五关可见浏览器过门且按钮顺序核对、第四关原生键盘过门、七条来源失败/输入检查通过；精确碰撞宽高、首次/末次拉长持续时间及锚点、刺判定边缘未标定。 手机真机未验收，`ready_for_1_to_1=false`。

#### 1-9-2：左下按钮整体放大，跳碰左顶按钮后缩成极小角色并改写地面。跨两条窄坑到右按钮，变大过程中立即回跳到新出现的中间按钮，恢复普通尺寸，再跨末坑过门。

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"spawn_visible": [151, 403], "door": [894, 396, 36, 36], "left_wall": 30, "right_wall": 930, "upper_ceiling_spikes": [66, 858, 72, 12], "left_overhang": [30, 180, 108, 36], "left_upper_wall": [30, 72, 36, 108], "right_overhang": [858, 0, 72, 360], "initial_floor_spans": [[30, 246, 432], [678, 930, 432]], "after_ceiling_button_floor_spans": [[30, 102, 432], [138, 246, 432], [282, 642, 432], [678, 930, 432]], "buttons": [{"center": [48, 432], "face": "up"}, {"center": [120, 216], "face": "down"}, {"center": [696, 432], "face": "up"}, {"center": [462, 432], "face": "up", "initially_hidden": true}]}`。

**原作解法**：在左按钮后对准顶按钮并保持跳至真实碰到；tiny-gap-return含小人跨坑、触右按钮后回跳、踩中间按钮的连续记录。normal-exit为最终跨坑过门，随后第3关画面确认。

**失败/边界**：没有真正碰到左顶按钮就向右跳，旧宽坑保持开放；落入坑后触右按钮放大并撞顶刺。该失败不是完整正确前缀下的右按钮反例。

**旧稿问题**：旧稿只有矮洞和普通坑，漏掉整体放大、顶按钮、极小尺寸、地面改写与右放大后回踩。

**证据**：[记录1](../research/poki-live/ninth-door-raw/poki9-2-entry-final.png)、[记录2](../research/poki-live/ninth-door-raw/poki9-2-ceiling-button-correct.json)、[记录3](../research/poki-live/ninth-door-raw/poki9-2-ceiling-button-correct-final.png)、[记录4](../research/poki-live/ninth-door-raw/poki9-2-tiny-gap-return.json)、[记录5](../research/poki-live/ninth-door-raw/poki9-2-tiny-gap-return-final.png)、[记录6](../research/poki-live/ninth-door-raw/poki9-2-normal-exit.json)、[记录7](../research/poki-live/ninth-door-raw/poki9-2-normal-exit-final.png)、[记录8](../research/poki-live/ninth-door-raw/poki9-2-ceiling-and-pit-first.json)、[记录9](../research/poki-live/ninth-door-raw/poki9-2-ceiling-and-pit-first-final.png)、[记录10](../research/poki-live/ninth-door-raw/poki9-3-entry-final.png)、[记录11](../research/../../only-one-door-replica/tests/1-9-2-scale-start.png)、[记录12](../research/../../only-one-door-replica/tests/1-9-2-scale-end.png)。

**当前状态**：五关可见浏览器过门且按钮顺序核对、第四关原生键盘过门、七条来源失败/输入检查通过；正确前缀后右放大失败尚无完整实玩；缩放上限、极小角色碰撞和按键跳过按钮分支未标定。 手机真机未验收，`ready_for_1_to_1=false`。

#### 1-9-3：先变窄爬阶梯，从侧刺与立墙之间下降。落到下地面后马上向左跳，避开回程突然开的坑；踩左下按钮变宽，继续按跳跃穿过三根弹跳横线，末台按钮恢复宽度再过门。

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"spawn_visible": [115, 187], "door": [858, 72, 36, 36], "left_wall": 30, "right_wall": 930, "upper_left_ceiling": [30, 0, 252, 72], "upper_left_floor": [30, 216, 252, 72], "stairs": [[174, 180, 36, 36], [210, 144, 36, 72], [246, 108, 36, 108]], "shaft_wall": [318, 0, 36, 288], "shaft_side_spikes": [282, 144, 22, 36], "right_ceiling": [354, 0, 576, 36], "lower_floor": [30, 396, 756, 72], "left_base": [0, 468, 246, 72], "return_pit": [246, 390, 396], "exit_ledge": [786, 108, 144, 36], "buttons": [{"center": [48, 216], "face": "up"}, {"center": [48, 396], "face": "up"}, {"center": [804, 108], "face": "up"}, {"center": [930, 342], "face": "left", "effect": "not observed"}], "springs": [{"bar": [498, 390, 36, 2], "initially_hidden": true}, {"bar": [606, 282, 36, 2], "base": [606, 288, 36, 36]}, {"bar": [714, 174, 36, 2], "base": [714, 180, 36, 36]}], "note": "Hidden first spring is centered516, not at516 as its left edge."}`。

**原作解法**：第三阶跳越侧刺，x299左右松右键后惯性落在314附近；到下地面即向左跳。下方按钮后向右持续跳，需在弹跳横线接触期间保留跳跃输入。最终恢复普通宽度，门动画及第4关画面确认。

**失败/边界**：过早在288/296停下会撞侧刺；在窄井内反向纠正也会撞刺。回到下地面直接向左走会掉进246..390新坑。停止跳跃的横移在弹跳横线间坠回底层；连续跳跃通过。

**旧稿问题**：旧稿普通矮洞踏点，漏掉侧刺窄井、回程开坑、加宽与三根需跳输入的弹跳横线。

**证据**：[记录1](../research/poki-live/ninth-door-raw/poki9-3-entry-final.png)、[记录2](../research/poki-live/ninth-door-raw/poki9-3-back-jump-opening-gap.json)、[记录3](../research/poki-live/ninth-door-raw/poki9-3-wide-to-spring.json)、[记录4](../research/poki-live/ninth-door-raw/poki9-3-wide-to-spring-final.png)、[记录5](../research/poki-live/ninth-door-raw/poki9-3-continuous-spring-jumps.json)、[记录6](../research/poki-live/ninth-door-raw/poki9-3-continuous-spring-jumps-final.png)、[记录7](../research/poki-live/ninth-door-raw/poki9-3-narrow-shaft-correct.json)、[记录8](../research/poki-live/ninth-door-raw/poki9-3-narrow-shaft-brake.json)、[记录9](../research/poki-live/ninth-door-raw/poki9-3-springs-to-exit.json)、[记录10](../research/poki-live/ninth-door-raw/poki9-3-spring-transfer-timing.json)、[记录11](../research/poki-live/ninth-door-raw/poki9-4-entry-final.png)、[记录12](../research/../../only-one-door-replica/tests/1-9-3-scale-start.png)、[记录13](../research/../../only-one-door-replica/tests/1-9-3-scale-end.png)。

**当前状态**：五关可见浏览器过门且按钮顺序核对、第四关原生键盘过门、七条来源失败/输入检查通过；右墙未使用按钮效果未观测；本地末横线多一次校正跳、右脚收缩锚点仍是假设，需要与原作连续输入对齐。 手机真机未验收，`ready_for_1_to_1=false`。

#### 1-9-4：左下按钮慢慢加宽，向右连续跳阶梯；右端按钮再加宽到可跨回左侧长台。须继续跳上左长台，然后一直向左进入门；下地面和阶梯随后长刺。

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"spawn_visible": [510, 403], "door": [66, 216, 36, 36], "left_wall": 30, "right_wall": 930, "ceiling_bottom": 216, "left_exit_ledge": [30, 252, 432, 36], "lower_floor": [30, 432, 540, 108], "stairs": [[534, 396, 36, 36], [642, 360, 36, 36], [750, 324, 36, 36], [858, 288, 36, 36]], "buttons": [{"center": [444, 432], "face": "up"}, {"center": [876, 288], "face": "up"}], "late_spikes": "从左下地面向右铺开，最后四个阶梯也有向上刺；精确铺开时序待标定。"}`。

**原作解法**：jump-back-to-ledge记录完整成功路线；接触右端按钮后仍保持向左跳，登上252长台后释放跳键并一直向左。第五关画面独立确认过门。

**失败/边界**：停止跳跃后只向左会卡在左长台的侧面，最终阶梯全部长刺并死亡。长等右端按钮后再操作也死亡。

**旧稿问题**：旧稿直线向右，门和阶梯方向错误，漏掉两次加宽、向左跳回长台及身后长刺。

**证据**：[记录1](../research/poki-live/ninth-door-raw/poki9-4-entry-final.png)、[记录2](../research/poki-live/ninth-door-raw/poki9-4-jump-back-to-ledge.json)、[记录3](../research/poki-live/ninth-door-raw/poki9-4-jump-back-to-ledge-final.png)、[记录4](../research/poki-live/ninth-door-raw/poki9-4-full-timed-left.json)、[记录5](../research/poki-live/ninth-door-raw/poki9-4-full-timed-left-final.png)、[记录6](../research/poki-live/ninth-door-raw/poki9-4-huge-left-exit-final.png)、[记录7](../research/poki-live/ninth-door-raw/poki9-5-entry-final.png)、[记录8](../research/../../only-one-door-replica/tests/1-9-4-scale-start.png)、[记录9](../research/../../only-one-door-replica/tests/1-9-4-scale-end.png)。

**当前状态**：五关可见浏览器过门且按钮顺序核对、第四关原生键盘过门、七条来源失败/输入检查通过；315/566可见宽度来自原画面，本地跑动脚部支撑1.8倍是假设；精确碰撞、宽度变化和铺刺时序未标定。 手机真机未验收，`ready_for_1_to_1=false`。

#### 1-9-5：左按钮缩小后开18宽的下降井。下房间中、左、右三个顶按钮逐次出现并改变宽高；中按钮之后两侧长刺，不能跑到墙边。右按钮恢复普通尺寸、打开另一口上升井并出现弹跳横线，跳回上层门。

指定基准：[Poki Level Devil](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"spawn_visible": [331, 259], "door": [606, 252, 36, 36], "upper_left_room": [282, 252, 108, 36], "upper_middle_room": [390, 216, 216, 72], "upper_right_room": [606, 252, 72, 36], "upper_floor_top": 288, "lower_ceiling_bottom": 324, "lower_room": [354, 324, 252, 72], "floor_top": 396, "entry_shaft": [408, 288, 18, 36], "exit_shaft": [534, 288, 36, 36], "upper_spikes": [354, 252, 36, 12], "buttons": [{"center": [300, 288], "face": "up"}, {"center": [480, 324], "face": "down", "initially_hidden": true}, {"center": [444, 324], "face": "down", "initially_hidden": true}, {"center": [516, 324], "face": "down", "initially_hidden": true}], "side_spikes": [[354, 360, 12, 36], [594, 360, 12, 36]], "final_spring": [534, 390, 36, 2]}`。

**原作解法**：continuous-three-buttons记录左缩小、落井、中480、左444、右516的连续真实接触。final-spring-exit记录对准552弹跳横线，身体升到上层台面以上再向右进门。随后换门过渡与第十门第一关画面确认。

**失败/边界**：把“左”误作左墙会死亡；一部分no-player/death标签来自空白帧或门动画，不能直接当死亡证据。

**旧稿问题**：旧稿移门和两块地板，漏掉小井、中左右三个顶按钮、侧刺与上井弹回。

**证据**：[记录1](../research/poki-live/ninth-door-raw/poki9-5-entry-final.png)、[记录2](../research/poki-live/ninth-door-raw/poki9-5-continuous-three-buttons.json)、[记录3](../research/poki-live/ninth-door-raw/poki9-5-continuous-three-buttons-final.png)、[记录4](../research/poki-live/ninth-door-raw/poki9-5-final-spring-exit.json)、[记录5](../research/poki-live/ninth-door-raw/poki9-5-final-spring-exit-final.png)、[记录6](../research/poki-live/ninth-door-raw/poki9-5-left-wall-change-final.png)、[记录7](../research/poki-live/ninth-door-raw/poki9-completion-screen-final.png)、[记录8](../research/poki-live/tenth-door-raw/poki10-1-entry-final.png)、[记录9](../research/../../only-one-door-replica/tests/1-9-5-scale-start.png)、[记录10](../research/../../only-one-door-replica/tests/1-9-5-scale-end.png)。

**当前状态**：五关可见浏览器过门且按钮顺序核对、第四关原生键盘过门、七条来源失败/输入检查通过；中/左按钮的目标宽高、下井/上井接触边界、收缩锚点及最终弹跳参数未标定。 手机真机未验收，`ready_for_1_to_1=false`。

#### 1-10-1：门向右逃两次，原位置各留地刺；随后短暂消失再回到左边，玩家折返跨刺，首刺在回程向左追来。

指定基准：[Poki](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"room": [102, 252, 756, 108], "spawn_visible": [223, 331], "door": [462, 324, 36, 36], "floor_top": 360, "spikes": [[462, 348, 36, 12], [570, 348, 36, 12]], "first_retreat_door": [570, 324, 36, 36], "returned_door": [210, 324, 36, 36], "return_spike_target": [246, 348, 36, 12]}`。

**原作解法**：向右跨过两处旧门口地刺，等待门回到左边，再向左跳过两刺，继续向左进门。原作成功路线在右侧另跳两次；这些额外跳跃是否必要尚未确认。

**失败**：直接追门踩中第一刺；只跨第一刺继续跑，会踩中第二刺。

**旧稿问题**：旧稿右起点追左移门、整屏地面和三组常驻刺；漏掉两次向右逃门、旧门口出刺、短暂消失后回左及回程追刺。

**证据**：[记录1](../research/poki-live/tenth-door-raw/poki10-1-door-probe.json)、[记录2](../research/poki-live/tenth-door-raw/poki10-1-jump-probe.json)、[记录3](../research/poki-live/tenth-door-raw/poki10-1-four-jumps.json)、[记录4](../research/poki-live/tenth-door-raw/poki10-1-return.json)、[记录5](../research/poki-live/tenth-door-raw/poki10-1-return-result-1-idle-result.png)、[记录6](../research/../../only-one-door-replica/tests/poki-doors-browser.json)、[记录7](../research/../../only-one-door-replica/tests/1-10-1-door-end.png)、[记录8](../research/../../only-one-door-replica/tests/poki-doors-fidelity-first.log)。

**当前状态**：原作进门与第二关后继、本地可见浏览器四个事件、两条错误路线、222条路线均核对。第二次逃门终点678、触发402/510/606/420、移动速度与消失0.25秒及565/4000物理均是调校值，需原作补测；手机真机未验收。 `ready_for_1_to_1=false`。

#### 1-10-2：从右侧起步，逐个跳过左侧长刺上的承载门顶；踩到最左门后右侧真门出现，整排踏脚门缓慢下沉，必须及时沿门顶跳回右侧。

指定基准：[Poki](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"room": [102, 216, 756, 144], "spawn_visible": [798, 331], "initial_door": [534, 324, 36, 36], "spike_strip_visible": [102, 348, 504, 12], "appearing_doors_x": [462, 390, 318, 246, 174, 102], "right_exit_x": 786}`。

**原作解法**：从右起点跳上534门顶，依次跳到462/390/318/246/174/102。踩最左门触发右侧786出口和整排门下沉；立即反向逐门跳回534，再跨到606右侧安全地面，向右进入出口。

**失败**：在初始长刺上直接向左走会死；只到174门顶就折返不会出现右出口；到最左门后原地久等会随下沉门掉入地刺。

**旧稿问题**：旧稿在平地放三扇碰触即死假门，向右直接进门；没有长刺上的承载门顶、逐门显现、最左端触发出口与整排门下沉返程。

**证据**：[记录1](../research/poki-live/tenth-door-raw/poki10-2-strip-walk.json)、[记录2](../research/poki-live/tenth-door-raw/poki10-2-land-at-door.json)、[记录3](../research/poki-live/tenth-door-raw/poki10-2-separated-door-hops.json)、[记录4](../research/poki-live/tenth-door-raw/poki10-2-leftmost-door.json)、[记录5](../research/poki-live/tenth-door-raw/poki10-2-letters-door-hops.json)、[记录6](../research/poki-live/tenth-door-raw/poki10-2-final-jump-early-reverse.json)、[记录7](../research/poki-live/tenth-door-raw/poki10-2-final-roof-instant-return.json)、[记录8](../research/poki-live/tenth-door-raw/poki10-2-complete-roof-outbound.json)、[记录9](../research/poki-live/tenth-door-raw/poki10-2-final-and-live-return.json)、[记录10](../research/poki-live/tenth-door-raw/poki10-2-fast-return-preparation.json)、[记录11](../research/poki-live/tenth-door-raw/poki10-2-fast-return-win.json)、[记录12](../research/poki-live/tenth-door-raw/poki10-2-fast-return-win-final.png)、[记录13](../research/poki-live/tenth-door-raw/poki10-2-successor-confirmation.json)、[记录14](../research/poki-live/tenth-door-raw/poki10-2-successor-confirmation-final.png)、[记录15](../research/poki-live/tenth-door-raw/poki10-2-roof-reset-final.png)、[记录16](../research/../../only-one-door-replica/tests/poki-doors-second-browser.json)、[记录17](../research/../../only-one-door-replica/tests/1-10-2-door-end.png)、[记录18](../research/../../only-one-door-replica/tests/poki-doors-fidelity-second.log)。

**当前状态**：原作右侧开门与独立第三关后继、本地七事件过门及反例、222条路线均核对。原日志在进门动画把人物消失误标failed，保留原始记录并用后继纠正。门显现/末门精确触发范围、速度与碰撞仍需标定；本地下沉8和565/4000物理是调校值。全主线、手机真机及精确1:1未验收。 `ready_for_1_to_1=false`。

#### 1-10-3：上层连续四次蛇形折返，门从底部偏左缓慢移到右侧长刺上；下到最后一层后，追门路线中间另冒短刺。

指定基准：[Poki](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"spawn_visible": [474, 43], "ceiling": 36, "room_left": 102, "room_right": 858, "dividers": [[102, 72, 720, 36], [138, 144, 720, 36], [102, 216, 720, 36], [138, 288, 720, 36]], "floor_top": 432, "door_initial": [354, 396, 36, 36], "door_final": [678, 396, 36, 36], "middle_spike": [462, 420, 36, 12], "exit_spike_strip": [678, 420, 180, 12]}`。

**原作解法**：沿上层通道右、左、右、左折返下到底层，向右跨过462..498的突现短刺，再从长刺前起跳进入678处的门；独立后继确认第四关。

**失败**：底层不跳直接向右追门，会在462..498的突现短刺处死亡。

**旧稿问题**：旧稿只有两段高低平地和底部附近逃门，没有四次蛇形折返、全程缓慢右移的门、底层突现短刺和长刺上的空中进门。

**证据**：[记录1](../research/poki-live/tenth-door-raw/poki10-3-resume-state.json)、[记录2](../research/poki-live/tenth-door-raw/poki10-3-maze-walk-a.json)、[记录3](../research/poki-live/tenth-door-raw/poki10-3-maze-walk-b.json)、[记录4](../research/poki-live/tenth-door-raw/poki10-3-maze-bottom.json)、[记录5](../research/poki-live/tenth-door-raw/poki10-3-maze-bottom-final.png)、[记录6](../research/poki-live/tenth-door-raw/poki10-3-complete-route.json)、[记录7](../research/poki-live/tenth-door-raw/poki10-3-complete-route-3-jump-to-door.png)、[记录8](../research/poki-live/tenth-door-raw/poki10-3-complete-route-final.png)、[记录9](../research/poki-live/tenth-door-raw/poki10-3-after-face-confirmation.json)、[记录10](../research/poki-live/tenth-door-raw/poki10-3-after-face-confirmation-final.png)、[记录11](../research/../../only-one-door-replica/tests/poki-doors-third-browser.json)、[记录12](../research/../../only-one-door-replica/tests/1-10-3-door-end.png)、[记录13](../research/../../only-one-door-replica/tests/poki-doors-fidelity-third.log)。

**状态与限制**：原日志在恶魔脸过渡停止，独立后继确认第四关；本地六分支与当前浏览器过门。门启动条件/速度40、短刺触发、碰撞/物理仍为本地调校；过门恶魔脸仅单次观察，尚未核实固定还是随机及持续时间。本地未重建该过渡。精确1:1和手机仍未验收。 `ready_for_1_to_1=false`。

#### 1-10-4：从左侧高台掉到门顶后自动弹起；门与下方36宽底座一起右移，沿门顶连续自动弹跳，末段旧底座下坠，右岸出现新门。

指定基准：[Poki](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"spawn_visible": [115, 115], "room_left": 66, "room_right": 930, "ceiling": 72, "high_left_floor": [66, 144, 216, 396], "initial_door": [282, 360, 36, 36], "moving_base": [282, 396, 36, 36], "right_ground": [858, 396, 72, 144], "final_carrier_x": null, "appearing_right_door": [894, 360, 36, 36], "falling_carrier_visible_gray_left": 741, "local_drop_left": 738}`。

**原作解法**：从高台向右下落，落到门顶后不按跳也会反复被弹起；向右调整落点跟上门。最后一次弹起时（本样本门填充x717、玩家721/314开始上升）持续向右跑，越过858边缘落到右岸，再进894的新门。

**失败**：落到初始门顶后原地不动，会在底座右移后第二次下落时落空。末段只盯旧门位置的控制样本也掉落，但灰色组件合并导致跟随目标滞后，不能把它泛化为所有跟随路线必败。

**旧稿问题**：旧稿是三级台阶与横向往返空中门，缺少门顶自动弹跳、同步移动底座、末段下坠和右岸新门。

**证据**：[记录1](../research/poki-live/tenth-door-raw/poki10-3-after-face-confirmation-final.png)、[记录2](../research/poki-live/tenth-door-raw/poki10-4-left-door-drop.json)、[记录3](../research/poki-live/tenth-door-raw/poki10-4-left-door-drop-final.png)、[记录4](../research/poki-live/tenth-door-raw/poki10-4-follow-moving-door.json)、[记录5](../research/poki-live/tenth-door-raw/poki10-4-follow-moving-door-1-right-half-door-follow.png)、[记录6](../research/poki-live/tenth-door-raw/poki10-4-current-state-confirmation.json)、[记录7](../research/poki-live/tenth-door-raw/poki10-4-final-leap-route.json)、[记录8](../research/poki-live/tenth-door-raw/poki10-4-final-leap-route-1-final-run-to-right-ground.png)、[记录9](../research/poki-live/tenth-door-raw/poki10-4-final-leap-route-final.png)、[记录10](../research/poki-live/tenth-door-raw/poki10-4-successor-confirmation.json)、[记录11](../research/poki-live/tenth-door-raw/poki10-4-successor-confirmation-final.png)、[记录12](../research/../../only-one-door-replica/tests/poki-doors-fourth-browser.json)、[记录13](../research/../../only-one-door-replica/tests/1-10-4-door-start.png)、[记录14](../research/../../only-one-door-replica/tests/1-10-4-door-final-bounce.png)、[记录15](../research/../../only-one-door-replica/tests/1-10-4-door-collapse.png)、[记录16](../research/../../only-one-door-replica/tests/1-10-4-door-end.png)、[记录17](../research/../../only-one-door-replica/tests/poki-doors-fidelity-fourth.log)。

**状态与限制**：独立五格和新起点确认来源通关；本地六次接触反弹及右岸进门已保存完成状态。弹力1040、移速168、下坠左缘738及碰撞/重力仍为本地调校；恶魔脸过渡、手机和精确1:1未验收。 `ready_for_1_to_1=false`。

#### 1-10-5：角色留在左端，左右和跳键转而控制门；让门左行跳过中央地刺，回到角色才过关。

指定基准：[Poki](https://poki.com/zh/g/level-devil)，构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见布局**：`{"room_left": 102, "room_right": 858, "ceiling": 72, "spawn_visible": [150, 331], "door_initial": [786, 324, 36, 36], "floor": [138, 360, 684, 180], "middle_spike": [570, 348, 36, 12]}`。

**原作解法**：向左移门，在门左缘约634附近按跳，让门跨过570..606地刺；落地后继续左移到150处角色，门与角色重叠后通关并返回地图。

**失败**：右移门会掉出822右地板；不跳直接左移会撞中央地刺。两种输入都没有移动150处的角色。

**旧稿问题**：旧稿让角色跑到220触发门自动靠近，并留大坑；没有控制对象转成门、门跳刺及门自身碰刺/掉落死亡。

**证据**：[记录1](../research/poki-live/tenth-door-raw/poki10-4-successor-confirmation-final.png)、[记录2](../research/poki-live/tenth-door-raw/poki10-5-direct-walk.json)、[记录3](../research/poki-live/tenth-door-raw/poki10-5-direct-walk-final.png)、[记录4](../research/poki-live/tenth-door-raw/poki10-5-native-left-and-follow.json)、[记录5](../research/poki-live/tenth-door-raw/poki10-5-door-spike-failure.json)、[记录6](../research/poki-live/tenth-door-raw/poki10-5-door-spike-failure-1-door-collision-explosion.png)、[记录7](../research/poki-live/tenth-door-raw/poki10-5-door-jump-delayed-start.json)、[记录8](../research/poki-live/tenth-door-raw/poki10-5-door-jump-delayed-start-1-door-cleared-spike.png)、[记录9](../research/poki-live/tenth-door-raw/poki10-5-door-return-route.json)、[记录10](../research/poki-live/tenth-door-raw/poki10-5-door-return-route-final.png)、[记录11](../research/poki-live/tenth-door-raw/poki10-5-after-face-confirmation.json)、[记录12](../research/poki-live/tenth-door-raw/poki10-5-after-face-confirmation-final.png)、[记录13](../research/poki-live/tenth-door-raw/poki11-1-ready-confirmation.json)、[记录14](../research/poki-live/tenth-door-raw/poki11-1-ready-confirmation-final.png)、[记录15](../research/../../only-one-door-replica/tests/poki-doors-fifth-browser.json)、[记录16](../research/../../only-one-door-replica/tests/1-10-5-door-start.png)、[记录17](../research/../../only-one-door-replica/tests/1-10-5-door-jump.png)、[记录18](../research/../../only-one-door-replica/tests/1-10-5-door-cleared.png)、[记录19](../research/../../only-one-door-replica/tests/1-10-5-door-end.png)、[记录20](../research/../../only-one-door-replica/tests/poki-doors-fidelity-fifth.log)、[记录21](../research/poki-doors-fifth-initial-comparison.json)。

**状态与限制**：地图与下一锯门首关确认来源通关；本地角色不动、门跳刺和过门已保存。565跳速/4000重力、400移速、门碰撞边界仍为本地调校；恶魔脸、完成地图和下一门入口过渡、手机及精确1:1未验收。 `ready_for_1_to_1=false`。

## 5. 第二章

第1–13门全部65条已按实际画面补相对布局与动态片段；末门单独记录。旧每60秒标签索引存在错配，本轮撤回。未覆盖进门的片段保留判定缺口；录像中的钥匙补录、重试不并成单条连续成功路线。

#### 2-1-1：圆形物与厚板变化

证据：[00:20–00:31](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=20)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：底部长地面；中间一条悬空厚横板，左上有圆形物；门初帧不可见，29秒在底部偏左显露。

**可见机关变化**：圆形物从左上转到右上再回左下；厚板连续变薄直至消失；底部小凸点从左部变至右部。

**录像路线**：
1. 先从右下向左
2. 再向右触发/等待板变薄
3. 左门显露后折返回左门
4. 31秒角色与门均不再可见，32秒转场。确切因果触发未测。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 2-1-2：巨大圆形物

证据：[00:36–00:40](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=36)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：底部通道，门在右端；巨大圆形物从顶端占据大部分房间，下缘接近地面。

**可见机关变化**：巨大圆形物下缘从贴近地面到升高，通道净高随之改变。

**录像路线**：
1. 沿底部向右通过圆形物下方空间
2. 样本未覆盖最终接触门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 2-1-3：圆形物变位与地面缺口

证据：[00:44–00:52](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=44)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左起点至右门的长地面；上下两排交错圆形物。

**可见机关变化**：原底部圆形物转到中部；右侧门前地面开竖直深槽。

**录像路线**：
1. 向右经过圆形物下方
2. 门前跨新出现的深槽
3. 向右门落点移动。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 2-1-4：圆形物与门换位

证据：[00:57–01:03](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=57)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左起点右门，长地面上方三枚圆形物；地面有数个小凸点。

**可见机关变化**：圆形物上下变位；门从地面右侧转到最右圆形物上缘，之后转到其侧面；63秒门呈条纹。

**录像路线**：
1. 沿底部向右跨小凸点
2. 跟随从地面移到圆形物附近的门
3. 62秒角色在右圆形物下方，实际接触动作未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 2-1-5：圆形物可承载与陷阱底

证据：[01:08–01:28](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=68)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：两端上方短台，右台门；中间上下交错五枚圆形物，最底部满排尖刺。

**可见机关变化**：五枚圆形物变位、缩放，角色在右侧小圆形物顶部仍存活；72秒字幕出现空气墙，实际阻挡范围未测。

**录像路线**：
1. 从左台向圆形物上缘路线跳出
2. 在上下变位的圆形物间调整落点
3. 转至右端门台。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 2-2-1：推方柱下截填坑后跨剩余窄缝

指定来源构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`，紫色Part II第二门。

**可见机关**：初态方柱由固定上截180..216和可推动下截216..252组成。直接走到下截侧面会推动它，跳跃不是触发条件。；侧推至刺坑时，下截继续向右滑并落下；第一块停354/252、第二块停678/252，各填掉108宽坑的72，留下36宽缝。；提前在258附近起跳会站上第一箱块，使其停在300/216附近，刺坑没有填好；继续向右走落刺。原作与本地均复现。；273附近停推后，第一块停在288/216附近，持续静置不再移动。自动追随输入的草稿解释被这条观察否定。；成功路径从侧面推两个箱块，在306和630附近分次起跳跨剩余缝，进858门；原作后继第二关及两格进度已确认。

**实测路线**：持续右走推第一箱块，306附近右跳；继续右走推第二箱块，630附近右跳；落右岸进858门。原作路径由三个连续阶段分段留证。

精确1:1未完成：推箱摩擦5000、重力1800、速度200、跳速420为可见轨迹调校值；反向推动、碰撞窗口、完整连续首关录像、人物/HUD和手机仍待核验。

[来源与反例](../research/poki-part-two-shapes-live-observations.json)

#### 2-2-2：避开方块回挤再推到断梁上起跳

指定紫色Part II第二门，当前构建`1cadebb3-d6cc-49ba-872b-a78291c7b895`。

**可见机关**：长梁上的凸块可由侧面推动；提前跳过它后，108宽断口无法从低梁直接跳到右侧高台。；推动后534附近升起挡柱，凸块在426..430附近反向回挤至318附近，挡柱随回挤移到其右侧后收回；282..318临时开洞，直走会被挤入洞。；跳避第一次回挤，再绕回凸块左侧，可第二次向右推动；在梁端前跳上凸块，随后再次右跳到822高台进门。；推到断口边缘后长时间暂停，会观察到方块与角色消失；该分支的精确触发和滑动参数尚未核实，不能宣称本地已经复现这一等待分支。

**连续实测路线**：右推至396附近起跳避回挤；到490附近折返，在450附近左跳过凸块，绕回270附近。再次右推，在642附近右跳上凸块，747附近再右跳到高台；过门后出现左门浮台房和三格进度。

精确1:1未完成：回挤速度180、方块摩擦900、跳速420/重力1800与挡柱时间为重建值；梁端等待分支、完整形状边界、HUD/人物和手机仍待核验。

[原作连续记录与反例](../research/poki-part-two-shapes-live-observations.json)

#### 2-2-3：Part II第二门第3小关（待实玩）

旧2-2-1至5是误返第一组地图后重玩的Platforms，已归1-6-1至5，不增加来源通关计数。原始文件名保留作追溯。真正Part II第二门已经通过紫箭头进入：绿色房间、两个方柱和两段刺坑，首关出生78/222、门858/216；与Platforms布局不同。Balls位于已留证的紫色Part II地图，2-1映射保留。

未核实：当前Part II第二门的逐关来源通关与本地实现待完成。

当前小关尚未采到。

#### 2-2-4：Part II第二门第4小关（待实玩）

旧2-2-1至5是误返第一组地图后重玩的Platforms，已归1-6-1至5，不增加来源通关计数。原始文件名保留作追溯。真正Part II第二门已经通过紫箭头进入：绿色房间、两个方柱和两段刺坑，首关出生78/222、门858/216；与Platforms布局不同。Balls位于已留证的紫色Part II地图，2-1映射保留。

未核实：当前Part II第二门的逐关来源通关与本地实现待完成。

当前小关尚未采到。

#### 2-2-5：Part II第二门第5小关（待实玩）

旧2-2-1至5是误返第一组地图后重玩的Platforms，已归1-6-1至5，不增加来源通关计数。原始文件名保留作追溯。真正Part II第二门已经通过紫箭头进入：绿色房间、两个方柱和两段刺坑，首关出生78/222、门858/216；与Platforms布局不同。Balls位于已留证的紫色Part II地图，2-1映射保留。

未核实：当前Part II第二门的逐关来源通关与本地实现待完成。

当前小关尚未采到。

#### 2-3-1：横向通道重组

证据：[03:28–03:32](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=208)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左侧上下通道绕一块中央长板；右下门台前有刺槽。

**可见机关变化**：中央长板上方凸起改成刺槽，右侧截断形成落下通路；下层也出现小凸起。

**录像路线**：
1. 先沿上通道向右
2. 通过改形后的边缘下降到下通道
3. 在下层向右门方向移动。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-3-2：竖柱与右门

证据：[03:40–03:48](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=220)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：水平中央通道，两侧竖向伸出的柱块，右侧门。

**可见机关变化**：上下柱长短改变，中央通道右部出现凸台；门从下侧凹位变到通道地面。

**录像路线**：
1. 沿中央通道从左向右
2. 跨过右侧新增凸台
3. 向换位后的右门移动。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-3-3：分段台与左门

证据：[03:52–04:00](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=232)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左门台，中间三段短台，右起点台，同高横向路线。

**可见机关变化**：样本内台面保持基本分段结构；跨坑过程可见，无输入记录。

**录像路线**：
1. 从右台向左连续跨三段短台及间隙
2. 落到左端门台。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-3-4：深槽收缩与门升高

证据：[04:04–04:20](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=244)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上方横通路，下方多个很深的窄槽；右门最初在末端槽内，两壁带刺。

**可见机关变化**：部分深槽缩短，右门逐渐升到上通路；角色在不同槽底和台顶之间转移。

**录像路线**：
1. 向右跨柱
2. 样本中先落进中间深槽再回到顶面
3. 最后避开右槽刺边，转到升高后的右门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-3-5：竖廊重组与下降危险物

证据：[04:28–04:52](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=268)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左侧水平通路接中左竖廊；中右竖廊通向右门台。

**可见机关变化**：竖廊长度与接口变化，中左竖廊底部升高；右侧圆形物穿过竖廊；右門台左段消失并留下缝。

**录像路线**：
1. 从左横道转入中左竖廊并向上
2. 转向右侧新开竖廊
3. 在圆形物离开后下降
4. 转到右门短台。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-4-1：房间旋转/斜边

证据：[04:58–05:02](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=298)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：初帧矩形通道左起点右门；后续上边变成从左下至右上的斜线，左侧也显露门形轮廓。

**可见机关变化**：房间边界角度变化；右门仍可见，左侧门是否有效未核实。

**录像路线**：
1. 可见角色在地面左部移动
2. 末段在剪辑间隙，完整通关输入未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-4-2：旋转分段板

证据：[05:07–05:10](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=307)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左右门/起点端台间原水平板分成数段；门在右端。

**可见机关变化**：分段板由小角度倾斜变成大角度相互错开的斜板。

**录像路线**：
1. 沿分段板向右跨越
2. 在板倾斜后调整落点
3. 末帧到右门附近。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-4-3：旋转大方块

证据：[05:13–05:49](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=313)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左右高台，中间悬空大方块；左台窄横板，右门台。

**可见机关变化**：左横板转成上斜坡；中央方块旋转成菱形又继续转动；右门台伸出长接应板；录像含重复尝试和钥匙HUD变化。

**录像路线**：
1. 从左台斜坡跳上中央方块
2. 在旋转块顶部维持落点
3. 待右接应板伸出后跳到右门台。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-4-4：上下通道转位

证据：[05:55–06:01](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=355)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上下两条水平通道，中间墙及开口；门在下通道右部。

**可见机关变化**：上通道中央原窄竖缝扩大；门前中墙/通路轮廓改变。

**录像路线**：
1. 从上通道向左转移
2. 经开口到下通道
3. 再向右到门前。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-4-5：转动长板与圆形支点

证据：[06:07–06:25](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=367)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：六个圆形物散在空中，左上门短台；空中一块可变角度长板。

**可见机关变化**：长板先在下方倾斜，转向右上，再沿上方转至左侧；部分圆形物缩放。角色可在转板上站立。

**录像路线**：
1. 跟随长板从下方移至右上
2. 沿上方随板向左
3. 到左门短台附近跳出。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 2-5-1：刺廊升高

证据：[06:37–06:49](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=397)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：底部房间有中间刺条及小方块；右侧左右交错带侧刺的竖廊；左上门。

**可见机关变化**：下部房间与竖廊接口后来长出相向刺；最上接口也出现刺。

**录像路线**：
1. 从下房间进右竖廊
2. 左右交替绕侧刺向上
3. 到上层后向左跨接口刺到门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-5-2：折返通道生长

证据：[06:55–07:13](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=415)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：下方多层短横板及右竖板；门在上方独立小台。

**可见机关变化**：两枚圆形物在底部长板上向中央靠拢；上行过程中逐步长出折返廊道，最后接近门。

**录像路线**：
1. 先到下部长板
2. 绕中央圆形物进入新廊道
3. 沿右、左、右折返向上
4. 最后转至门台。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-5-3：上升圆形物排与迷宫

证据：[07:19–07:34](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=439)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：宽房间多层左右连通迷宫，上中门；最底部多个圆形物。

**可见机关变化**：底部圆形物连续扩大、上升，吞没下层空间；各层通路随之消失或被遮挡。

**录像路线**：
1. 从下层向左通路上行
2. 到最上横道后向中间门移动
3. 赶在圆形物排封住上层前完成末段。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 2-5-4：方形符号与移门

证据：[07:40–08:04](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=460)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：多层短廊，中间门所在横道右端带刺；各端点有方形螺旋符号。

**可见机关变化**：角色在上层、左下、右下廊道间快速改位；门沿带刺横道从左向右移动。符号是否传送及输入触发未核实。

**录像路线**：
1. 先到上层右端符号附近
2. 画面随后到左下，再到右下折返廊
3. 最终回到门所在横道，靠近移到右部的门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-5-5：狭竖房短片段

证据：[08:10–08:13](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=490)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：窄竖房中上有小方块，右下独立门台。

**可见机关变化**：角色从中上小块附近改到右上凹位；转场很快，完整机制未覆盖。

**录像路线**：
1. 可见上方改位
2. 通往右下门的下降动作未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-6-1：成排下落物

证据：[08:22–08:31](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=502)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左起点右门的长地面，起初空中无危险物。

**可见机关变化**：空中出现成排袋形下落物及两个小平台；后续下落物消失，留下小台。触碰结果未核实。

**录像路线**：
1. 沿地面向右
2. 在中间下落物出现时跳过/进入空隙
3. 末帧到右门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-6-2：阶梯与下落物

证据：[08:37–08:55](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=517)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：门在左高台；右低起点，中间向左升高阶梯及刺坑。

**可见机关变化**：袋形物沿阶梯和坑下降；门在最后画面消失，不能仅据此断定失败或通关。

**录像路线**：
1. 从右坑跳至左侧高一级台
2. 跨刺坑继续上左阶梯
3. 避开下落物到左门附近。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-6-3：整排落物的缺口

证据：[08:58–09:07](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=538)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：同高长地面，右门；头顶密排袋形物。

**可见机关变化**：下落物排下降到地面，中间留缺口；末段地面附近有横向倒置物。

**录像路线**：
1. 从左向右跑
2. 对齐落物排中的空隙
3. 最后跳过门前横置物。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-6-4：向左路线与补录钥匙

证据：[09:10–09:31](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=550)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：右起点左门，长地面中右有小凸点。

**可见机关变化**：落物排先留中间缺口，后改成斜排；地面多块障碍突出。568秒字幕明确说明钥匙位置为后来补录，不是连续状态。

**录像路线**：
1. 从右向左穿过落物排间隙
2. 绕过地面新块
3. 末段到左门。钥匙补录流程与通关路线分开。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-6-5：折返多层廊与落物

证据：[09:37–10:01](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=577)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：从上至下多层长通道；门初始在靠下层左端。

**可见机关变化**：部分横板依次消失，顶层小台下方有袋形物下降；最后所有中板消失，门变至底层左边。

**录像路线**：
1. 由顶层向左到通道端，再折返向右下降
2. 逐层折返并绕落物
3. 最后下降到变成底层的左门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-7-1：横向弹体与双层通道

证据：[10:16–10:32](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=616)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上下两层长通道，右端有竖向接口；门在右下，炮口在右上；左上有虚线台。

**可见机关变化**：弹体先沿上道向左，再沿下道向右；炮口附近地面留竖缝，门前右端接口改变。

**录像路线**：
1. 在上道向右跨弹体
2. 穿右侧竖缝下到下道
3. 绕下道弹体抵达右下门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-7-2：炮口通道、低顶与钥匙支线

证据：[10:36–11:28](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=636)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左炮口，右门藏在低顶凹槽；平地中央小凸点。

**可见机关变化**：炮口不断向右发射；右侧天花板和通道会改变。660秒下层新露出钥匙，随后又回原路线；属于支线/重试，不能按连续通关解释。

**录像路线**：
1. 从左向右跑并跨越弹体
2. 进入右侧低顶通道
3. 门前几何改变后仍向右门移动。钥匙支线完整输入另待核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-7-3：多层弹体与换门

证据：[11:32–11:48](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=692)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：四层左右交错长通道，各端炮口；门最初在最下层右端。

**可见机关变化**：弹体沿各层左右交替运动；708秒门已移到最下层左端。

**录像路线**：
1. 从上层向右到换层缺口
2. 逐层左右折返下降并跨弹体
3. 最下层折返向左追随换位门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-7-4：虚线阶梯与斜弹

证据：[11:52–12:00](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=712)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：底部横廊向右绕上，上方多组虚线短台；门在左上实台。

**可见机关变化**：底部炮弹向右移动，空中出现斜向弹体；虚线台连接左右交错上升路线。

**录像路线**：
1. 先从底廊右侧升到右侧虚线台
2. 向左跨中上虚线台到左门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-7-5：中央高门与弹体

证据：[12:08–12:20](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=728)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：下部长底台，两侧浮动虚线小台，上中门在细竖框内；左炮口。

**可见机关变化**：门的竖框下部逐渐消失；弹体从左向空中抛出，虚线台出现/改变；740秒角色在右上虚线台。

**录像路线**：
1. 从左上到下部落点
2. 沿虚线台向右上绕弹体
3. 再向中央高门靠近，末端未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-8-1：底部深缝与悬柱

证据：[12:32–12:36](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=752)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：四根上垂长柱，左柱底有刺；底部大台门在右端，门前有深竖缝。

**可见机关变化**：中间柱底的圆点高度不同；其他动态与触发未覆盖。

**录像路线**：
1. 从悬柱之间向右调整空中位置
2. 避开左柱底刺
3. 向门台下降，最终接触未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-8-2：阶梯顶、穿墙通道与钥匙

证据：[12:44–13:32](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=764)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：顶部轮廓左右阶梯升到中央最高处；中央高门，底部宽房间。

**可见机关变化**：顶部各段小凹点高度变化；784秒左右侧壁穿出一条水平通道，右通道钥匙可见，788秒HUD增加；后续含死亡碎片和重试。

**录像路线**：
1. 在底部左右移动并多次升到高处
2. 通过新开侧通道获取钥匙的片段与普通路线分开
3. 中央高门的完整进入输入未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-8-3：阶梯刺顶与地面凸点

证据：[13:40–13:52](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=820)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：长地面左门，顶部沿向右上升的阶梯全排尖刺；地面多个凸点。

**可见机关变化**：地面凸点逐步减少；最后仅中部一处可见。

**录像路线**：
1. 在刺顶下方向左推进
2. 跨/绕地面凸点
3. 末帧到左门附近。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-8-4：下压刺顶与虚线台

证据：[13:56–14:12](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=836)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：窄竖房中多层虚线台；门在下部中间细柱上，顶边满刺。

**可见机关变化**：房间刺顶连续降低，虚线台层数减少；门在转场前消失。

**录像路线**：
1. 由上方虚线台逐层向下
2. 避开降低的刺顶
3. 向中间门柱落点移动。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-8-5：悬块与宽坑

证据：[14:16–14:24](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=856)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：顶部多段悬块，下部数个深槽；右下门台。

**可见机关变化**：856至860秒可见角色在中央上方转向右门；864秒回地图。陷阱触发细节未覆盖。

**录像路线**：
1. 从中上部向右下降
2. 跨下方深槽到右门，随后返回地图。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-9-1：虚线台上升、顶板分裂与左刺墙

证据：[14:28–15:04](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=868)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左右底短台，左门，侧壁内部虚线阶梯；顶中央长板。

**可见机关变化**：顶长板从一条分成左右两段；888秒中央露出钥匙；最后左墙朝内长刺。录像含返回右底台的重复尝试。

**录像路线**：
1. 从右底台沿右虚线阶梯向上
2. 绕顶板缺口转向左上
3. 沿左侧下降到左门，避开末段左墙刺。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-9-2：竖井虚线梯与柱顶刺

证据：[15:08–15:28](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=908)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：五组细竖井内有虚线短台，相邻井间长柱；左下起点右下门。

**可见机关变化**：跨井后第二柱与右部柱顶长刺；928秒角色再次在右柱顶部，可能含重复尝试。

**录像路线**：
1. 沿左井虚线台上升
2. 依次转到右侧竖井/柱顶
3. 避开新增柱顶刺
4. 下降至右下门附近。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-9-3：虚线台间连接

证据：[15:36–15:40](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=936)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左高台起点到右高门，中间两组错层虚线台；底部大坑中竖缝。

**可见机关变化**：底部竖缝从偏左改到偏右；其触发与碰撞作用未核实。

**录像路线**：
1. 先沿左虚线台上升
2. 横穿上部短台到右侧
3. 门前最终落点未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-9-4：左侧逼近刺墙与移门

证据：[15:48–15:56](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=948)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左右中高实台，中间顶部下垂长柱；侧边两列虚线梯；门在右下小台。

**可见机关变化**：左边刺墙迅速向右扩展；上方左台被吞没，右台出现中部凸块；门从右下移到中下。

**录像路线**：
1. 先从左侧上行到顶部附近
2. 转入右侧虚线梯避开左刺墙
3. 到右上台后下降追随中下门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-9-5：虚线环与中央高门

证据：[16:04–16:12](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=964)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：中央实台外环绕左右对称虚线短台；下方三块小实台；门在上中。

**可见机关变化**：上部虚线短台之间增加一条连接长台。

**录像路线**：
1. 从中央台沿右側虚线台上行
2. 到右上层后转向中央门
3. 最终接触未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-10-1：倒挂与横板开口

证据：[16:24–16:32](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=984)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：中央厚横板，上下空区；门倒挂在横板底部偏右；角色也倒挂。

**可见机关变化**：横板在角色前方开竖直槽；接近门时门有条状填充，末帧门消失。

**录像路线**：
1. 沿横板底面向右
2. 绕新开竖槽继续右行
3. 到倒挂门附近。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-10-2：倒挂折返与顶刺

证据：[16:36–16:52](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=996)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：三层折返通道，下层起点，上右倒挂门；各层天花板局部刺。

**可见机关变化**：右中途伸出横向支路；多处原平顶长刺，最后门前顶面也长刺。含重试片段。

**录像路线**：
1. 沿下通道倒挂向右
2. 经右接口到中通道向左
3. 再经左接口到上通道向右，绕顶刺到门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-10-3：倒挂圆形物短片段

证据：[17:00–17:04](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1020)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：中央长横板，左侧阶梯轮廓，倒挂门在上方中央接口。

**可见机关变化**：圆形物沿横板底面和上部通道变位；中央上部下垂柱出现。

**录像路线**：
1. 可见角色在长板底面由中部向右改位
2. 绕板到上门的完整路线未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 2-10-4：倒挂移门与圆形物

证据：[17:08–17:20](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1028)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：水平长顶面，倒挂角色；门最初中央，左右小圆形物。

**可见机关变化**：门沿顶面向左移动；右圆形物同时靠近中央；门旁下方出现独立方块。

**录像路线**：
1. 沿顶面底侧向左追随移动门
2. 靠近门右側
3. 最后门变条纹状态，碰撞判定未测。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 2-10-5：倒挂悬柱与符号

证据：[17:24–17:36](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1044)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上垂三根柱、底部三短台；右壁高处倒挂门。

**可见机关变化**：方形螺旋符号先在左上出现，后沿中上与右上出现；1056秒角色出现碎片，不能作为已过关证据。

**录像路线**：
1. 从左悬柱底侧转到中柱，再转到右柱
2. 右柱至门末段可见死亡，成功输入未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-11-1：双层刺道与末段圆形物

证据：[17:48–18:00](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1068)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上下双层横道，左下门；层内零散三角刺。

**可见机关变化**：下道末段新增刺；右部出现巨大圆形物，占据上下通道接口。

**录像路线**：
1. 上道向右跨刺
2. 从右接口下降
3. 下道向左跨新增刺，到左门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 2-11-2：四层缺口重组

证据：[18:04–18:16](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1084)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：四层交错开口横道，左下门；顶层右部刺。

**可见机关变化**：中层地面长圆形凸起，第三层分裂出新竖槽；最下层中部缺口扩大。

**录像路线**：
1. 顶层向右到接口
2. 中层向左绕凸起换层
3. 第三层再向右跨新槽
4. 下层向左跨缺口到门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-11-3：分段阶梯与钥匙补录

证据：[18:24–18:48](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1104)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：从左下向右上阶梯，三块阶梯上方独立长台；右高门。

**可见机关变化**：阶梯交替由连续变成小块分段；1116秒HUD9/10变10/10并回左下，属于钥匙/重试段。

**录像路线**：
1. 沿分段阶梯向右上
2. 借上方长台避开断段
3. 末段到右门台前。钥匙采集顺序与主通关分开核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-11-4：双层间歇刺槽

证据：[18:56–19:12](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1136)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上道起点，中间上下横道各有凹槽和小柱；门在右下。

**可见机关变化**：凹槽在有刺与无刺之间变化；底层某柱顶也长刺；门前最后出现深竖缝。

**录像路线**：
1. 沿上道向左到换层接口
2. 进入下道后向右跨刺槽，利用柱顶安全落点
3. 最后跨门前深缝。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-11-5：短台与斜向弹体

证据：[19:16–19:28](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1156)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左起点、右门，同高多个宽短台，中间等距缝。

**可见机关变化**：末段从左下向右上出现斜排袋形/圆形弹体。

**录像路线**：
1. 从左向右逐台跨缝
2. 避开后出现的斜排弹体
3. 到右门台后返回地图。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-12-1：大空隙与空中反复改向

证据：[19:36–20:00](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1176)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左右孤立高台，中间宽空隙；顶边数个小凹点；门后显露在右台。

**可见机关变化**：角色多次未落地就获得上升与左右改向，画面附近有小粒子；原视频字幕并非可靠机制说明。

**录像路线**：
1. 从左台跳进空区
2. 多次调整高度与方向
3. 最终落到右台门附近。额外上升输入和次数上限未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-12-2：伸长悬柱与门栅打开

证据：[20:08–20:20](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1208)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：底边满刺；顶中悬柱边缘有小凸点，右侧门在狭盒内，盒左竖栅。

**可见机关变化**：悬柱向下伸长；门盒竖栅逐步打开，最后上下盒壁间形成通路。

**录像路线**：
1. 围绕悬柱边缘多次上升/改向
2. 转到右侧盒口
3. 待栅打开后进入门附近。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-12-3：T形刺顶、移门与追踪圆形物

证据：[20:28–20:48](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1228)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：中央T形大块，顶边满刺；门最初在竖柱右侧短突出台。

**可见机关变化**：门改到竖柱左侧；大圆形物从右下转到右上再到左上；角色绕T块外缘。

**录像路线**：
1. 从T块左下绕右侧上升
2. 沿顶上空区绕刺
3. 门换左侧后回到左下门台附近。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 2-12-4：小台突出与移门

证据：[20:56–21:08](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1256)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：一列同高小方台，最左、最右大台；最初門不可见。

**可见机关变化**：小台侧边、底部出现凸出圆块；左门显露；弹体从中部往左上移动。

**录像路线**：
1. 沿中部小台向右
2. 门显露在左侧后折返
3. 绕弹体与凸点到左门方向，接触未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-12-5：长综合路线：圆形排、刺道、弹体与竖井

证据：[21:16–21:52](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1276)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：先中央横板和上排圆形物；后两条全刺长板折返通道，再接上方窄竖井和左上门。

**可见机关变化**：圆形物排下压、分成上下两排；中间横板变成刺道；侧边小炮口发弹；最后大圆形物从底部升起，竖井内落点逐个出现。

**录像路线**：
1. 先绕中板右侧
2. 在上下圆形物排间移动
3. 沿刺道下方左右折返并绕弹体
4. 中板消失后上升进窄竖井，绕底部大圆形物到左上门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 2-13-1：少量地面细节

证据：[22:04–22:08](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1324)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左起点右门，空房底部长地面。

**可见机关变化**：地面初始若干小刺，后中央变成方凸块，右部出现三刺。

**录像路线**：
1. 向右跨地面小刺与后出现凸块
2. 末段到右门附近。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-13-2：下降阶梯山

证据：[22:12–22:24](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1332)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左门右起点，底部长地面；中央上方悬浮阶梯山。

**可见机关变化**：中央山下降至地面，山底长刺；山顶再长小刺。

**录像路线**：
1. 从右侧到下降山右沿
2. 绕山外缘上方或侧边转至左侧
3. 最后到左门附近。跨山确切输入需密集帧补核。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-13-3：地面小刺换位

证据：[22:28–22:36](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1348)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左起点右门，几乎空白长通路。

**可见机关变化**：地面小刺由中央转到左部再到右部；两点小刺先后出现。

**录像路线**：
1. 沿地面向右
2. 根据小刺换位跳过当前刺点
3. 末帧在右门前。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 2-13-4：折返长道与追赶圆形物

证据：[22:40–22:56](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1360)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：五层左右交错开口长通道；门在左下。

**可见机关变化**：圆形物跟随各层路径换位；下层部分板缩短并长出小凸柱；底层左部地面再开坑。

**录像路线**：
1. 逐层左右折返下降
2. 绕追赶圆形物
3. 到最下层后向左，跨新增坑和凸柱到门方向。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 2-13-5：虚线台、螺旋符号与移刺墙

证据：[23:00–23:18](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1380)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：中央全高双面刺墙；左右各三层虚线长台，台端/空中螺旋方符号；左上门。

**可见机关变化**：符号附近出现粒子，角色左右快速改位；中央刺墙先左移、再右移、最后又左移；虚线长台逐段缩短。

**录像路线**：
1. 从右下符号附近到左下
2. 再到右中与左中
3. 利用上部符号附近改位到左上
4. 刺墙左移时沿左上虚线台到门。改位输入、符号判定未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

| 已看标签 | 录像定位 | 当前资料 |
| --- | --- | --- |

#### 2-14-final：连续末门：变形走廊与收集圆点

证据：[23:28–25:00](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1408)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：先长横道、小方台、右侧虚线梯和悬柱；随后横向卷动的平地、深缝、五枚交错圆形物、炮口；末房大量圆点组成眼口图案，右侧门。

**可见机关变化**：镜头横向跟随。1408至1420秒柱块和地面重组；1422至1430秒圆形物升降并出现地面深缝；1438至1444秒炮口发抛射物、顶部长刺；1454至1456秒门前平台截短；末房接触后圆点消失，最后一颗保留，门仍显露。

**录像路线**：
1. 沿横道右行并跨方台
2. 借右侧虚线梯上行绕悬柱后返回横道
3. 跨圆形物区的深缝并躲升降圆物
4. 穿炮口房绕抛射物和顶刺
5. 随截短地面跳到右边
6. 进入圆点房后在上下左右多次穿越收集圆点
7. 1494秒字幕指出最后一颗不能吃（玩家说法，触碰后果未验证）
8. 1496秒到右门，1500秒转场。

**过关判定**：1496秒角色到右侧门，1500秒转场，1502秒进入另一套蓝天环境。圆点收集的必要数量、最后一颗的失败效果和门接触阈值未核实。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

## 6. 第三章

### 6.1 第1–7门：按HUD重建的观察条目

本轮已补35个普通关的片段。旧固定时间单帧标签存在错配，全部撤回；短关的稀疏帧不作为完整解法。巨齿/双眼转场也不自动作为过关证据。

#### 3-1-1：锯齿星形物与折返

证据：[00:20–00:30](https://www.bilibili.com/video/BV1JpuE6kErU/?t=20)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：两条交错长板形成三层路线；右下门，各层星形锯齿物。

**可见机关变化**：星形物沿板边和空中换位；中层原凸点转到下缘；底层新增小凸点。

**录像路线**：
1. 上层向左换到中层
2. 中层向右再下降
3. 底层向右绕星形物到门方向。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-1-2：虚线竖梯与星形物

证据：[00:40–00:50](https://www.bilibili.com/video/BV1JpuE6kErU/?t=40)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上部长板左端有下垂柱；柱左侧虚线短梯；右下门。

**可见机关变化**：星形物在左侧梯间、地面上空移动；地面中央新增方凸块。

**录像路线**：
1. 沿上板向左
2. 从柱左侧梯间下降
3. 底部向右绕星形物及方凸块。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-1-3：长板与移门

证据：[00:55–01:00](https://www.bilibili.com/video/BV1JpuE6kErU/?t=55)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：中央长板横贯房间，初始右端门；上下星形物。

**可见机关变化**：门由右端板面转到左下空中；板面少量凸点换位。

**录像路线**：
1. 先沿中央板向右
2. 门换到左下后需折返/下降，完整末段未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-1-4：虚线长台转到底台

证据：[01:10–01:15](https://www.bilibili.com/video/BV1JpuE6kErU/?t=70)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上部虚线长台两处下垂小块；底部三短实台，门在右侧壁。

**可见机关变化**：底左台上出现三枚星形物；空中星形物持续换位。

**录像路线**：
1. 从上方虚线台下降至中央底台
2. 向右门短落点移动，最后跳跃未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-1-5：星形物阵与圆形物

证据：[01:25–01:35](https://www.bilibili.com/video/BV1JpuE6kErU/?t=85)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：三排横列星形物，左右各一独立小台；门在右中。

**可见机关变化**：中排个别星形物变成圆形物/环形符号；角色在中排上下改位。

**录像路线**：
1. 穿行中排星形物间隙
2. 从中部转到右側
3. 接近右门。各物碰撞类型未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 3-2-1：开深槽与双门

证据：[01:45–01:50](https://www.bilibili.com/video/BV1JpuE6kErU/?t=105)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：起初单层平地，右门；后底部分成多根高柱。

**可见机关变化**：地面开出三个深槽；左边新增门，右门仍在。

**录像路线**：
1. 初始向右
2. 深槽出现后角色位于左槽上方
3. 哪扇门最终有效、完整路线未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-2-2：柱段消失

证据：[02:00–02:05](https://www.bilibili.com/video/BV1JpuE6kErU/?t=120)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左部细柱与右部长地面，右门。

**可见机关变化**：原右长地面大段消失，仅门前一根细柱和门台保留。

**录像路线**：
1. 从左细柱跨向右侧
2. 最终到右门狭台附近。中间移动输入未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-2-3：深槽与左门升高

证据：[02:09–02:13](https://www.bilibili.com/video/BV1JpuE6kErU/?t=129)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左门，右部两深槽与一中央宽柱；起初右槽上方角色。

**可见机关变化**：中央/右部凸柱出现，左部空中新增小方块；左门平台升高，平台右边长刺；133秒门呈条纹。

**录像路线**：
1. 从右槽上方到中央凸柱
2. 向左跨槽到左长台
3. 门台升高后从其右側绕刺到左门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-2-4：浮台与深槽变形

证据：[02:20–02:30](https://www.bilibili.com/video/BV1JpuE6kErU/?t=140)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：下部三个深槽，中上三短浮台；右下门。

**可见机关变化**：地面凸柱移位，最右门前伸出高窄柱；中上台基本保留。

**录像路线**：
1. 沿底部各分段向右跨槽
2. 利用浮台/凸柱调整落点
3. 最后到右门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-2-5：阶梯裂成细柱

证据：[02:35–02:45](https://www.bilibili.com/video/BV1JpuE6kErU/?t=155)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左上门，向右下逐级下降的大阶梯。

**可见机关变化**：原阶梯裂成多根由左高到右低的细柱。

**录像路线**：
1. 从右低侧向左高侧逐柱跳升
2. 到左侧最高门柱附近。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-3-1：双层通道开口

证据：[03:00–03:05](https://www.bilibili.com/video/BV1JpuE6kErU/?t=180)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上层长通道，中墙下层左门。

**可见机关变化**：上层中墙出现窄竖开口，小凸点转到开口边缘。

**录像路线**：
1. 上层向右到新开口
2. 经开口下降后向左门移动，下降末段未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-3-2：刺通道与左墙破口

证据：[03:15–03:25](https://www.bilibili.com/video/BV1JpuE6kErU/?t=195)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：右侧上下层接口；上通道右部三刺，下层左门。

**可见机关变化**：下层左侧墙出现破口，左门在样本后不再可见。

**录像路线**：
1. 上层从左向右
2. 绕刺到右接口下降
3. 下层向左到门原位置/破口处，最终判定未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-3-3：满刺折返道

证据：[03:30–03:40](https://www.bilibili.com/video/BV1JpuE6kErU/?t=210)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上部长道，右侧三层短道，右下门台。

**可见机关变化**：右侧各层地面从少量刺变成满刺，又局部留下安全缺口。

**录像路线**：
1. 由上层向右
2. 沿右部短道折返下降并对齐安全缺口
3. 到右下门前。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-3-4：两板与右虚线梯

证据：[03:45–04:00](https://www.bilibili.com/video/BV1JpuE6kErU/?t=225)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上部长板右门；下部长板，右侧虚线竖梯。

**可见机关变化**：上板左部裂开；下板两端凸起；门平台下缘出现凸点。

**录像路线**：
1. 从上板左裂口下降
2. 沿下板向右
3. 沿右侧虚线梯升回上板门附近。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-3-5：三板变刺与圆形物

证据：[04:05–04:20](https://www.bilibili.com/video/BV1JpuE6kErU/?t=245)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：三层长板，上中门；中层左凸块，下层右圆形锯齿物。

**可见机关变化**：下板大段长刺，右側出现短刺台；245秒角色碎片；260秒上下边界显示巨齿。

**录像路线**：
1. 重试后角色在中层左部
2. 随后到右下短台附近
3. 上门最终路线未覆盖，不能将巨齿画面记成功。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在读取圆形物的变化与落点，外观不能直接说明其碰撞属性；具体难度未测。

#### 3-4-1：刺地面与高凸块

证据：[04:27–04:34](https://www.bilibili.com/video/BV1JpuE6kErU/?t=267)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：长地面右门；地面密集刺段、中央高阶梯凸块。

**可见机关变化**：高阶梯顶满刺；其他地面刺间留短安全隙；274秒右门呈条纹。

**录像路线**：
1. 从左侧小凸柱跨刺到中央凸柱
2. 经过右高阶梯顶附近
3. 落到门左短安全隙再向右门。高阶梯刺碰撞分区未测。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-4-2：折返楼梯长刺

证据：[04:40–04:55](https://www.bilibili.com/video/BV1JpuE6kErU/?t=280)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：下右起点，多层左右交错短廊，上右门。

**可见机关变化**：由下到上各层陆续长满刺，最上板左部开缺口；295秒巨齿边界。

**录像路线**：
1. 从右下逐层左右折返上升
2. 绕新刺和上板缺口
3. 末段未覆盖，巨齿画面不算过关。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-4-3：底刺与短台连接

证据：[05:00–05:10](https://www.bilibili.com/video/BV1JpuE6kErU/?t=300)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：地面右门，头顶一列间隔短台。

**可见机关变化**：地面小刺换位；上方短台从分段变为一条长板。

**录像路线**：
1. 从地面跃到短台高度
2. 向右跨台
3. 连接成板后到右门附近。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-4-4：四处地刺与新深缝

证据：[05:13–05:19](https://www.bilibili.com/video/BV1JpuE6kErU/?t=313)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：长地面右门，四组间隔三刺。

**可见机关变化**：315秒地面左側开深缝，门前也长出一小刺点；319秒门呈条纹。

**录像路线**：
1. 向右依次跨地刺
2. 在新深缝出现后继续右行
3. 最后绕门前新刺到右门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-4-5：深坑填平

证据：[05:25–05:30](https://www.bilibili.com/video/BV1JpuE6kErU/?t=325)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左右高台，右门；中央大深坑底有多段刺。

**可见机关变化**：中央深坑整体升高/填平到两侧同高，仍留一组刺。

**录像路线**：
1. 先到中央坑底安全隙
2. 地面升高后向右跨剩余刺到门方向。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-5-1：裂缝与移柱

证据：[05:40–05:55](https://www.bilibili.com/video/BV1JpuE6kErU/?t=340)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左起点右门，中央窄深缝。

**可见机关变化**：缝左右先各竖高柱；柱向外移，缝宽也改变；355秒上下巨齿。

**录像路线**：
1. 向中央缝右侧跳
2. 柱移后角色又在左侧
3. 成功路线未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-5-2：分段平台单帧

证据：[06:00–06:00](https://www.bilibili.com/video/BV1JpuE6kErU/?t=360)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：同高五段宽短台，最右门；底部空区。

**可见机关变化**：单帧不支持机关时序。

**录像路线**：
1. 角色位于中央短台
2. 继续向右跨缝的完整输入未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-5-3：斜小块与悬柱

证据：[06:10–06:20](https://www.bilibili.com/video/BV1JpuE6kErU/?t=370)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上垂多根柱，中部数组斜向小方块阶梯；底部长板左门。

**可见机关变化**：悬柱及小块连接轮廓改变；下板中部小凸点换位。

**录像路线**：
1. 从右中斜小块向左转移
2. 绕柱底开口
3. 到左侧底门方向。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-5-4：低顶压下

证据：[06:25–06:30](https://www.bilibili.com/video/BV1JpuE6kErU/?t=385)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：右门在底部长地面末端下凹槽；地面中央小凸点。

**可见机关变化**：385秒上方开阔；390秒顶壁降到低通道，仅容角色高度附近。

**录像路线**：
1. 向右跨中央小凸点
2. 低顶降下后沿窄通道到右门方向。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-5-5：双板刺道与柱连接

证据：[06:40–06:45](https://www.bilibili.com/video/BV1JpuE6kErU/?t=400)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上下两长板，下板右门；下板几组地刺。

**可见机关变化**：上板中央向下伸柱连接下板；门前小凸点与刺变化。

**录像路线**：
1. 从下板左部向右
2. 绕地刺和后出现中央柱
3. 末帧到右门。跨柱输入未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-6-1：可移动承载台

证据：[06:55–07:05](https://www.bilibili.com/video/BV1JpuE6kErU/?t=415)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：空中一列小方块，左部宽台，右门在独立极窄台。

**可见机关变化**：宽承载台从左移动到中再到右；右端台顶后长三刺。

**录像路线**：
1. 站在宽台上随其向右
2. 到右端后避开台顶刺并转向门台。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-6-2：移动台穿阶梯通道

证据：[07:10–07:25](https://www.bilibili.com/video/BV1JpuE6kErU/?t=430)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左右两段倒阶梯顶与正阶梯底组成斜通路；左门，右起始移动台。

**可见机关变化**：承载台从右向左穿过两组阶梯，阶梯底形状也变化。

**录像路线**：
1. 站在移动台上向左
2. 在右、左斜通路内换高度/落点
3. 到左門短台方向。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-6-3：移动台与新增方块

证据：[07:35–07:40](https://www.bilibili.com/video/BV1JpuE6kErU/?t=455)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：右门独立小台；中部宽承载台，左边孤立方块。

**可见机关变化**：承载台向右移动，中左出现折角短块。

**录像路线**：
1. 随承载台从中左到中部
2. 后续转向右门的末段未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-6-4：移动台与悬柱底刺

证据：[07:50–08:10](https://www.bilibili.com/video/BV1JpuE6kErU/?t=470)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上垂三根宽柱，底边带刺；右高门凹台；中央下部承载台。

**可见机关变化**：承载台向右并下降；右门凹台下侧接口开口。

**录像路线**：
1. 随台由左向右
2. 在悬柱底刺下保持落点
3. 到右侧后向右高门转移，最后上升未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-6-5：满刺房升降台

证据：[08:15–08:35](https://www.bilibili.com/video/BV1JpuE6kErU/?t=495)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：底边满刺，右上门；中央承载台。

**可见机关变化**：三根细刺顶柱从底部长起；承载台左右移动并上升，台中央有时长刺；侧壁出现凸点。

**录像路线**：
1. 随台从中到右再左
2. 避开台中刺
3. 台升到顶部后随其向右门移动。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-7-1：斜坡滚动物

证据：[08:50–08:55](https://www.bilibili.com/video/BV1JpuE6kErU/?t=530)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左低至右高连续斜坡，右高门。

**可见机关变化**：大圆形物从右上落至坡面，多枚圆物沿坡下降。

**录像路线**：
1. 沿斜坡向右上
2. 绕下落/滚动圆物，末段未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-7-2：尖山消失

证据：[09:00–09:05](https://www.bilibili.com/video/BV1JpuE6kErU/?t=540)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：长地面右门，中央双尖山。

**可见机关变化**：中央山在545秒消失，地面变为平直。

**录像路线**：
1. 先从左侧沿山坡上升
2. 山消失后继续向右门，门接触未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-7-3：斜道刺顶

证据：[09:10–09:15](https://www.bilibili.com/video/BV1JpuE6kErU/?t=550)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：中央高山，山两侧斜道净高有限；左低起点右低门。

**可见机关变化**：两侧斜顶长刺，山顶横道上缘也出现小竖刺柱。

**录像路线**：
1. 沿左坡上升
2. 穿过山顶低道
3. 沿右坡下降至右门方向。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-7-4：多山改变与地刺

证据：[09:20–09:25](https://www.bilibili.com/video/BV1JpuE6kErU/?t=560)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：四个小三角山，门在左，起点右。

**可见机关变化**：中间部分山消失；右側山间长刺。

**录像路线**：
1. 从右向左跨山
2. 利用消失后的平段继续左行，完整进门未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-7-5：锯齿通道与换门

证据：[09:35–09:40](https://www.bilibili.com/video/BV1JpuE6kErU/?t=575)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上下锯齿山面之间的窄横道，初始右门。

**可见机关变化**：门从右下换到左下；上下锯齿面仍保持交错。

**录像路线**：
1. 从中央通道向右
2. 门换左侧后折返向左穿锯齿间隙。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

### 6.2 旧版末关：两个独立作者的画面对照

2025-08-11手机录屏10–50秒与2026录播09:54–10:30显示相同斜坡、环形危险物、折返通道、虚线竖板与伸长末门走廊。旧版地图可见7个普通门及一个大型末门；新版完成此末门后出现第9门。这证实旧末关和新增段需要分开编号，不能把8-final写成Boss清怪房。[独立录像S9](sources.md#s9)

#### 3-8-final：旧版连续最终路线

证据：[09:54–10:30](https://www.bilibili.com/video/BV1JpuE6kErU/?t=594)。适用版本：2025-08-11移动端录屏与2026年三章录播互证；版本号均未显示。

**相对布局**：斜坡顶端接环形红色星状危险物，中间阶梯；右侧多层折返长通道，末端有门和变形长走廊。

**可见机关变化**：镜头横向跟随。经过环形物后阶梯有刺；折返通道后虚线竖板附近有圆形物；靠近初始末门后长走廊伸展并在右端出现另一扇门。

**录像路线**：
1. 爬斜坡
2. 跨过环形星状物到右阶梯
3. 跨浮台进入右侧上通道
4. 向右再折返向左到下通道
5. 绕虚线竖板上到门边
6. 继续向右穿过伸出的长廊
7. 跨末端新坑进入右门。

**过关判定**：到初始末门后继续经过伸长走廊，跨右端新坑进入右门；两位作者画面均显示这一流程，碰撞阈值未测。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

### 6.3 新增第9–16门：已观察路线

这40条与旧末关分离保存。第10门多角色、第12门方形物、第14门倾斜运动和第15门特殊画面均保留独立机制；控制方式和内部参数未测。

#### 3-9-1：新增段：方向/场景变化

证据：[10:42–10:50](https://www.bilibili.com/video/BV1JpuE6kErU/?t=642)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上下两层长地面，中部各有刺；门在左下。

**可见机关变化**：上层向右到边缘后下到下层。

**录像路线**：
1. 先在上层向右跨刺
2. 右端下降
3. 在下层折返向左跨刺到左门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-9-2：新增段：方向/场景变化

证据：[11:00–11:10](https://www.bilibili.com/video/BV1JpuE6kErU/?t=660)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：大房间底部长台伸向右墙，门在右下凹槽。

**可见机关变化**：靠近终点时长台右部缩短，门前落点改变。

**录像路线**：
1. 从上方/中部向右
2. 随底台变化下降到右下凹槽门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-9-3：新增段：方向/场景变化

证据：[11:15–11:30](https://www.bilibili.com/video/BV1JpuE6kErU/?t=675)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：底部中间是门和弹簧状竖格；上方左右移动浮台，两侧墙有短突起。

**可见机关变化**：中间门上方格栅从完整变为打开，角色从上方浮台落到中央门。

**录像路线**：
1. 先在左右墙和上方浮台间移动
2. 待门上方格栅改变后下降到中间门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-9-4：新增段：方向/场景变化

证据：[11:35–11:53](https://www.bilibili.com/video/BV1JpuE6kErU/?t=695)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：中央悬空长台，底面有刺，门初始在长台右端。

**可见机关变化**：长台与门左右位置改变；门可移到左端，台底刺数量/位置有改变。

**录像路线**：
1. 在平台下方安全地面调整
2. 借空中位移绕到平台右上附近
3. 门换到左端后返回下方并向左
4. 绕左台边到左门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-9-5：新增段：方向/场景变化

证据：[11:57–12:11](https://www.bilibili.com/video/BV1JpuE6kErU/?t=717)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：两道垂直隔墙，中间与两侧散布虚线短台；右侧有两块实台；门先在左上，719至725秒换到右上，727秒又回左上。

**可见机关变化**：角色在左右虚线台之间快速改位；门反复换边。727秒到左门下方，729秒出现过渡危险物画面，731秒已回地图。

**录像路线**：
1. 从右側实台转到中间虚线台
2. 再到右边虚线台追随右门
3. 门回左侧后转到左门下的虚线台
4. 进入末段后返回地图。确切传送/换位输入未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-10-1：多角色折返通道

证据：[12:20–12:25](https://www.bilibili.com/video/BV1JpuE6kErU/?t=740)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：四层交错长道，右中门；四个角色分别在不同层。

**可见机关变化**：右部多层圆物同时出现后消失；各层新增地刺/凸块，角色位移方向一致。

**录像路线**：
1. 可见多角色同时向右
2. 完整换层顺序未覆盖。角色同步控制、哪一角色决定进门均未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-10-2：多角色合流与换层

证据：[12:30–12:40](https://www.bilibili.com/video/BV1JpuE6kErU/?t=750)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上部短块列接右长台；中部长道左部刺；底部长道左门。

**可见机关变化**：三个上层角色转成四个中层/底层角色；底板中部新增缺口及刺，右侧出现旋转物。

**录像路线**：
1. 多个角色从上到中再到底层
2. 绕新增缺口
3. 向左底门方向，角色合流判定未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-10-3：对称迷宫多角色

证据：[12:45–12:55](https://www.bilibili.com/video/BV1JpuE6kErU/?t=765)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左右对称三层短廊，中央竖隔墙；底中门，底部方形面孔物。

**可见机关变化**：左右角色同时在镜像中层出现；底部方形物移至两边；圆物在中层换位。

**录像路线**：
1. 从上部两側下降至中层
2. 向中央门两側底通道移动，最终进门未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-10-4：角色分裂与双层绕行

证据：[13:00–13:15](https://www.bilibili.com/video/BV1JpuE6kErU/?t=780)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上部长板两处凸柱，左下门；中部圆物。

**可见机关变化**：一个角色变成多个同排角色；到右侧后部分角色下降；门前下地面开深槽。

**录像路线**：
1. 沿上板向右绕圆物
2. 从右接口下降
3. 底层需向左折返跨门前新槽，完整成功未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-10-5：五竖井同步角色

证据：[13:20–13:25](https://www.bilibili.com/video/BV1JpuE6kErU/?t=800)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：五个相似窄竖井，顶部侧刺；五个角色各在一井，最右井底门。

**可见机关变化**：部分井底新增方块；角色不同时到达井底；门由井底内转到外下方。

**录像路线**：
1. 各角色下降并调整井底落点
2. 最右角色接近下方门，其他角色对成功的作用未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-11-1：窄横板消失凸块

证据：[13:35–13:50](https://www.bilibili.com/video/BV1JpuE6kErU/?t=815)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：横板左侧旋转物，右门后显露；板中一个小凸柱。

**可见机关变化**：凸柱先从地面移到空中，再消失；左旋转物位置基本保持。

**录像路线**：
1. 在板上由左向右跨/绕凸块
2. 门显露后继续向右。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-11-2：低顶与倒挂

证据：[13:55–14:10](https://www.bilibili.com/video/BV1JpuE6kErU/?t=835)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：窄横廊，左壁有成列旋转物；地面右部小柱。

**可见机关变化**：顶壁两处下垂柱；845秒角色倒挂于顶壁，850秒又在地面左端。

**录像路线**：
1. 可见地面向左、顶壁倒挂改位、再回地面
2. 门位置、重力切换输入与成功未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-11-3：极低廊刺段与换门

证据：[14:20–14:35](https://www.bilibili.com/video/BV1JpuE6kErU/?t=860)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：居中极矮横廊，初始右门，廊底右部刺。

**可见机关变化**：廊底左右先后长刺；门换到左侧；右中出现圆形物。

**录像路线**：
1. 绕右刺后向左
2. 左门出现后沿低廊折返
3. 圆物附近继续左行。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-11-4：上下边界改位

证据：[14:40–14:55](https://www.bilibili.com/video/BV1JpuE6kErU/?t=880)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：上下两空房隔一窄横板，上房右门后显露。

**可见机关变化**：角色在上板地面与下房顶面倒挂改位；上下板缘先后长刺；880秒含碎片。

**录像路线**：
1. 从上房移到下房顶面后向左
2. 随后需返回上房右门，输入和末段未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-11-5：地刺、圆物与末门

证据：[15:05–15:25](https://www.bilibili.com/video/BV1JpuE6kErU/?t=905)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：底部平地，开始无门；几个小刺点。

**可见机关变化**：刺点换位、圆物出现后消失；920秒地面小凸点，925秒右门显露且门后长刺。

**录像路线**：
1. 沿地面左右调整以绕变化刺点和圆物
2. 右门显露后转向右门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-12-1：方形物与满刺折返

证据：[15:40–15:50](https://www.bilibili.com/video/BV1JpuE6kErU/?t=940)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：三层折返长道，右上门；上方窄竖接口，方形面孔物。

**可见机关变化**：中下道长满刺；方形物从下右、顶接口转到上道右端。

**录像路线**：
1. 可见角色从下右到左上再到右门台
2. 方形物承载/传送/重试的具体关系未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-12-2：方形物、虚线梯与门栅

证据：[15:55–16:20](https://www.bilibili.com/video/BV1JpuE6kErU/?t=955)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：右侧四层短台与虚线竖梯，右下门盒左栅；地面方形面孔物。

**可见机关变化**：方形物在地面左右移动；虚线梯缩短；门盒栅逐渐打开，980秒门呈条纹。

**录像路线**：
1. 在方形物附近调整落点
2. 沿右虚线梯上行后下降
3. 栅打开后到右下门。重复地面段不能直接当连续路线。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-12-3：成排方形物下落

证据：[16:25–16:30](https://www.bilibili.com/video/BV1JpuE6kErU/?t=985)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左右高台，右门；中央下方一排面孔方块及长板。

**可见机关变化**：990秒长板和大部分方块消失，余下几个方块散在空中，角色未见。

**录像路线**：
1. 985秒角色在左台
2. 跨中央排方块的成功操作未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-12-4：巨大方形物上升

证据：[16:35–16:55](https://www.bilibili.com/video/BV1JpuE6kErU/?t=995)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左右错层短台，右上门；底部中央面孔方形物。

**可见机关变化**：底地面长刺；方形物快速变大并上升占据中央空区；顶部也长刺；角色可见在其顶面。

**录像路线**：
1. 先站在小方形物上
2. 随其变大/升高调整落点
3. 转入右短台，再升到右上门附近。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-12-5：方形物与横板消失

证据：[17:05–17:25](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1025)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：三层折返长道，左下门；各层方形面孔物。

**可见机关变化**：中板消失后底部新增极薄板；方形物在上下通道改位。

**录像路线**：
1. 沿中层向右
2. 从右接口下降到底层
3. 沿底层向左，绕方形物
4. 薄板出现后从其附近继续左门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-13-1：升降方台与卷动刺廊

证据：[17:35–17:55](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1055)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：起初两侧阶梯围成底部刺谷，中部小承载台；后接多层刺廊，左侧末门。

**可见机关变化**：镜头跟随下行；承载台反复升降，刺顶与侧廊展开；最后右側旋转物升起，门在左壁小台。

**录像路线**：
1. 站在小台上随其下降
2. 绕刺廊转到右侧
3. 再随台/墙边落点转向左壁门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-13-2：圆物阵扩张

证据：[18:00–18:15](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1080)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：中上小台，空中一排圆形锯齿物；右下门后显露。

**可见机关变化**：圆物变成上下多排并扩张；小台退出视野；镜头向下跟随。

**录像路线**：
1. 从小台下降穿多排圆物间隙
2. 在圆物扩张后继续到右下门方向。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-13-3：左壁圆物梯

证据：[18:20–18:35](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1100)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左高起点，右下壁门；中部空区宽。

**可见机关变化**：左侧小圆物竖列出现后消失；中央一枚圆物在末段出现。

**录像路线**：
1. 沿左壁下降
2. 利用左側圆物附近改位向右横穿
3. 绕中央圆物到右门方向。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-13-4：阶梯斜刺道

证据：[18:45–18:50](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1125)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：斜向阶梯通道，两側大块之间的窄空隙；一侧阶梯边长刺。

**可见机关变化**：镜头跟随下行，刺侧由画面右侧转到左侧；可能房间段落/改向，输入未核实。

**录像路线**：
1. 沿阶梯斜道下行并保持在无刺边缘附近
2. 末门未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-13-5：框形台与竖缝

证据：[19:00–19:15](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1140)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：先两组门框形大台，中部竖缝；后多层横板及中央窄井。

**可见机关变化**：镜头下行；底部空间变窄为竖井；1155秒门倒挂在画面顶部中央。

**录像路线**：
1. 从右框侧下降
2. 沿中央竖缝继续向下
3. 最终倒挂门的进入过程未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-14-1：两侧刺墙与改位台

证据：[19:30–19:55](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1170)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：左右边墙满刺，中间空房；两根窄竖台靠两边，门在右台内侧后显露。

**可见机关变化**：左右台上下改位；左台内侧长刺；角色在空中和地面之间多次改位。

**录像路线**：
1. 跟随两台高度变化左右调整
2. 门显露在右台后到右台方向，完整输入未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-14-2：八边形房与旋转星形物

证据：[20:05–20:15](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1205)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：居中八边形空房，无可见门；角色朝向倾斜。

**可见机关变化**：小三角、星形物先出现；随后四个大型旋转物分居上、下、左、右。

**录像路线**：
1. 角色在房中持续倾斜改位
2. 胜利、门位置及控制方式未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-14-3：多星形物扩张

证据：[20:25–20:35](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1225)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：矩形空房，无可见门，角色倾斜。

**可见机关变化**：多枚星形物四处换位、尺寸增加，部分在边缘被裁切。

**录像路线**：
1. 在房内向下右等方向绕星形物
2. 成功条件和完整控制输入未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-14-4：倾斜角色绕复杂几何

证据：[20:40–21:10](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1240)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：多根悬柱、零散凸台和侧刺，右下门位于窄竖道底。

**可见机关变化**：中央悬台伸长连接，右竖道通路打开；竖道左右刺交错长出。

**录像路线**：
1. 由左空区绕中央凸台
2. 向右上穿新开的通路
3. 进入右竖道，绕两侧刺下降到门附近。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-14-5：砖墙逐块消失

证据：[21:15–21:25](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1275)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：底边满刺，中央下方小台；顶部多层砖块挡住倒挂门。

**可见机关变化**：顶部砖块逐块消失；小台在下方左右改位。

**录像路线**：
1. 利用小台附近反复上升
2. 绕剩余砖块
3. 到顶部倒挂门附近。砖块触发方式未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-15-1：小房、倒挂与换门

证据：[21:35–21:55](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1295)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：低矮小房，右门；地面中央深竖缝。

**可见机关变化**：角色倒挂到顶面；门从右换到左，1315秒又见右部条纹门；地刺点换位。

**录像路线**：
1. 沿顶面跨过地面深缝
2. 门换位后调整左右方向
3. 门重换与最终接触过程未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-15-2：小房地刺与刺墙

证据：[22:00–22:05](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1320)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：低矮小房，左门；右壁满刺。

**可见机关变化**：左门继续左移至边界；地面中左长刺，右侧地面伸出高刺栅。

**录像路线**：
1. 从中右向左
2. 绕新地刺到左门方向，最后接触未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-15-3：无台空房

证据：[22:15–22:25](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1335)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：纯色空房，门悬在右中；无可见地面/平台。

**可见机关变化**：角色由门下方移动至左上再右上；未见落地。

**录像路线**：
1. 在空中持续调整位置
2. 如何进入右中门、是否隐藏几何及输入未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-15-4：小房遮挡与场景重组

证据：[22:35–22:55](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1355)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：低矮房初始右门、顶刺；后底部也长刺，左右分成两狭空区。

**可见机关变化**：黑色长线/块出现在角色附近；中央大段变实墙；后左下旋转物群，右侧阶梯细路。

**录像路线**：
1. 可见角色/黑形由左向右改位
2. 最终需沿右阶梯细路到门位置，实际角色形态与成功输入未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-15-5：袋形落物与换门

证据：[23:00–23:10](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1380)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：宽空房，左下门；右上边界小凸台。

**可见机关变化**：上边密排袋形物，下落后消失；门由左下换到右下。

**录像路线**：
1. 从右上向左下降
2. 绕落物后门换右侧，需向右下新门，完整进入未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-16-1：无显刺折返廊

证据：[23:25–23:45](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1405)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：三层横廊，右上门；左下有階梯轮廓。

**可见机关变化**：未见显著新刺；角色绕右端转上中层，最后在左上墙面附近又改位到门前。

**录像路线**：
1. 下层向左经接口到中层
2. 中层向右再到上层
3. 上层向右进门方向。边界连接/改位方式未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-16-2：虚线梯与长板重组

证据：[23:50–24:20](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1430)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：下部长板，右虚线梯；后出现三层长板，上右门。

**可见机关变化**：各板长度和门位置改变；左侧新增虚线梯；1460秒门呈条纹。

**录像路线**：
1. 从下层经右梯上行
2. 中层左右折返
3. 最后由左梯升到上层，沿板向右门。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-16-3：卷动竖井方台

证据：[24:25–24:35](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1465)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：窄竖井内多个方形短台，顶面细杆/虚线；门在上中窄壁盒。

**可见机关变化**：镜头随角色上行；短台高度、侧边小落点随段落展开。

**录像路线**：
1. 逐台向上
2. 借左右侧落点转向中央门盒
3. 门附近最终接触未覆盖。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-16-4：双柱竖梯与符号

证据：[24:45–25:10](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1485)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：两根贯穿高度的长柱，外侧各虚线竖梯；多个螺旋方符号；末段上中门。

**可见机关变化**：角色从中央缝到右梯再到左梯快速改位；粒子可见；顶端柱缩短并形成门台。

**录像路线**：
1. 沿中央井下降/上行改位
2. 借右側及左側虚线梯和符号附近调整
3. 到上部门台，再绕到上侧门。符号输入未核实。

**过关判定**：未核实；条目仅记录可见路线，部分片段不含完整进门或转场。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。

#### 3-16-5：长卷动综合路线

证据：[25:15–26:45](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1515)。适用版本：录像未显示版本号；不能直接映射中文渠道包1.33.0。

**相对布局**：始段小阶梯、高柱与顶部短台；后刺少的斜阶梯、悬柱、方形浮台、虚线梯、多层折返廊；右末门。

**可见机关变化**：镜头持续跟随；几何依次重组，方形面孔物沿长廊改位；1600秒右門显露，1605秒作者字幕标雷霆声音，未独立听测。

**录像路线**：
1. 从下左逐柱向右上
2. 沿上部短台折返到虚线梯
3. 经斜阶梯和悬柱段
4. 逐方台换层
5. 长廊左右折返并绕方形物
6. 过散方块上行至右上末门。1610秒转蓝天环境。

**过关判定**：1600秒右侧末门显露，1605秒角色/门退出画面，1610秒进入蓝天环境；碰撞阈值、通关输入未核实。

**失败、重试与输入限制**：危险物实际碰撞分区、死亡阈值、重试保留项、短时按键均未核实；不能套用旧稿的统一死亡规则。

**难度与设计意图（分析）**：
难点在观察目标或平台变化后修改路线；这是设计分析，具体难度未测。


## 7. 钥匙、秘密结局与附加地图

第一章录像19:20是普通结尾与第二部入口，钥匙1/5；20:20–21:00演示15-5相关第五把钥匙及5/5地图；21:20显示庆祝画面；其后还演示不同门序/隐藏路线。所有隐藏房间的数量、入口与流程仍未穷尽。五把钥匙的位置说法1-4、4-5、7-5、13-1、15-5保留为攻略线索，不冒充本轮全部实测。

本次把录像中附加地图的五门组、特殊入口、庆祝房和隐藏长路线分别记录。以下编号只是录像观察段，不是原作官方编号，也不并入222个普通关工作槽位。未覆盖的关卡边界、解锁条件与正确门序继续保留未知。

#### 钥匙线索 1-1-4

证据：[录像1170–1175秒](https://www.bilibili.com/video/BV1gzGA64EvM/?t=1170)。

作者字幕第一把在1-4；1175秒显示该门片段并声明是剪辑，起始已有1/5。采集动作未覆盖。

#### 钥匙线索 1-4-5

证据：[录像1175–1180秒](https://www.bilibili.com/video/BV1gzGA64EvM/?t=1175)。

1175秒HUD1/5，1180秒2/5；画面从右门改为左侧开大腔，具体拾取位置和输入在5秒间隙。

#### 钥匙线索 1-7-5

证据：[录像1185–1205秒](https://www.bilibili.com/video/BV1gzGA64EvM/?t=1185)。

作者字幕第三把在7-5并要往回走；角色先到右门附近再向左回到中央短台；1205秒地图3/5。钥匙出现时刻待密集帧核实。

#### 钥匙线索 1-13-1

证据：[录像1205–1220秒](https://www.bilibili.com/video/BV1gzGA64EvM/?t=1205)。

字幕第四把在13-1；角色上方先倒挂再向右过短台；1220秒地图4/5。拾取与重力输入未覆盖。

#### 钥匙线索 1-15-5

证据：[录像1220–1260秒](https://www.bilibili.com/video/BV1gzGA64EvM/?t=1220)。

字幕第五把在15-5；多层虚线接口折返，1255秒门右前地面开窄缝并出现细柱，1260秒地图5/5。精确钥匙接触动作待核实。

#### extra-1-bonus-A-1：横隔板换门

证据：[录像1290–1300秒](https://www.bilibili.com/video/BV1gzGA64EvM/?t=1290)。编号仅供追踪观察段。

**相对布局**：居中矩形房间，中间横隔板由左伸到右前，初始门在板上中部。

**可见变化**：门移到右下；中央板缩短露出右接口；1300秒角色和门不见。

**录像路线**：先在隔板上靠初门；从右接口下降，到右下新门方向。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-1-bonus-A-2：折角竖道

证据：[录像1310–1315秒](https://www.bilibili.com/video/BV1gzGA64EvM/?t=1310)。编号仅供追踪观察段。

**相对布局**：左上横道门，中央下接折角竖道和右下大空房。

**可见变化**：门由左上消失；中央竖道接口由窄到宽，角色未在1315秒可见。

**录像路线**：可见从门右边向下转移；正确门的后续位置、完整解法未覆盖。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-1-bonus-A-3：深槽多门

证据：[录像1325–1330秒](https://www.bilibili.com/video/BV1gzGA64EvM/?t=1325)。编号仅供追踪观察段。

**相对布局**：左右门台，中间三深槽细柱，起初高门悬空。

**可见变化**：门由高处转到底部柱顶；1330秒出现三扇门，右側有碎片。

**录像路线**：沿中央柱顶向右；多个门出现后发生死亡，正确门和成功过程未核实。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-1-bonus-A-4：上下移台与多门

证据：[录像1345–1360秒](https://www.bilibili.com/video/BV1gzGA64EvM/?t=1345)。编号仅供追踪观察段。

**相对布局**：左下宽地台、右空中横台；初始右高门。

**可见变化**：右横台下降；底部先两门再一门，最后又见两门；上台门保持可见。

**录像路线**：从下台向右上台移动；最终1360秒在上台门左側，真假门规则未核实。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-1-bonus-A-5：门连接多个房间

证据：[录像1370–1385秒](https://www.bilibili.com/video/BV1gzGA64EvM/?t=1370)。编号仅供追踪观察段。

**相对布局**：开始上下两个互不相连的横房，顶部两门；下房出现碎片。

**可见变化**：随后增加中、下房、倒挂门；1385秒左边新增十字形房间，多扇门连接各房。

**录像路线**：角色从下方到中房，再转到上方右房末门；房间转换是否触门触发、准确门序未核实。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-1-secret-entry-1：五钥匙庆祝房

证据：[录像1260–1280秒](https://www.bilibili.com/video/BV1gzGA64EvM/?t=1260)。编号仅供追踪观察段。

**相对布局**：地图钥匙5/5；普通结尾房左侧第二部入口，右侧彩色门。

**可见变化**：1260秒地图5/5；1270秒结尾房，1275秒庆祝房出现黑板、树、云和右屋形门；黑板英文You did it, you're free。

**录像路线**：进入结尾房右侧彩色门后转至庆祝房；5/5是录像状态，缺少少钥匙对照，不能证明充分必要条件。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-1-secret-entry-2：庆祝房隐藏门入口

证据：[录像1395–1425秒](https://www.bilibili.com/video/BV1gzGA64EvM/?t=1395)。编号仅供追踪观察段。

**相对布局**：五钥匙、旗帜5/5的地图；结尾房到庆祝房右侧屋形门。

**可见变化**：1410秒作者字幕需要特殊条件；1415–1420秒字幕从这里跳到空气墙并解锁隐藏门；1425秒角色在右屋形门前。

**录像路线**：重入普通结尾右门；在庆祝房向右跳上字幕所称空气墙，再到屋形门；空气墙坐标/隐藏门解锁精确条件未核实。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-1-secret-route-1：绿色长隐藏路线

证据：[录像1430–1455秒](https://www.bilibili.com/video/BV1gzGA64EvM/?t=1430)。编号仅供追踪观察段。

**相对布局**：紫底绿几何；深槽细柱列、右上折角通道，后顶刺悬柱、圆形物和右门。

**可见变化**：深槽细柱和悬柱依次改形；巨大圆形物出现；门最后在右侧低凹台。

**录像路线**：沿细柱向右跨槽；绕上方折角通道并下行；穿顶刺悬柱下安全空隙；绕圆形物到右凹门。录像末尾成功转场待补。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-2-bonus-A-1：短廊展开圆物房

证据：[录像1520–1525秒](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1520)。编号仅供追踪观察段。

**相对布局**：左侧狭长横道，末端刺；右部后显露方房，内多个圆形物。

**可见变化**：短廊刺端右侧打开圆物房；末帧角色在右边圆物附近。

**录像路线**：从左短廊向右；进入圆物房绕多枚圆物；门位置和最终判定未覆盖。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-2-bonus-A-2：长板末端深缝

证据：[录像1535–1545秒](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1535)。编号仅供追踪观察段。

**相对布局**：长横板左侧角色和圆形物；右独立门短台。

**可见变化**：圆物消失后长板右端退缩，与门台之间缝扩大；1545秒门呈条纹。

**录像路线**：向右绕圆物；跨扩大缝到右短门台。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-2-bonus-A-3：折角廊持续伸长

证据：[录像1555–1575秒](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1555)。编号仅供追踪观察段。

**相对布局**：初始Z形短廊，后展成长三层折返道。

**可见变化**：末端圆形物不断出现；廊道向右、向下生长，最后底道圆物和小凸物。

**录像路线**：从上左向右；折返到中道再向右下；底道向右绕圆物/小凸物，最终门未覆盖。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-2-bonus-A-4：阶梯裂成细柱

证据：[录像1590–1595秒](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1590)。编号仅供追踪观察段。

**相对布局**：右低起点、左高阶梯；门后在左高台显露。

**可见变化**：阶梯左部开深槽，中央留下高窄柱。

**录像路线**：从右低向左高上升；经中央窄柱到左高门台。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-2-bonus-A-5：圆物房连接再分离

证据：[录像1605–1615秒](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1605)。编号仅供追踪观察段。

**相对布局**：左下矩形小房两圆物、右上小房。

**可见变化**：两房先以底道连接；再分离为左下、右中、右上三房，右部圆物大幅扩大。

**录像路线**：从左下房经新底道到右；随后角色出现在右上房；转移输入、末门和成功未核实。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-2-bonus-B-1：虚线台与移门

证据：[录像1635–1645秒](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1635)。编号仅供追踪观察段。

**相对布局**：左下起台、右高门台；空中两短虚线台。

**可见变化**：门略向右退，空中长实台出现承载角色。

**录像路线**：从左下沿虚线台上升向右；站上新增实台；转向右门，完整末段未覆盖。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-2-bonus-B-2：竖井虚线梯

证据：[录像1655–1660秒](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1655)。编号仅供追踪观察段。

**相对布局**：中央细竖井，顶中门，下方柱；两侧虚线短梯。

**可见变化**：侧墙断开，竖井变成中央长柱和左右短柱，虚线梯向外展开。

**录像路线**：从井内向上；沿展开后的侧虚线梯升到中央柱顶门方向。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-2-bonus-B-3：阶梯转板与高门

证据：[录像1670–1680秒](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1670)。编号仅供追踪观察段。

**相对布局**：中央向左上阶梯、右底门，下方虚线接口。

**可见变化**：阶梯变成旋转斜长板，门改到右高柱，柱左有虚线梯；斜板再消失。

**录像路线**：从下方绕转板；沿右柱左虚线梯升到高门方向。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-2-bonus-B-4：环形框碎成短块

证据：[录像1685–1690秒](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1685)。编号仅供追踪观察段。

**相对布局**：空中小环形实框，角色在内部。

**可见变化**：框拆成数个错层小块，底部孤立柱出现。

**录像路线**：从框内转到上方小块；最终门和通关路线未覆盖。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-2-bonus-B-5：虚线横台转竖梯

证据：[录像1700–1715秒](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1700)。编号仅供追踪观察段。

**相对布局**：下方孤立小台，上中悬空门。

**可见变化**：下方实台变成长虚线横台；随后转成长虚线竖梯，末段门下降且只留少量短台。

**录像路线**：从实台/横台起跳；沿右侧展开竖梯升高；门下降后改向左下门附近。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-2-secret-route-1：紫色长综合路线

证据：[录像1730–1780秒](https://www.bilibili.com/video/BV1wuMQ6qEec/?t=1730)。编号仅供追踪观察段。

**相对布局**：绿底紫平台：先左高台、数个浮台与中门；后折返迷宫、方块阶梯与右侧巨型圆物墙，末门在左。

**可见变化**：初门位置和门台不断改变；迷宫边缘长锯齿轮廓；最后右巨大墙向左下逼近，底部左门后开下通路；作者字幕称有空气墙，未测。

**录像路线**：逐浮台到中门；继续上行绕迷宫，左右折返避锯齿；跨散方块；到左底门但继续下降经新底道向右穿过巨墙下缘。1785秒回主地图，末出口接触未覆盖。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-3-ending-1：蓝天房与待续

证据：[录像1610–1630秒](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1610)。编号仅供追踪观察段。

**相对布局**：明亮山景树云，草地横通道，灰竖槽。

**可见变化**：角色进竖槽后回草地，画面逐渐只剩右側竖条；1625–1630秒双眼画面出现To be continued文字。

**录像路线**：可见先在槽底，再在草地左侧，再在右窄竖条内；是否必须往返以及隐藏判定未核实。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-3-bonus-A-1：底刺谷重组

证据：[录像1650–1660秒](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1650)。编号仅供追踪观察段。

**相对布局**：顶部横道门，下方中间深凹槽。

**可见变化**：左侧变成满刺竖井，右側新深槽；之后底部横隔板上升、门附近形成新的左右台。

**录像路线**：从中央凹槽转向右底安全隙；再上行到门左侧平台，1660秒门呈条纹。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-3-bonus-A-2：竖廊与下门

证据：[录像1670–1675秒](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1670)。编号仅供追踪观察段。

**相对布局**：中央长柱两侧竖廊，左中起点，下部门。

**可见变化**：右边竖廊凸块改变，门从中下转到左下短台。

**录像路线**：从左中向下；绕底部中央长柱转到左下门右边。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-3-bonus-A-3：竖井转横房

证据：[录像1685–1690秒](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1685)。编号仅供追踪观察段。

**相对布局**：狭长竖井，左右少量凸台，顶部右门。

**可见变化**：竖井上段展开为大横房，顶多个凸点，门转到右中凹位。

**录像路线**：沿竖井上升；进入展开横房；向右中门移动，完整进入未覆盖。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-3-bonus-A-4：断板与侧刺井

证据：[录像1700–1705秒](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1700)。编号仅供追踪观察段。

**相对布局**：上横房右门，中央地板开窄井。

**可见变化**：竖井右边展开階梯支路；左右墙长交错侧刺。

**录像路线**：先在右门左侧断板处；下降穿侧刺井并转到右边階梯支路；末门未覆盖。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-3-bonus-A-5：多井迷宫重组

证据：[录像1715–1735秒](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1715)。编号仅供追踪观察段。

**相对布局**：左右数个宽竖井通过横接口连接；右中門。

**可见变化**：中央接道改变，底部出现凸台和刺；右门前竖柱缩短。

**录像路线**：由左中下降，经底部横接口到右井；绕中央刺后上升到右中门；1735秒门呈条纹。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-3-bonus-B-1：斜坡圆物短片段

证据：[录像1755–1755秒](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1755)。编号仅供追踪观察段。

**相对布局**：左低右高斜坡，右高门；坡上三个圆形物，上边三根细杆。

**可见变化**：只见末段样本；圆物轨迹未核实。

**录像路线**：角色在坡右上门下；完整跨圆物输入未覆盖。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-3-bonus-B-2：巨大圆物与门前井

证据：[录像1770–1785秒](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1770)。编号仅供追踪观察段。

**相对布局**：长地面右门，两个小圆物。

**可见变化**：右側巨圆物扩大到贴地；门前开井并生出虚线小台；随后巨圆物消失。

**录像路线**：从左向右绕小圆物；在门前井下降，再借井内虚线台调整；最终进门未覆盖。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-3-bonus-B-3：空中圆物与贴大圆的门

证据：[录像1795–1800秒](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1795)。编号仅供追踪观察段。

**相对布局**：下边两个巨圆物，上边一个巨圆物；三小圆物散在中间，门贴上巨圆边缘。

**可见变化**：小圆物高度和间距变化；门角度倾斜贴着上巨圆物下缘。

**录像路线**：在小圆物顶部附近连续改位；向上巨圆下缘门靠近，门接触与碰撞分区未核实。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-3-bonus-B-4：圆物竖柱山

证据：[录像1810–1825秒](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1810)。编号仅供追踪观察段。

**相对布局**：下方短柱、上方悬柱；中央阶梯高柱上门；三个圆形物。

**可见变化**：圆物沿各柱之间变位；角色在圆物上缘附近存活。

**录像路线**：从左下柱向右圆物转移；再沿右侧圆物与柱沿上升；转向中央高门。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

#### extra-3-bonus-B-5：漏斗圆物雨

证据：[录像1835–1845秒](https://www.bilibili.com/video/BV1JpuE6kErU/?t=1835)。编号仅供追踪观察段。

**相对布局**：倒三角漏斗房，内部多层横板，下端门，顶层小台起点。

**可见变化**：漏斗上方密集圆物落下，逐层积聚/穿过板间隙；1845秒角色不见、下门呈条纹。

**录像路线**：从顶台逐层下降，绕下落圆物；向最下窄口门，1850秒双眼转场。圆物是否堆积具有碰撞未测。

**判定与输入**：未核实；多门、改位、消失和转场不能单独证明成功。

## 8. 当前缺口与后续采集顺序

1. 先冻结用户所需具体版本：至少区分2025移动版旧第三章与2026新增40关后的内容。当前资料可继续按两个版本分支收集，不能默认同版。
2. 按每次重开第一帧定位出生点、门、碰撞地面、全部危险物；对录像动作逐帧建立触发前后状态。
3. 三章222个工作条目已有片段，第一章前50条保留文字对照；继续补各关出生、输入、进门与失败恢复，并核验原始GIF。
4. 完整观看每个末门、隐藏房与附加地图，区分真实关卡、连续检查点和步骤截图。
5. 用第二位独立作者或同版本实际游戏清点全部关卡、地图、通关顺序；补输入、时序和失败恢复参数后才能标1:1可实现。

本版是修正后的继续收集成果，不能宣称全部拆解完成。

### 2026-11-25 · Balls 本地重建与核验

Balls五个本地草稿已替换并在当前浏览器通关；第2至5关原作/本地主机关、错路和重开通过，累计84条主路线记录。首关慢追随只是可玩草稿，完整来源输入和近身追随机制尚缺，不计入核验。222是工作槽数，85个实现带reference，精确1:1全false、真实总数仍null。

[Balls完整来源](../research/poki-size-live-observations.json)

| 小关 | 核心机关 | 当前状态 |
| --- | --- | --- |
| 2-1-1 | 踏钮、变薄横梁、随角色横移的圆物与末段显露移门 | 可玩草稿，未核验 |
| 2-1-2 | 固定半径顶部巨圆上下弹跳，提前出发穿过抬升窗口 | 主机关/本地浏览器/错路重开通过，非精确1:1 |
| 2-1-3 | 七圆交错弹跳，分段等圆后跨末段新坑 | 主机关/本地浏览器/错路重开通过，非精确1:1 |
| 2-1-4 | 三圆横移弹跳、三处小刺与需接住的弹跳移门 | 主机关/本地浏览器/错路重开通过，非精确1:1 |
| 2-1-5 | 五个可承载弹跳圆，逐圆上升起跳到右门台 | 主机关/本地浏览器/错路重开通过，非精确1:1 |

精确1:1未完成。第二关巨圆入口、周期、碰撞和早出发窗口仍为重建；第三关新出生/重试相位与首段等待有差异；第四关圆球相位分离、门运动和小刺碰撞未精确标定；第五关支撑曲面、下降时接触及跳输入时机仍待来源对照。HUD、人物动画、底刺轮廓、地图/脸和手机未验收。

### 2026-11-25 · 格子门前四关重建与连续实玩

Part II第五门前四关原作与本地连续实玩通过；累计103条已核来源/本地主路、104个reference、222条本地路线。四条主路、七个反例/替代路线、十一回R和36px松键整格完成已核验。初态静态墙体在列明排除区外像素一致；第五关、动态精确1:1、真实总数、HUD和手机仍待核验。

[来源、运行与剩余差距](../research/poki-part-two-grid-checkpoint.json)

### 2026-11-25 · 第五格子门五关实玩

Part II第五门五关原作与本地连续实玩通过；累计104条已核来源、105个reference、222条本地路线。五条主路、十一项反例/替代路线、十六次R已核验；初态墙体与上排两处移动块掩码在列明排除区外一致。机关精确动态、角色剪影、HUD、真实总数与手机仍待核验，继续第六门。

[实玩与差距](../research/poki-part-two-grid-checkpoint.json)

### 2026-11-25 · 第六落物门前两关重建

第六落物门前两关原作与本地连续实玩通过；累计106条已核来源、107个reference、222条本地路线。两条主路、五项反例、R重开与自动进入第三关已核验；指定地形、刺与支点像素区域一致。时速、碎片、精确碰撞、角色、HUD、真实总数和手机仍待核验，精确1:1保持未通过。

[来源与本地核验](../research/poki-part-two-sixth-checkpoint.json)

### 2026-11-25 · 第六落物门第三关重建

第六落物门前三关原作与本地实玩通过，连续进入第四关；累计107条已核来源、108个reference、222条本地路线。第三关四轮空缺、横移诱骗、滚罐、五项反例和R重试已核验；指定地形与两种罐子轮廓一致。原生动态、精确碰撞、HUD、真实总数和手机仍待核，精确1:1未通过。

[来源与当前本地核验](../research/poki-part-two-sixth-checkpoint.json)

### 2026-11-25 · 第六落物门第四关重建

第六落物门前四关原作与本地实玩通过，连续进入第五关；累计108条已核来源、109个reference、222条本地路线。第四关双按钮改向加速、五排落罐和出口升块已重建；六项反例、R重试、所选地形按钮罐子轮廓及排布已核验。原生动态、精确碰撞、HUD、真实总数和手机仍待核，精确1:1未通过。

[来源与当前本地核验](../research/poki-part-two-sixth-checkpoint.json)

### 2026-11-25 · 第六落物门第五关重建

第六落物门五关原作通关与本地实玩通过，本地整门连续进入第七门；累计109条已核来源、110个reference、222条本地路线。第五关交替缺口、移位与再生掩护、自动退门已重建；七项反例、八次R重试、十项PNG地形对照和一项逐帧像素行对照已核验。第五关原作单段记录、原生动态、HUD、真实总数和手机仍待核；精确1:1未通过。

[来源与当前本地核验](../research/poki-part-two-sixth-checkpoint.json)

### 2026-11-25 · 第七弹体组重建与实玩

第七弹体组五关原作通过且本地浏览器重建通过；五关连续进入第八组。累计114条已核来源、115个reference、222条本地路线；11条对照路线、R复位与五张初始蓝色地形像素核对已通过。第一关以独立后继确认、第五关为两段续接；射击/追踪参数、精确碰撞、动态像素、HUD、真实总数和手机待核，精确1:1未通过。

[第七组证据](../research/poki-part-two-seventh-checkpoint.json)

### 2026-11-25 · 第八自动弹跳组前三关重建

第八自动弹跳组前三关原作过门并在本地浏览器走通，连续进入第四关；117条已核来源、118个reference、222条本地路线。10条对照、R、初始蓝色像素通过；第一关失败碰撞/时序仍有差距，第四原作未过门，精确1:1与手机待核。

[第八组证据](../research/poki-part-two-eighth-checkpoint.json)

### 2026-11-25 · 第八组后两关重建与五关连续实玩

第八组五关原作和本地浏览器均过门，五关连续进入第九组；119条已核来源、120个reference、222条本地路线。后两关初始/机关蓝色地形掩码0差异；精确时序、碰撞、完整画面与手机仍未通过。

[第八组证据](../research/poki-part-two-eighth-checkpoint.json)

### 2026-11-26 · 第九组重建与五关连续实玩

第九组五关原作和本地浏览器均过门，本地五关连续进入2-10-1；124条已核来源、125个reference、222条本地路线。十三项蓝色地形掩码0差异；精确1:1与手机仍未通过。

[第九组证据](../research/poki-part-two-ninth-checkpoint.json)
