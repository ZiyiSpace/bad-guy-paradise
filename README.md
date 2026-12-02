# 坏蛋乐园 · 奇诡机械童话

本分支提供 V2 可玩样板，默认进入游戏首页。手机竖屏可浏览首页，关卡内再引导横屏。首门五关提供近景与全景切换。实现决策、真实运行截图、验收范围与资产清单见 [V2 说明](docs/v2/README.md)。下方公网入口及 r130 说明对应此前生产版本。

基于原生 JavaScript 与 Canvas 2D 的横版陷阱闯关项目，共 222 个运行关卡。包含完整游戏源码、移动端界面、钟楼像素骑士与背景资源、本机存档、排行榜服务端、研究脚本及开发记录。

**在线试玩：<https://door.ziyi.pp.ua/>**

当前游戏版本为 `r130-mobile-fullscreen-hud`。手机竖屏时提示横放，横屏画布铺满视口，关卡状态、功能按钮、左右方向键和跳跃键以安全区 Overlay 叠在画面上；支持的浏览器可在点击后进入全屏。暂停菜单包含选关、排行榜、玩家与存档、音效和按钮大小设置。

## 本地运行

需要 Node.js 18 或更新版本。游戏没有 npm 第三方依赖。

```bash
git clone https://github.com/ZiyiSpace/bad-guy-paradise.git
cd bad-guy-paradise
npm start
```

打开 <http://127.0.0.1:8775/>。也可以直接使用：

```bash
node .trae/environments/scripts/run-only-one-door.mjs
```

电脑操作：方向键 / A、D 移动，空格 / W 跳跃，R 重开。手机需要横屏，左侧移动、右侧跳跃。

手机在同一局域网中访问：

```bash
OOD_HOST=0.0.0.0 OOD_PORT=8776 npm start
```

然后在手机中打开 `http://电脑局域网IP:8776/`。

## 检查与打包

```bash
npm test
npm run build
```

`npm test` 按关卡中已有的输入路线检查全部 222 关。它验证运行时路线，不等于浏览器键盘或手机真机验收。

`npm run build` 在根目录生成 `dist/` 和 `dist-manifest.json`，保留经典脚本顺序，将脚本及 CSS 打包为带内容哈希的文件。已有输出目录时构建会停止，以保留旧发布包。指定一个新的输出目录：

```bash
npm run build -- /absolute/path/to/new-release
```

上传 `dist/` 内的站点文件即可部署静态游戏；排行榜 Worker 单独部署。

## 目录

| 路径 | 内容 |
| --- | --- |
| `2026-11-20/only-one-door-replica/outputs/` | 当前前端入口、67 个脚本、CSS 与游戏资源 |
| `2026-11-20/only-one-door-replica/server/` | Cloudflare Worker 排行榜与 SQL 表结构 |
| `2026-11-20/only-one-door-replica/scripts/` | 发布打包脚本 |
| `2026-11-20/only-one-door-replica/tests/` | 关卡路线、浏览器输入、几何与绘制检查脚本 |
| `2026-11-20/only-one-door-reverse/` | 关卡考据、来源、历史版本与研究脚本 |
| `code-wiki/` | 架构、运行时、关卡数据与开发说明 |
| 根目录中文文档与验收目录 | 每轮修改记录、运行证据、前后对照和可回溯版本 |
| `docs/archive-manifest.json` | 原始文件逐项清单、校验值与存放位置 |

## 完整原始资料

本项目原工作目录约 5.02 GB，包含约 5.07 万个文件。源码、运行资源、测试脚本、文档和主要验收截图在 Git 中。大型逐帧图片、测试运行数据与工作区历史打包文件保存在本仓库的 [完整资料 Release](https://github.com/ZiyiSpace/bad-guy-paradise/releases/tag/project-archive-2026-12-02)，保持原始路径。

下载该 Release 的三个 `*.tar.gz` 附件，在仓库根目录依次解压，即可恢复研究与测试所需的完整数据：

```bash
tar -xzf research-evidence.tar.gz
tar -xzf test-evidence.tar.gz
tar -xzf workspace-evidence.tar.gz
```

附件校验值与恢复说明见 [资料归档说明](docs/ARCHIVES.md)。系统 Finder 元数据 `.DS_Store` 不公开；个人浏览器配置、登录凭据和玩家私有存档不在上传范围中。

## 存档与排行榜

玩家身份和关卡进度保存在当前浏览器；原网址下的已有进度继续继承。无需注册登录。存档页面可导出 / 导入文件。

共享排行榜只同步昵称、玩家标识和每关最佳完整挑战成绩。前端默认连接现有公网排行榜；克隆项目后本地游戏可直接运行，部署独立榜单时需配置 Worker、数据库和允许的来源，并调整客户端地址。服务端源码与建表脚本均保留，不包含生产数据库数据。

## 当前验证范围

全量 222 关脚本路线通过。公网新版在浏览器触屏模拟中通过全屏尺寸、第一关双指通关、较低高度横屏、按压反馈、暂停恢复与横竖屏切换；电脑版保留键盘操作。

手机实物设备验收、全量真人 / 浏览器输入通关和原版全量逐帧一致性尚未完成。历史记录保留当时状态；最新结果优先查看 [手机全屏 HUD 公网发布记录](手机全屏HUD公网发布记录_20261202.md) 和 [电脑版发布记录](电脑版机械童话公网更新记录_20261201.md)。
