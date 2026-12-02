# 04 · 本地运行、测试与排查

第九组五关原作和本地浏览器均过门，本地五关连续进入2-10-1；124条已核来源、125个reference、222条本地路线。十三项蓝色地形掩码0差异；精确1:1与手机仍未通过。 [第九组当前证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-ninth-checkpoint.json)

[返回目录](README.md) · [整体架构](01-architecture.md) · [发布边界](05-research-and-release.md)

## 启动项目

**直接打开** [游戏入口 `outputs/index.html`](../2026-11-20/only-one-door-replica/outputs/index.html)。用支持 Canvas 2D、Pointer Events 与现代 JavaScript 的浏览器；站点运行无需 Node、包安装或构建。如果浏览器的本地文件限制影响贴图或进度保存，改用本地 HTTP。

**通过本地 HTTP**：从包含 `2026-11-20/` 的工作区根目录执行：

```bash
cd "2026-11-20/only-one-door-replica/outputs"
python3 -m http.server 8765 --bind 127.0.0.1
```

在浏览器打开 `http://127.0.0.1:8765/`。当前工作会话已有服务在 `http://127.0.0.1:8775/`，继续使用它。全新存档会显示 `1-1-1` 与 `0 / 219`；返回时从保存位置继续。终端按 `Ctrl+C` 停止服务器。若改了端口，浏览器会将其视为不同的存档来源。正式静态部署也以 `outputs/` 为站点根目录。

| 操作 | 输入 |
| --- | --- |
| 移动 | `←` / `→` 或 `A` / `D`，触屏用左下两个方向键 |
| 跳跃 | `Space` / `W` / `↑`，触屏用右下“跳”；提前松开降低跳跃高度 |
| 其他 | `R` 重开、`M` 静音切换、`Esc` 打开或关闭选关，也可点 HUD 对应按钮 |

## 验证命令

从工作区根目录进入项目（命令在这里执行，不在 `outputs/` 内）：

```bash
cd "2026-11-20/only-one-door-replica"

# Node 逻辑层：全量路线与单关路线
node tests/play.js
node tests/play.js 2-1-1

# 本地 Chrome 端到端：运行前先停掉占用测试端口的本项目开发服务
node tests/e2e.js

# 首关的物理采样
node tests/probe.js
```

| 脚本 | 前置及实际覆盖 | 注意事项 |
| --- | --- | --- |
| [`tests/play.js`](../2026-11-20/only-one-door-replica/tests/play.js) | Node逻辑层；以`1/120s`推进同一个Runtime，检查是否过门，失败输出阶段、坐标与死亡原因。指定Poki关优先用数据里的`route` | 任一失败或没有匹配路线会设置失败退出码；按ID过滤时只统计该关。全量通过说明每关至少有一条有效路径，不证明与原作一致 |
| [`tests/e2e.js`](../2026-11-20/only-one-door-replica/tests/e2e.js) | 建议Node22+，使用全局fetch/WebSocket和固定macOS Chrome路径；8765提供页面，9333建立CDP，脚本自起服务器和无头Chrome | 检查最终`results[*].ok`和`errors`；失败设置退出码。专用配置目录`/tmp/ood-e2e-profile`每次清理；截图写`/tmp/` |
| [`tests/fidelity.js`](../2026-11-20/only-one-door-replica/tests/fidelity.js) | 前六道门和三个第三章改造关的正确/错误路线、载人折返缩窄、叠台挤落、窄台重现、末阶梯下沉及重开恢复 | 这些断言检查复刻逻辑；原作机制和解法的证据另见Poki实玩截图，不把断言通过当作原作参数标定 |
| [`tests/poki-springs-fidelity.js`](../2026-11-20/only-one-door-replica/tests/poki-springs-fidelity.js) | 第七门五关解法、九条错误路线、横线与基座分离、四弹簧最终偏移和重开状态 | 使用原作实玩与像素测量作判据；仍不是精确物理验收 |
| [`tests/poki-springs-browser.mjs`](../2026-11-20/only-one-door-replica/tests/poki-springs-browser.mjs)、[`poki-springs-native.mjs`](../2026-11-20/only-one-door-replica/tests/poki-springs-native.mjs) | ego-browser既有TaskSpace中的`p5`；前者用真实应用循环和DOM键盘过五关，后者用原生按键过首关且不包装`step` | 失焦会清键；两者仅在观察到丢键后补发输入。脚本中的TaskSpace/Page编号随会话调整 |
| [`tests/poki-portals-fidelity.js`](../2026-11-20/only-one-door-replica/tests/poki-portals-fidelity.js) | 第八门五条解法、四条原作失败路线、六次传送及下台/返回点位置、动画期间输入和重开状态 | 区分固定传送捷径与移动陷阱；不证明精确时序和原作碰撞边界 |
| [`tests/poki-portals-browser.mjs`](../2026-11-20/only-one-door-replica/tests/poki-portals-browser.mjs)、[`poki-portals-native.mjs`](../2026-11-20/only-one-door-replica/tests/poki-portals-native.mjs) | 既有ego-browser的`p5`；五关DOM键盘与实际循环，第四关原生组合短按完成左跳返回 | Canvas截图先等待重绘；原生运行时未包装。固定松键阈值的失败留存，最终组合键避免跳跃与横移不同步 |
| [`tests/probe.js`](../2026-11-20/only-one-door-replica/tests/probe.js#L6-L23) | Node；依次静置、右跑和跳跃，输出坐标、速度、着地与状态 | 当前 `find(l => l.id === process.argv[2] \|\| '1-1-1')` 的备选字符串恒为真，传其他 ID 也只取首关。单关验证用 `play.js <id>` |

E2E覆盖首15关、死亡后等待输入重开、选关、跨章节建运行时、第二/三章抽样和合成PointerEvent触屏通路。15关及三条章节样本按逻辑帧路线向浏览器派发KeyboardEvent，验证输入处理；死亡重开使用CDP键盘。跨章节用调试接口跳关；触屏未覆盖手机布局、手指输入或真实性能。旧章节样本使用墙钟采样，曾因起跳坐标和采样延迟失败，原始报告保留在`poki-pillars-browser-first/second-round.json`。最后一个柱关另在ego-browser以原生方向键/W完成窄地等待、跨坑和进门，并检查实际Canvas地刺像素。

## 本次快照的验证结果

| 检查 | 当前证据 |
| --- | --- |
| 静态站 | Python 3.9.6 HTTP 服务成功；入口及引用的 7 项资源返回 200，响应内容与本地源文件一致 |
| Node 路线 | 当前实际输出 `passed 219 / 219`，见[本轮日志](../2026-11-20/only-one-door-replica/tests/poki-part-two-second-all-routes.log)；全部是本地运行路径，逐关原作覆盖为86条 |
| 原作与复刻浏览器 | 2026-11-24指定Poki构建前三道门十五小关均正常按键过门；复刻第五柱关原生键盘到达窄地`x306,y331,status=playing`并完成`status=won`，见 [独立浏览器结果](../2026-11-20/only-one-door-replica/tests/poki-pillars-live-browser.json) |
| 项目自带Chrome E2E | 圆点修改后重跑20项全部通过，`errors=[]`，包括前15关、重开、章节和触屏输入回归；见 [当前回归结果](../2026-11-20/only-one-door-replica/tests/poki-dots-e2e-regression.json)。圆点新增四关另见下方记录 |
| 陷阱与路线回归 | 当前[既有fidelity](../2026-11-20/only-one-door-replica/tests/poki-part-two-second-shared.log)与[首关推箱六项](../2026-11-20/only-one-door-replica/tests/poki-part-two-second-first-regression.log)通过；历史222/222日志保留为旧工作槽快照 |
| 考据资料 | 在临时副本跑 `verify_artifacts.py` 通过；核对的是文件一致性，不是原作标定或通关 |

第四门前四关另通过可见Chrome页面中的逻辑帧键盘输入，见 [圆点浏览器结果](../2026-11-20/only-one-door-replica/tests/poki-dots-browser.json)。第一圆点关另用原生方向键/W过门，未收集的坑内圆点不锁门，见 [原生输入结果](../2026-11-20/only-one-door-replica/tests/poki-dots-native.json)。当前`fidelity.js`还检查圆点不是锯齿、剩余圆点不锁门、末点移回坑顶、承重桥末两点消失、高点取代同列低点并触发整段掉落、末个稀疏圆点逃开短跳以及重开恢复。

第四门末关也已观察原作门内动画与完成地图，前二十小关有原作过门证据。追击关的 [可见浏览器结果](../2026-11-20/only-one-door-replica/tests/poki-wave-browser.json)、[错误分支](../2026-11-20/only-one-door-replica/tests/poki-wave-fidelity-final.log)和[全量路线](../2026-11-20/only-one-door-replica/tests/poki-wave-routes-final.log)已通过；覆盖静置安全、圆点致死、加速追击、低台暂避、七点竖列和重开。

第五门五关也已观察原作失败与过门后继，最后返回完成地图。当前二十五小关已重建并通过[可见浏览器输入检查](../2026-11-20/only-one-door-replica/tests/poki-controls-browser.json)。[错误分支](../2026-11-20/only-one-door-replica/tests/poki-controls-fidelity-final.log)覆盖柱顶错误方向、首刺挪动、控刺单次返回、新增末刺、冲顶撞刺、空中方向切换和最后一台错误换键；[全量路线](../2026-11-20/only-one-door-replica/tests/poki-controls-routes-final.log)222/222通过。柱顶关另以[原生方向键和实际游戏循环](../2026-11-20/only-one-door-replica/tests/poki-controls-native.json)过门，没有包装`step()`。固定墙钟等待的首次原生尝试未到门，单独保留，随后改为等待实际过门状态。两种浏览器方法都不等于手机真机验证或精确原作物理标定。

第六门五关已重建并在[可见浏览器](../2026-11-20/only-one-door-replica/tests/poki-platforms-browser.json)中逐关过门；第一关另以[原生键盘和未包装的运行时](../2026-11-20/only-one-door-replica/tests/poki-platforms-native.json)验证松键载人与进门。当前30关有原作及复刻证据。[机关反例](../2026-11-20/only-one-door-replica/tests/poki-platforms-fidelity-final.log)、[222条路线](../2026-11-20/only-one-door-replica/tests/poki-platforms-routes-final.log)及[20项Chrome回归](../2026-11-20/only-one-door-replica/tests/poki-platforms-e2e-regression.json)通过，后者`errors=[]`。首次原生检查读取自动切换后的关卡而报错；修订为保留所观察的运行时引用，未改游戏切关行为。

第七门重建后，累计35关有原作和复刻浏览器过门证据。[当前五关浏览器](../2026-11-20/only-one-door-replica/tests/poki-springs-browser.json)、[首关原生键盘](../2026-11-20/only-one-door-replica/tests/poki-springs-native.json)、[九条失败路线](../2026-11-20/only-one-door-replica/tests/poki-springs-fidelity-final.log)、[222条路线](../2026-11-20/only-one-door-replica/tests/poki-springs-routes-final.log)与[20项浏览器回归](../2026-11-20/only-one-door-replica/tests/poki-springs-e2e-regression.json)通过。首次检查发现只按通关调参会让盲走躲过顶刺；用原作两段腾空X/Y曲线修正了第七门物理比例，并用独立像素行扫描确认基座左退。当前测试同时覆盖原作解法与错误路线，精确参数仍保持未知。

第八门重建后，累计40关有原作和复刻过门证据。[五关可见浏览器](../2026-11-20/only-one-door-replica/tests/poki-portals-browser.json)、[第四关原生键盘](../2026-11-20/only-one-door-replica/tests/poki-portals-native.json)、[四条来源失败路线](../2026-11-20/only-one-door-replica/tests/poki-portals-fidelity-final.log)、[222条路线](../2026-11-20/only-one-door-replica/tests/poki-portals-routes-final.log)与[20项回归](../2026-11-20/only-one-door-replica/tests/poki-portals-e2e-regression.json)通过。初始截图先等两帧重绘，避免保存上一关的Canvas。原生记录包含真实输入帧和失焦补键；前几次左跳因松键时机越过入口，失败JSON继续保留。最终同时按下跳跃/左键，完成六次传送、下台、返回和进门，`wrappedStep=false`。[初始地形对照](../2026-11-20/only-one-door-reverse/research/poki-portal-initial-comparison.json)按实体主色像素独立检查，不是玩法或物理评分。

移动实体修改后重跑 [20项Chrome回归](../2026-11-20/only-one-door-replica/tests/poki-wave-e2e-regression.json)，全部通过且`errors=[]`。这份结果覆盖当前版本的前15关、重开、选关、章节切换与合成触屏输入；追击关另外由上面的可见浏览器记录验证。

本次没有在手机真机验证触屏，也未重跑`file://`。剩余关卡、模板关、精确触发范围和物理参数尚未全部核对。完整索引数量也未在指定Poki构建清点。

第九门更新后累计45关有原作和本地过门证据。[五关可见浏览器](../2026-11-20/only-one-door-replica/tests/poki-scale-browser.json)逐关核对全部按钮顺序；[第四关原生键盘](../2026-11-20/only-one-door-replica/tests/poki-scale-native.json)完成两次加宽、左跳返回和进门，`wrappedStep=false`。[七条失败/输入检查](../2026-11-20/only-one-door-replica/tests/poki-scale-fidelity-final.log)、[222条路线](../2026-11-20/only-one-door-replica/tests/poki-scale-routes-final.log)与[20项Chrome回归](../2026-11-20/only-one-door-replica/tests/poki-scale-e2e-regression.json)通过。首轮曾出现第二关跳过右放大/回踩仍通关，已拒绝该验收并修正路线；[Pillow初始图对照](../2026-11-20/only-one-door-reverse/research/poki-scale-initial-comparison.json)另发现左上缺墙，补墙后重跑当前结果。运行`node tests/poki-scale-fidelity.js`可复查来源反例，浏览器脚本通过`ego-browser nodejs < tests/poki-scale-browser.mjs`运行并复用TaskSpace6；测试包装逻辑步发DOM键盘，不是原生设备验证。精确碰撞、尺寸锚点、第三关输入差异和手机真机仍未验收。

## 常见排查路径

| 现象 | 先查哪里 |
| --- | --- |
| 空白或“关卡数据没有加载成功” | 确认打开游戏的 `outputs/index.html`；查看控制台及网络面板，确保 `js/levels.js` 等四个脚本正确加载；不要单独移动 HTML |
| 有画面但无贴图 | 核对 `outputs/assets/` 和文件名。加载失败不阻断玩法；浏览器自动请求缺省 `favicon.ico` 的 404 与两张贴图无关 |
| 键盘无效 | 关闭选关或结尾弹层，确认页面获得焦点；监看 `window.__OOD__.state.input` 和 `runtime.status` |
| 画面动但无声 | 检查静音按钮、浏览器音频权限；首次按键或点击才请求创建/恢复音频上下文 |
| 进度不一致 | 检查当前来源、端口和 `localStorage` 是否可访问；重开只复位本局，清空进度走选关的重置按钮 |
| 改关卡后触发没效果 | 查实体补 ID、`events` 的角色中心 X、`route` 的角色左侧 X；核实动作走队列还是直接执行。用 `node tests/play.js <id>` 区分物理路径与浏览器输入问题 |
| E2E 无输出或卡住 | 确认 Chrome 安装路径、8765/9333 端口和 Node 全局对象；脚本结束才打印完整 JSON，未结束时可查看当次 `/tmp/ood-e2e-*.png`；不要复用旧截图作新结果 |

第十门第一关[可见浏览器](../2026-11-20/only-one-door-replica/tests/poki-doors-browser.json)记录四事件并过门；[两条来源失败与复位检查](../2026-11-20/only-one-door-replica/tests/poki-doors-fidelity-first.log)通过，[当前222条路线](../2026-11-20/only-one-door-replica/tests/poki-doors-routes-final.log)通过。运行`node tests/poki-doors-fidelity.js`和`ego-browser nodejs < tests/poki-doors-browser.mjs`复查。此轮没有新增手机或原生键盘过门结论。

第十门当前两关[第一关浏览器](../2026-11-20/only-one-door-replica/tests/poki-doors-browser.json)和[第二关浏览器](../2026-11-20/only-one-door-replica/tests/poki-doors-second-browser.json)均过门，分别核对4/7事件；第二关[分支检查](../2026-11-20/only-one-door-replica/tests/poki-doors-fidelity-second.log)覆盖早折返不显出口、长刺死亡、久等死亡和复位。[222条路线](../2026-11-20/only-one-door-replica/tests/poki-doors-routes-final.log)通过。运行`node tests/poki-doors-second-fidelity.js`与`ego-browser nodejs < tests/poki-doors-second-browser.mjs`，当前浏览器脚本复用TaskSpace11/p2并包装逻辑步观察DOM键盘；不是原生按键或手机验收。

第三关[六分支记录](../2026-11-20/only-one-door-replica/tests/poki-doors-fidelity-third.log)与[可见浏览器](../2026-11-20/only-one-door-replica/tests/poki-doors-third-browser.json)通过，两事件触发，空中进门已保存完成状态；[当前画面](../2026-11-20/only-one-door-replica/tests/1-10-3-door-end.png)与原作几何对照。运行`node tests/poki-doors-third-fidelity.js`和`ego-browser nodejs < tests/poki-doors-third-browser.mjs`。222条当前路线通过；浏览器为DOM键盘/包装步骤观察，未冒充原生或手机验收。

第四关[原作末段右冲](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki10-4-final-leap-route.json)与[独立第五关后继](../2026-11-20/only-one-door-reverse/research/poki-live/tenth-door-raw/poki10-4-successor-confirmation-final.png)确认来源通关；本地第四关六分支及可见浏览器已通过。

第四关[六分支](../2026-11-20/only-one-door-replica/tests/poki-doors-fidelity-fourth.log)、[可见浏览器](../2026-11-20/only-one-door-replica/tests/poki-doors-fourth-browser.json)与222条路线通过；[末次反弹](../2026-11-20/only-one-door-replica/tests/1-10-4-door-final-bounce.png)、[下坠新门](../2026-11-20/only-one-door-replica/tests/1-10-4-door-collapse.png)已看图。Pillow静态实体色对照排除HUD/载体后0差异像素，仅检查地形。运行node tests/poki-doors-fourth-fidelity.js与ego-browser nodejs < tests/poki-doors-fourth-browser.mjs；不冒充原生或手机。

第五关[七分支](../2026-11-20/only-one-door-replica/tests/poki-doors-fidelity-fifth.log)、[可见浏览器](../2026-11-20/only-one-door-replica/tests/poki-doors-fifth-browser.json)验证静止角色/门跳刺/门死亡；[当前跳刺](../2026-11-20/only-one-door-replica/tests/1-10-5-door-jump.png)已核图。[像素对照](../2026-11-20/only-one-door-reverse/research/poki-doors-fifth-initial-comparison.json)选择25差异像素的阶梯刺，三角刺57。首次截图误存旧关，已改两帧后截图并重跑第四/五关。运行node tests/poki-doors-fifth-fidelity.js、ego-browser nodejs < tests/poki-doors-fifth-browser.mjs。不是手机或完整1:1。

锯门[五关当前浏览器](../2026-11-20/only-one-door-replica/tests/poki-saws-browser.json)、[八组分支](../2026-11-20/only-one-door-replica/tests/poki-saws-fidelity-second.log)、[222路线](../2026-11-20/only-one-door-replica/tests/poki-saws-routes-final.log)通过。运行node tests/poki-saws-fidelity.js、ego-browser nodejs < tests/poki-saws-browser.mjs。[跳弧对照](../2026-11-20/only-one-door-reverse/research/poki-saws-jump-comparison.json)横移140→约83、y(x)误差18.17→1.15；[地形像素](../2026-11-20/only-one-door-reverse/research/poki-saws-terrain-comparison.json)只检查固定区域，不是全游戏得分。不是手机实测。

飞鸟[当前五关浏览器](../2026-11-20/only-one-door-replica/tests/poki-flappy-browser.json)、[12组分支](../2026-11-20/only-one-door-replica/tests/poki-flappy-fidelity-final.log)、[222路线](../2026-11-20/only-one-door-replica/tests/poki-flappy-routes-final.log)通过；node tests/poki-flappy-fidelity.js，ego-browser nodejs < tests/poki-flappy-browser.mjs。[拍翅对照](../2026-11-20/only-one-door-reverse/research/poki-flappy-jump-comparison.json)、[收刺对照](../2026-11-20/only-one-door-reverse/research/poki-flappy-squeeze-comparison.json)、[地形像素](../2026-11-20/only-one-door-reverse/research/poki-flappy-terrain-comparison.json)不等于全游戏评分。不是手机实测。

重力[五关当前浏览器](../2026-11-20/only-one-door-replica/tests/poki-gravity-browser.json)、[12组错路/重开](../2026-11-20/only-one-door-replica/tests/poki-gravity-fidelity-final.log)、[222路线](../2026-11-20/only-one-door-replica/tests/poki-gravity-routes-final.log)；node tests/poki-gravity-fidelity.js、tests/poki-gravity-comparison.js；ego-browser nodejs -e加载tests/poki-gravity-browser.mjs。另有[轨迹对照](../2026-11-20/only-one-door-reverse/research/poki-gravity-physics-comparison.json)和[地形对照](../2026-11-20/only-one-door-reverse/research/poki-gravity-terrain-comparison.json)，不是全量精确1:1或手机实测。

[当前五关浏览器](../2026-11-20/only-one-door-replica/tests/poki-changing-browser.json)、[13组主线/错路/重开](../2026-11-20/only-one-door-replica/tests/poki-changing-fidelity-final.log)、[222路线](../2026-11-20/only-one-door-replica/tests/poki-changing-routes-final.log)。node tests/poki-changing-fidelity.js；ego-browser载tests/poki-changing-browser.mjs（TaskSpace11/p4）。[四段轨迹](../2026-11-20/only-one-door-reverse/research/poki-changing-physics-comparison.json)、[五幅地形](../2026-11-20/only-one-door-reverse/research/poki-changing-terrain-comparison.json)。不代表手机/全分支精确1:1。

第十五门原作使用TaskSpace11/p1；前三关原始输入与像素日志见[fifteenth-door-raw](../2026-11-20/only-one-door-reverse/research/poki-live/fifteenth-door-raw)。重载后WebGL读回降至约44秒11..16帧；rAF后setTimeout采样得到清空黑帧，compositor clip也超时，均不能算游戏失败/成功证据。本地第十五门尚无新浏览器验收。

第十五门原作完整路线已确认：[迷宫最终进门](../2026-11-20/only-one-door-reverse/research/poki-live/fifteenth-door-raw/poki15-4-final-door-align-success.json)、[第五关成功与完成地图](../2026-11-20/only-one-door-reverse/research/poki-live/fifteenth-door-raw/poki15-5-earlier-giant-trigger-retreat.json)、[独立第十六关后继](../2026-11-20/only-one-door-reverse/research/poki-live/fifteenth-door-raw/poki15-5-independent-sixteenth-layout.png)。rAF-only采样已恢复；墙钟延迟不能用于精确物理拟合。本地15门尚无新验收。

[五关当前浏览器](../2026-11-20/only-one-door-replica/tests/poki-loop-browser.json)、[15组机关/错路/重开](../2026-11-20/only-one-door-replica/tests/poki-loop-fidelity-final.log)、[222路线](../2026-11-20/only-one-door-replica/tests/poki-loop-routes-final.log)。node tests/poki-loop-fidelity.js；ego-browser载tests/poki-loop-browser.mjs（TaskSpace11/p4）。[三段轨迹](../2026-11-20/only-one-door-reverse/research/poki-loop-physics-comparison.json)、[五幅地形](../2026-11-20/only-one-door-reverse/research/poki-loop-terrain-comparison.json)。不代表手机/精确1:1。

第十六门原作仍用TaskSpace11/p1；[原始输入与像素](../2026-11-20/only-one-door-reverse/research/poki-live/sixteenth-door-raw)。第一关成功分三段记录，另有[独立第二关后继](../2026-11-20/only-one-door-reverse/research/poki-live/sixteenth-door-raw/poki16-1-independent-after-door-animation-0-initial.png)。传送粒子不作死亡；实际死亡提示区域另测。尚缺第一关整段复验和16门本地浏览器/错路/重开验收。

第二关重试须原地准备，不能先向右走入出生开坑。[完整像素采样](../2026-11-20/only-one-door-reverse/research/poki-live/sixteenth-door-raw/visible-canvas-capture-harness.mjs)读取/tmp/poki16-visible-config.json；[低开销采样](../2026-11-20/only-one-door-reverse/research/poki-live/sixteenth-door-raw/lean-visible-capture.mjs)读取/tmp/poki16-lean-config.json，使用taskSpaceId和page选择已恢复的浏览器标签。后者缓存320×180当前可见帧，输入释放后再编码图像；跳跃按采样帧数保持。浏览器恢复后Canvas由1280×720变为1672×940，移动传送口检测须覆盖实际抗锯齿颜色。第二、三关已各有完整原作成功录像和独立后继；墙钟和采样帧率仍不能当成原作物理常量。

2026-11-25原作使用TaskSpace1/p1，当前留在完成地图，输入已释放。[第四关完整成功](../2026-11-20/only-one-door-reverse/research/poki-live/sixteenth-door-raw/poki16-4-delayed-last-wall-wrap.json)、[第五关完整成功](../2026-11-20/only-one-door-reverse/research/poki-live/sixteenth-door-raw/poki16-5-walk-buttons-and-left-door-return.json)均有独立后继。仍需16-1整段复验、本地五关及结尾当前浏览器/错路/重开/回归；采样帧数和墙钟不能直接当源物理常数。

### 2026-11-25 · 终门本地重建与实测

[当前五关](../2026-11-20/only-one-door-replica/tests/poki-finale-browser.json)、[浏览器错路/重开及结尾](../2026-11-20/only-one-door-replica/tests/poki-finale-browser-negative.json)、[16项机制](../2026-11-20/only-one-door-replica/tests/poki-finale-fidelity-final.log)、[222路线](../2026-11-20/only-one-door-replica/tests/poki-finale-all-routes-final.log)、[RGB对照](../2026-11-20/only-one-door-reverse/research/poki-finale-terrain-comparison.json)。当前浏览器TaskSpace1/p2；8775启动动作保存在../.trae/environments/run.json。浏览器检查先关闭该页缓存并核对postFinale及关卡机关，旧缓存跑通不能算当前验证。

主机关与本地主要路线已通过，精确1:1仍未完成。16-1原作成功仍是三段连续记录，整段重录待补；16-2本地采用明确等待及填回时序，原作横推的两种时机、额外落块和门速度需标定；16-3升台一侧碰撞、隐形台边界和下门轨迹未精确量取；16-4锯端点/周期、末门柱缩去方式与源画面108高可见头部尚有差异，本地最后等0.3秒，原作等24采样帧，二者不得写成相同参数；16-5当前只降低跑速，原作是否整体时间缩放、巨型轮廓、抖屏和门动画未标定；未编号结尾返回的是本地选关，原作地图/恶魔眼动画尚未完整复刻。剩余PartII及后续主线、全量清点、前门支路和手机未验收。

### 2026-11-25 · Balls 本地重建与核验

Balls五个本地草稿已替换并在当前浏览器通关；第2至5关原作/本地主机关、错路和重开通过，累计84条主路线记录。首关慢追随只是可玩草稿，完整来源输入和近身追随机制尚缺，不计入核验。222是工作槽数，85个实现带reference，精确1:1全false、真实总数仍null。 [Balls来源与差距](../2026-11-20/only-one-door-reverse/research/poki-size-live-observations.json)

执行`node tests/poki-balls-fidelity.js`（9检查）、`node tests/play.js`（222/222）；当前Ego浏览器记录`tests/poki-balls-browser.json`与`tests/poki-balls-browser-negative.json`。后者含第2至5关错路/R重开，前者记录五圆逐一接触。五秒持续承载、既有锯8检查和终门16检查通过。`research/poki-balls-pixel-comparison.json`仅证明配色与标明静态区域吻合，不代表整帧或时序匹配。

### 2026-11-25 · Platforms归位与Part II入口恢复

Platforms复玩已正确归1-6-1至5，旧2-2重复计数撤回。当前84条来源/本地主路线、85个带reference实现；原作总数仍未核实，精确1:1全部false。真正Part II第二门已进入并采到绿色方柱/刺坑初态，尚未通关。 [地图与编号纠正](../2026-11-20/only-one-door-reverse/research/poki-second-door-live-observations.json)

当前验证见`tests/poki-platforms-refresh-browser.json`：五条主线、十条错路和五次R重开。第三关不跳被挤落、顶层等待随塔坠落均应失败；第四关后方台消失保留。旧poki-shapes-browser报告只对应错误工作编号下的历史实现，不能用于当前2-2验收。

### 2026-11-25 · 真正Part II第二门首关

真正Part II第二门首关已重建推箱填坑并通过当前浏览器主线、两错路、停推和R。来源/本地主路线85条、带reference实现86；本地现有218条运行路线通过，旧222仅历史工作槽数。来源首关分段留证，精确1:1及真实原作总数仍未核实。 [当前来源与推箱反例](../2026-11-20/only-one-door-reverse/research/poki-part-two-shapes-live-observations.json)

`tests/poki-part-two-shapes-browser.json`含通关、直走落刺、提前上箱落刺、停推四段；`poki-part-two-shapes-retry.json`确认R重开。六项推箱检查、218条路线及共享/Balls/终门回归通过。首次浏览器加载旧core导致方块字段缺失，已禁用缓存并校验当前stepPushable后重跑通过。

### 2026-11-25 · 真正Part II第二门第二关

真正Part II第二门前两关已重建并通过当前浏览器主路、错路和R。当前86条来源/本地主路线、87个reference实现、219条本地运行路线；第2关连续来源录像确认三格后继。精确1:1、真实总数和手机仍未核验。 [当前原作与回挤/断口反例](../2026-11-20/only-one-door-reverse/research/poki-part-two-shapes-live-observations.json)

[当前浏览器三条路线](../2026-11-20/only-one-door-replica/tests/poki-part-two-second-browser.json)确认主路过门、直走回挤落洞与绕块末端落空；R恢复、首关六项、219路线及既有fidelity通过。新增初态地形IoU为0.9994798890429958。梁端等待分支仍未验收。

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

运行 node tests/play.js 检查222条路线；poki-part-two-projectile-browser.mjs 用浏览器动画循环内的键盘事件验收，包含11条对照路线、R和自动连续链。poki-part-two-projectile-compare.py 独立核对五张初始蓝色像素掩码，排除门轮廓，不能替代完整画面或碰撞验收。

### 2026-11-25 · 第八自动弹跳组前三关重建

第八自动弹跳组前三关原作过门并在本地浏览器走通，连续进入第四关；117条已核来源、118个reference、222条本地路线。10条对照、R、初始蓝色像素通过；第一关失败碰撞/时序仍有差距，第四原作未过门，精确1:1与手机待核。 [第八组来源与浏览器证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-eighth-checkpoint.json)

part-two-bounces.js 替换2-8-1..3；自动弹跳在落地触点处理后发起，manualJumpDisabled 保留原作按跳不改弹高。第四、五关仍待原作取证。

### 2026-11-25 · 第八组后两关重建与五关连续实玩

第八组五关原作和本地浏览器均过门，五关连续进入第九组；119条已核来源、120个reference、222条本地路线。后两关初始/机关蓝色地形掩码0差异；精确时序、碰撞、完整画面与手机仍未通过。 [第八组当前证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-eighth-checkpoint.json)

第八组五关原作和本地浏览器均过门，本地五关连续进入2-9-1；初始及机关前后蓝色地形掩码匹配。第四自动跳延迟、天花板/长排时序与碰撞仍为重建参数；第五中央坑由近落地才逐渐展开，晚第三跳与停中央两条本地替代路线也能过门，原作同输入尚未对齐；本地无顶空跳最高头部y=7并存活，原作同输入/上边界死法仍未对齐；前三关已有失败碰撞/单段证据缺口、动态原生全RGB、HUD、角色和门轮廓、地图、真实总数与手机待核。精确1:1未通过。

### 2026-11-26 · 第九组重建与五关连续实玩

第九组五关原作和本地浏览器均过门，本地五关连续进入2-10-1；124条已核来源、125个reference、222条本地路线。十三项蓝色地形掩码0差异；精确1:1与手机仍未通过。 [第九组当前证据](../2026-11-20/only-one-door-reverse/research/poki-part-two-ninth-checkpoint.json)

第九组五关原作已过门，第三关原作仍为三段连续接续证据；五关本地浏览器主路、机关复位和五关连续后继均验证。十三项初始/机关蓝色地形掩码匹配，第二关原生PNG经最近邻缩放作几何对照；本地18宽角色、420起跳速度及墙体/圆锯/门/假台触发均为重建参数，失败窗口、精确碰撞和时序、原生动态全RGB、HUD、门与角色、地图、真实总数及手机待核；精确1:1未通过。
