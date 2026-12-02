# 02 · 核心运行时与关键 API

第九组五关原作和本地浏览器均过门，本地五关连续进入2-10-1；124条已核来源、125个reference、222条本地路线。十三项蓝色地形掩码0差异；精确1:1与手机仍未通过。 [第九组当前证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-ninth-checkpoint.json)

[返回目录](README.md) · [浏览器外壳](01-architecture.md) · [关卡数据](03-level-data.md)

## 实例与公开接口

[`core.js`](../2026-11-20/only-one-door-replica/outputs/js/core.js) 使用 `Runtime` 构造函数和原型方法，没有引擎基类。浏览器通过 `window.OODCore` 使用，Node 通过 `require()` 取得相同导出。导出包含 `Runtime`、`createRuntime(level)`、`VIEW_W`、`VIEW_H`、`PLAYER_W`、`PLAYER_H`、`RUN_SPEED`、`JUMP_V`。见 [模块入口](../2026-11-20/only-one-door-replica/outputs/js/core.js#L6-L30)及文件末尾导出。

| API | 输入与效果 |
| --- | --- |
| [`createRuntime(level)` / `new Runtime(level)`](../2026-11-20/only-one-door-replica/outputs/js/core.js) | 接收至少有 `spawn` 和 `door` 的关卡对象，返回 `Runtime` 实例 |
| [`reset()`](../2026-11-20/only-one-door-replica/outputs/js/core.js) | 以 `this.level` 初始化玩家、机关、状态与队列；实体用映射创建新对象，部分嵌套配置仍共享引用（如 `blink`、`flee`、`actions`） |
| [`step(dt, input)`](../2026-11-20/only-one-door-replica/outputs/js/core.js) | 按秒推进，消费 `{left, right, jump}` 布尔量；通常每次 `dt=1/120`，省略输入即没有按键；结果从实例属性读 |
| [`movers()` / `findById(id)`](../2026-11-20/only-one-door-replica/outputs/js/core.js) | `movers()`返回具有移动逻辑的实体及门；`findById()`还查`sensors`，按ID返回首个匹配或`null`，不查`fakeDoors`；真门由`door*`动作控制 |
| `solidPlatforms()` / `overlapsSolid(rect)` | 从平台数组过滤 `solid && alive && !falling && alpha > 0.12`，按启用的 `pits` 裁切缺口，再加入可见且实体化的弹簧基座。基座ID为`pad.id + '-base'`；`overlapsSolid()`使用同样的集合 |
| [`queueAction(a, extraDelay)` / `processPending()` / `runAction(a)`](../2026-11-20/only-one-door-replica/outputs/js/core.js) | 排定动作时间、执行到期动作、立即执行单个动作；动作类型见下文 |
| `arrivePortal(arrival)` | 完成传送落点恢复；支持出口圆心与`topLeft`角色左上角坐标，清速度、缓冲、着地及空中跳额度，并启动所有入口的冷却 |

调用者常读 `status`（`playing` / `dead` / `won`）、`statusT`（处于此状态多久）、`time`（本局仍在游玩时的逻辑时间）、`player`、`door`、`gravityDir` 和 `deathCause`。音效、粒子、震动、提示分别经 `sfx`、`particles`、`shake*`、`toast` 暴露给外壳和渲染器。

## 每个逻辑步的顺序

1. **计时与触发**：推进 `statusT`；若已死亡或过门，只更新粒子、震动和提示。其余情况下推进 `time`，执行到期动作，然后 `checkEvents()` 用移动前的角色中心点检查 `when` 条件。
2. **机关移动**：更新 `motion`、记录平台 `dx/dy` 并携带上一帧仍站在该平台的角色。随后处理平台闪烁/崩塌、尖刺升降、门透明度和躲避位移。
3. **角色运动**：若存在`portalTransit`，只推进传送倒计时、机关和粒子，抵达时调用`arrivePortal()`；玩家本步不积分。普通状态合成左右方向，可能反转；处理加速、减速、跳跃缓冲和跳跃截断。先做 X 方向位移并解重叠，再积分重力做 Y 方向位移和碰撞，最后处理边界、循环与离地宽限。
4. **交互与胜负**：`interactWorld()` 依次检查弹板、传送、触发板和假门；`checkHazards()` 检查刺、柱、碾压物和锯齿等；仍在 `playing` 时才检查真门，最后检查沿重力方向落出场地。
5. **反馈**：更新粒子、震动、提示并记下 `prevJump`。重开、选关、进度和进入下一关由 [浏览器外壳](01-architecture.md) 管理。

见 [`step()`](../2026-11-20/only-one-door-replica/outputs/js/core.js)、[`interactWorld()` 与胜负判定](../2026-11-20/only-one-door-replica/outputs/js/core.js)。

## 物理与交互细节

| 机制 | 当前实现 |
| --- | --- |
| 坐标和碰撞 | 默认世界 `960×540`，原点左上，X 向右、Y 向下。玩家默认 `22×34`，与平台用轴对齐矩形的重叠测试；锯齿用圆与矩形相交，判定圆半径为 `r × 0.82`。`blocks`和`crushers`是危险物；可站立、可载人的柱放在`platforms`，例如第三道门的扫柱和载人柱 |
| 跳跃 | 横移目标速度 `236 px/s`，起跳速度 `565 px/s`，重力 `1600 px/s²`，垂直速度限幅 `980 px/s`。离地宽限 `0.095s`、跳跃缓冲 `0.13s`；跳跃以按下边沿触发，提前松开使逆重力方向速度乘 `0.52`。`airJumps` 是额外的空中跳跃次数 |
| 关卡物理配置 | `level.physics` 可单独配置玩家宽高、横移/起跳速度、重力、落速上限、加速和减速。未配置时沿用默认常量；当前Poki前四十八小关的参数为调校值。第七门的重力/速度比例经过两段可见腾空曲线对照，绝对数值仍未标定 |
| 移动、扩张缺口 | `Runtime.pits` 保存左、右、顶、底边界及目标边界。每步分别向目标推进，通过 `solidPlatforms()` 同时影响绘制与碰撞；与可承载的移动平台不同，坑不携带玩家 |
| [`resolveX()` / `resolveY()`](../2026-11-20/only-one-door-replica/outputs/js/core.js) | 分轴处理与实体平台的重叠。沿重力方向遇到平台时可着地，记录 `groundId` 并恢复空中跳跃额度；没有连续扫掠碰撞，改速度或极薄几何时要复验 |
| [`resizePlayer(size)` / `setGravity(dir)`](../2026-11-20/only-one-door-replica/outputs/js/core.js) | 变形以当前重力方向的脚部为基准，尝试多个 Y 偏移避让平台，失败还原尺寸和位置。`normal` 22×34、`short` 22×18、`tall` 16×58、`wide` 38×18、`tiny` 12×12。翻转重力会清垂直速度、着地和空中跳跃使用量，不等于反转左右按键 |
| [`cloneMotion()` / `stepMover()`](../2026-11-20/only-one-door-replica/outputs/js/core.js) | 按一个轴接近绝对目标 `to`。`pingpong` 在两端往返、`endWait` 控制端点等待；`loop` 到终点瞬移回起点且优先于 `pingpong`；否则到目标停止。`auto` 可设初始激活，正 `delay` 倒计时结束也会激活 |
| [弹板与传送](../2026-11-20/only-one-door-replica/outputs/js/core.js) | 弹板按当前重力方向施加反向速度并重置空中跳额度，冷却`0.25s`。传送按角色中心距入口`r×0.82`触发，跳过隐藏、禁用及冷却中的入口；`to`指定出口，`arrivals[uses]`可逐次覆盖出口并追加动作。`topLeft`选择角色左上角坐标；`transitTime`控制延迟抵达。抵达后所有入口共用`0.35s`冷却 |
| 弹簧 | `spring: true`时，横线作为下落时可站立的单向表面，基座使用普通矩形碰撞。着地后按`compressionTime`压缩；离开横线范围则不弹起，满足接触时按`power`弹起并记录`bounceCount/lastBounce`。可选`flightGravity`只在此次腾空中使用，普通跳跃和着地清除 |
| [`checkDoor()` / `die(cause)`](../2026-11-20/only-one-door-replica/outputs/js/core.js) | 门透明度达到 `0.35` 且与其内缩判定区域重叠才赢；该条件看 `alpha`，不直接看 `hidden`。死亡只可从 `playing` 进入，记录原因、重置状态时间并发出反馈 |

物理数值还可在 [常量定义](../2026-11-20/only-one-door-replica/outputs/js/core.js#L15-L45) 和 [输入、边界及重力积分](../2026-11-20/only-one-door-replica/outputs/js/core.js) 中核对。

## 事件与动作

[`checkEvents()`](../2026-11-20/only-one-door-replica/outputs/js/core.js) 中的`when.x`指角色中心`x ≥`阈值，`when.xLt`按`x ≤`计算，`when.time`按关卡逻辑秒数`≥`；`when.afterEvent`是前置事件在数组中的零起始索引，只有该事件已触发才满足。多个条件必须同时成立，事件每局最多触发一次。第二道门末关用前置事件记录已进入右侧凹槽，再允许返回刺波触发。动作入队时间为`time + a.delay + extraDelay`；先处理旧队列、再检查事件，所以零延迟动作也到下一逻辑步执行。

触发板无延迟的动作在 [`interactWorld()`](../2026-11-20/only-one-door-replica/outputs/js/core.js) 中立即执行，正`delay`进入队列；假门仍直接执行，`delay`不生效。触发板默认单次；`once: false`设`0.8s`冷却，当前按每步扣`1/120`秒。`face: 'up'`要求脚部落地接触，`down`要求本步碰撞前的垂直速度向上；隐藏或禁用的按钮不触发。假门每局一次，接触后降低透明度，本身不能通关。

| 动作 | 参数和作用 |
| --- | --- |
| `collapse`, `drop` | `ids` 指向平台；`collapse` 需要其启用 `crumble`，经过 `hold`（默认 `0.12s`）才下落；`drop` 立即设为下落且不可站立 |
| `hide`, `show` | `ids` 用于隐藏、恢复平台；调整 `alive`、`solid`、`alpha` 等状态 |
| `platformResize` | `ids/to/speed`使平台宽度逐步接近目标；与角色变形`resize`分别处理 |
| `portalConfigure` | 按`ids`调整入口的`to/enabled/hidden`，用于出现新入口或改变可用性 |
| `spikeUp`, `spikeDown` | `ids` 指刺；改变升降状态。`rise < 0.42` 时没有刺的伤害矩形 |
| `move` | `ids`、`axis`、`to`、`speed`，可含 `from`、`wait`、`pingpong`、`acceleration`与`maxSpeed`；激活通用移动。每步按加速度更新速度并受上限约束，未配置则沿用恒速。`from` 改往返原点，不直接瞬移 |
| `pitOpen`, `pitMorph` | `ids` 指缺口；可配置 `left/right/bottom` 目标边界、`speed` 水平边界速度和 `depthSpeed` 深度变化速度。`pitOpen` 可只开原位置；`pitMorph` 用于移动或扩张缺口 |
| `doorMove`, `doorHide`, `doorShow`, `doorFlee` | 控制真门。`doorMove` 可填 `to`（当前轴）或 `toY`（切到 Y 轴），可改 `speed`；`doorFlee` 用 `range/speed/minX/maxX` 设置躲避范围和速度 |
| `invert`, `gravity`, `resize` | 分别用`on`、`dir`改操控与重力；`resize`的`size`走历史离散尺寸，含`width/height`时走独立宽高渐变，接受`duration/anchor` |
| `sawGrow`, `sawShrink` | `ids`、目标半径 `r` 和变化速率 `speed` |
| `spawnCrusher` | 新增碾压物，取 `id/x/y/w/h/motion` |
| `toast`, `shake`, `kill` | 运行时消息、震动、死亡；常用字段依次为 `text/duration`、`power/duration`、`cause` |
| `speed` | 会写入 `speedBoost`，当前移动逻辑并不读取，调这个值不会改变横移速度 |

完整动作来源：[`runAction()`](../2026-11-20/only-one-door-replica/outputs/js/core.js)。当前不存在独立的动作 schema 校验；未知动作静默无操作，找不到 ID 的动作通常也不会报错。扩展时需同时核对解析、运行时分支和可观察结果。

第六门新增事件条件`input`、`groundId`、`entityAt: {id, axis, to}`以及前置事件之后的`elapsed`。事件记录`firedAt`；多条件仍须同时成立。`platformTrain: {ids,left,right,travel,speed,shrinkDelay,minW,shrinkSpeed}`在第一次操作后向左载人，达到行进距离后折返并缩窄；台的X坐标在指定区间循环，承载`dx`按实际方向的小位移计算。横移叠台沿用实体平台侧面碰撞，叠完后全组沿Y向下移动。

第七门增加`when.bounce: {id,count}`、`when.y`和`when.yLt`：分别检查指定弹簧的弹起次数、角色顶部Y的下界与上界。弹簧基座通过`baseX/baseDx`单独运动，横线使用`x/dx`，站在两者上的角色分别承接对应位移。`baseTravel`在达到`detachAt`时建立独立的基座移动器；`reset()`重建这些状态、压缩时间和弹起次数。

第八门增加`when.portal: {id,count,arrived}`。`uses`在进入入口时递增；`arrived:true`还要求当前没有传送动画，避免用入口处的旧Y坐标误触发落点事件。`lastPortal`记录入口、次数、进入时间、目标以及抵达时间/位置；`portalTransit`在动画期间保存目标。入口的`oneUse`禁用已使用点，`hideOnUse`使其消失，`trap`触发传送陷阱死亡。`reset()`重建全部次数、显示和运动状态。入口与每次抵达配置中的`actions`仍进入延迟队列。第五关的陷阱移动时机、死亡反馈和最后出口坐标属于重建参数。

第九门的`beginShapeTween(action)`记录当前/目标宽高，`stepShapeTween(dt)`逐步线性变化并保持脚部及水平中心；`feet-right`保持右脚边缘，`head-center`保持头部。渐变不清速度和着地，新的按钮可覆盖未完成的变化。`when.sensor`和`elapsed`引用按钮的`firedAt`；`hideOnUse`隐藏已按按钮，`show/hide`同步显示和可用状态。`autoJump`允许长按跳跃时落地再跳，需跳弹簧的横线/基座优先走弹起逻辑，避免普通跳打断压缩。`requiresJump`在松键时取消横线承载和弹起。第四关`wideSupportScale:1.8`只扩展跑动下落时的脚部支撑，`hazardInset`缩小刺伤害接触区域；两者和第三关右脚收缩锚点均是待原作精标的实现假设，不能视作已确认原引擎规则。

`doorRequiresGround` 为真时，进门还必须已落地，脚部与门底面相差不超过3。`retryOnInput`由浏览器外壳处理：死亡状态保持到玩家再次按键；未配置的历史关卡继续自动重开。`theme: 'poki-reference'`绘制纯色墙、同一组裁切地板和柱、随升降高度变化的三角刺、窄玩家与灰色门。柱的`kind`用于绘制，能否站立取决于所属实体数组及`solid`。

第五门第三关配置`jumpControlsSpikes: { ids, distance, speed }`：跳跃键的上升沿启动整组刺向上再返回的单次往返；`spikeWave`记录共享偏移与方向。玩家不接收该输入的跳跃缓冲，后来出现的刺也使用同一偏移，重开将偏移归零。长按不会在返回后自动续发。

第五门第四关配置`fixedJump: { fallSpeed }`：跳起后按`physics.jumpSpeed`持续上冲，碰顶将竖直速度归零，随后按固定落速下降；此模式不套用普通松键减半速度。原作画面显示上升和下降位移特征及顶刺失败，具体速度值仍是重建参数。

`pickups`保存`hidden/used/trap/drawRadius/actions/motion`。隐藏或已使用的对象不参与拾取；普通拾取物用矩形碰撞，`kind: 'dot'`且`trap`的致死圆点用圆与角色矩形相交。普通圆点可触发延迟动作，普通过门不检查收集数量。参考绘制先画拾取圆点、再画地形，移动点进入实体平台内部时会被覆盖；第四门末关用六个初始致死点和七个同速竖列点重建追击。

第十门第一关复用`doorMove/doorHide/doorShow`与`move`，回程事件用`afterEvent`避免开局向左误触发追刺；移动和显隐进入延迟队列。本地565跳速、4000重力和触发位置为调校值，未作为原作物理常量。

承载门复用平台的`solid/alive`、`groundId`、`dx/dy`和Y轴`move`。踩最左门触发同步下沉时，站立玩家随平台下降；久等会碰到地刺。没有新加假门杀人分支，本地下沉8为明确待标定值。

第三关首次输入启用门右移；底层Y范围和X条件共同触发短刺，避免玩家在上层经过同一X提前触发。短刺用既有`spikeUp`，无需新增杀人逻辑。起跳进入长刺上的门复用空中门碰撞；40的移速和触发边界仍为调校值。

platforms[].bouncePower在interactWorld中仅于顶面承载接触时弹起，清除跳缓冲与土狼时间，记录bounceCount和lastBounce；无跳输入也能启动。普通平台默认0，不受影响。

第四关当carrier-door到738时，两承载实体同步drop并显露894/360右岸门。render保留下坠门框；1040弹力、168移速和738触发仍是调校值。

第五关controlledDoor有36x36碰撞体与普通输入、重力、跳跃、地板/地刺；stationaryPlayer保持150/331。重开重新建立两体，不修改普通关；门右落与碰刺触发死亡。七分支和当前第十门所有分支、222路线已回归。

新增stop/position动作和overEntity触发；motion.from分开指定初始相位与往返左界。oneWay平台不拦水平/上升，只接住从上方落下的角色。support轮按顶面和窄横跨度承载；侧接触仍待来源实测，不能把当前无伤侧碰当已还原。

flight仅在对应关启用：初次跳变鸟、自动横飞、每次松按无限flap；flightbutton按圆与角色矩形接触触发flightTurn，attachTo跟随末块。flightSlow逐渐缩放位移，原规则未精标；platformResize可指定w或h。重开恢复鸟状态、按钮、列和门。

gravityFlip仅对应关启用，普通松按跳按落地/候选离台宽限翻转；jumpImpulse朝新重力反向初速度，边缘可先抬起，支撑面会挡住冲量。gravityAxis支持横向重力和转碰撞盒，横向出界失败；moving平台只在实际移动时贴面，避免坑底按原平台id被拉回坑口。crusher.alive控制隐藏机关；move parallel支持追锯同时左移/下降。

physics动作可改跑速；maxRise和maxFall分开，fullJump可忽略松开削跳。oneWay碰撞用contactVy与上一帧台顶，避免先处理下沉台阶清零vy后无法换乘。platformResize centered保持几何中心；按钮hitBox允许可见轮廓与触发区分开。浏览器路线结束立即还原step和松输入，避免后台无限累积trace。

第十五门原作直接观察到上下循环与窗口左右循环，地面/空中横移及跑动轮廓尚待参数对照；不能直接套旧固定跑速。第四关第三室顶台上的角色会与HUD重叠，采样只剩y32/h4，等待y<12会造成无效停留；这属于观察器缺口，尚未修改本地物理。

来源15-5的四个上层虚线跳口均有下沿和上沿两次承载，需两次独立起跳；原作还实测水平松键滑移与垂直循环。本地oneWay已有单向承载，但虚线绘制、双轴循环物理及参数仍需据原作验证。

wrap.periodic保留越界余量，水平绕回后补当帧落脚；可选airSpeed/airFriction维持旧关默认值。pitMorph可向上扩张topTarget开有底柱洞；sawResize只改半径。hatch为单向顶线，实体实心行仍挡跳，虚线按36像素三段8×4绘制。

**重建前记录**：第十六门来源采样必须区分传送散粒和死亡，以可见“PRESS ANY KEY”黄色区域确认死亡。第三关下方移动传送口会重复送到相隔108像素的落点；四次可见落点约327、435、543、651，随后向右落到终点地面。持续跑和持续停各有实际失败；逐次对齐传送口的完整路线已进入第四关。这些来源行为尚未写入本地。[终门记录](../2026-11-20/only-one-door-reverse/research/poki-finale-live-observations.json)。

原作16-4只有落稳后跳跃才能反转重力，空中按键可被忽略；上下循环并非普通短跳。六个按钮逐个揭露，锯轮后期半径约42可跨到横梁另一侧，最后门槽落下也会被扫到。16-5连续走可按六钮，逐次行进变慢并抖屏，精确倍数及是否全局时间缩放待测。

### 2026-11-25 · 终门本地重建与实测

door.locked及doorLock/doorUnlock只控制通关，保留移动门画面；隐藏门不再按残余alpha接受通关。oneWay+bouncePower升台按相对顶面速度接触，可以追上仍在上升的人并再弹。portal.square可用36×36矩形接触；旧门保持圆形默认。门color/label用于未编号紫门。

主机关与本地主要路线已通过，精确1:1仍未完成。16-1原作成功仍是三段连续记录，整段重录待补；16-2本地采用明确等待及填回时序，原作横推的两种时机、额外落块和门速度需标定；16-3升台一侧碰撞、隐形台边界和下门轨迹未精确量取；16-4锯端点/周期、末门柱缩去方式与源画面108高可见头部尚有差异，本地最后等0.3秒，原作等24采样帧，二者不得写成相同参数；16-5当前只降低跑速，原作是否整体时间缩放、巨型轮廓、抖屏和门动画未标定；未编号结尾返回的是本地选关，原作地图/恶魔眼动画尚未完整复刻。剩余PartII及后续主线、全量清点、前门支路和手机未验收。

### 2026-11-25 · Balls 本地重建与核验

Balls五个本地草稿已替换并在当前浏览器通关；第2至5关原作/本地主机关、错路和重开通过，累计84条主路线记录。首关慢追随只是可玩草稿，完整来源输入和近身追随机制尚缺，不计入核验。222是工作槽数，85个实现带reference，精确1:1全false、真实总数仍null。 [Balls来源与差距](../2026-11-20/only-one-door-reverse/research/poki-size-live-observations.json)

`cloneMotion/stepMover`支持`curve: bounce`的常半径抛物线；圆的`parallelMotion`与横移叠加。`moversStartOnInput`冻结初态，首次输入后持续运行。圆台保留承载接触，`supportRisingJump`在下降阶段拒绝起跳；`round`绘制3像素台阶轮廓。首关`bounceSurface/follow`仍是草稿。

### 2026-11-25 · Platforms归位与Part II入口恢复

Platforms复玩已正确归1-6-1至5，旧2-2重复计数撤回。当前84条来源/本地主路线、85个带reference实现；原作总数仍未核实，精确1:1全部false。真正Part II第二门已进入并采到绿色方柱/刺坑初态，尚未通关。 [地图与编号纠正](../2026-11-20/only-one-door-reverse/research/poki-second-door-live-observations.json)

保留三截台依次坠落、五台整排折返缩窄、整塔下沉、后方窄台消失和倒数第二阶上升。第三关最后一层同时向右起跳，落台边立即再跳；不会在塔下沉时慢走。

### 2026-11-25 · 真正Part II第二门首关

真正Part II第二门首关已重建推箱填坑并通过当前浏览器主线、两错路、停推和R。来源/本地主路线85条、带reference实现86；本地现有218条运行路线通过，旧222仅历史工作槽数。来源首关分段留证，精确1:1及真实原作总数仍未核实。 [当前来源与推箱反例](../2026-11-20/only-one-door-reverse/research/poki-part-two-shapes-live-observations.json)

`pushable`方块从侧面接触获得水平速度，落地摩擦使停推/站到顶部后停止；失去支撑时按重力落入凹槽，碰到右岸阻挡后停。仅这一关启用；原平台承载和崩塌逻辑保留。

### 2026-11-25 · 真正Part II第二门第二关

真正Part II第二门前两关已重建并通过当前浏览器主路、错路和R。当前86条来源/本地主路线、87个reference实现、219条本地运行路线；第2关连续来源录像确认三格后继。精确1:1、真实总数和手机仍未核验。 [当前原作与回挤/断口反例](../2026-11-20/only-one-door-reverse/research/poki-part-two-shapes-live-observations.json)

可推动方块支持事件驱动的强制移动，运动期间禁止玩家重新侧推覆盖；这使回挤能把直走角色推向地洞。新增逻辑已回归首关的停推、提前上箱和填坑。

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

projectiles.js 管理弹丸、发射器、命中削墙、按钮顺序与弹板接触；core.js 在原动画步内调用其 step/interact/hazards。重复按钮通过 resetOnLeave 按接触边缘触发，show 会恢复接触状态。

### 2026-11-25 · 第八自动弹跳组前三关重建

第八自动弹跳组前三关原作过门并在本地浏览器走通，连续进入第四关；117条已核来源、118个reference、222条本地路线。10条对照、R、初始蓝色像素通过；第一关失败碰撞/时序仍有差距，第四原作未过门，精确1:1与手机待核。 [第八组来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-eighth-checkpoint.json)

part-two-bounces.js 替换2-8-1..3；自动弹跳在落地触点处理后发起，manualJumpDisabled 保留原作按跳不改弹高。第四、五关仍待原作取证。

### 2026-11-25 · 第八组后两关重建与五关连续实玩

第八组五关原作和本地浏览器均过门，五关连续进入第九组；119条已核来源、120个reference、222条本地路线。后两关初始/机关蓝色地形掩码0差异；精确时序、碰撞、完整画面与手机仍未通过。 [第八组当前证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-eighth-checkpoint.json)

第八组五关原作和本地浏览器均过门，本地五关连续进入2-9-1；初始及机关前后蓝色地形掩码匹配。第四自动跳延迟、天花板/长排时序与碰撞仍为重建参数；第五中央坑由近落地才逐渐展开，晚第三跳与停中央两条本地替代路线也能过门，原作同输入尚未对齐；本地无顶空跳最高头部y=7并存活，原作同输入/上边界死法仍未对齐；前三关已有失败碰撞/单段证据缺口、动态原生全RGB、HUD、角色和门轮廓、地图、真实总数与手机待核。精确1:1未通过。

### 2026-11-26 · 第九组重建与五关连续实玩

第九组五关原作和本地浏览器均过门，本地五关连续进入2-10-1；124条已核来源、125个reference、222条本地路线。十三项蓝色地形掩码0差异；精确1:1与手机仍未通过。 [第九组当前证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-ninth-checkpoint.json)

第九组五关原作已过门，第三关原作仍为三段连续接续证据；五关本地浏览器主路、机关复位和五关连续后继均验证。十三项初始/机关蓝色地形掩码匹配，第二关原生PNG经最近邻缩放作几何对照；本地18宽角色、420起跳速度及墙体/圆锯/门/假台触发均为重建参数，失败窗口、精确碰撞和时序、原生动态全RGB、HUD、门与角色、地图、真实总数及手机待核；精确1:1未通过。
