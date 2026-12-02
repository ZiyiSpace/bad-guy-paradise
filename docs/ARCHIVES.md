# 完整项目资料归档

仓库 main 分支保存完整运行源码、前后端资源、测试及研究脚本、开发文档与主要验收资料。大型原始数据保存为本仓库 Release 附件，避免把数万张逐帧图片和大型 JSON 放进每次 Git 克隆。

下载入口：<https://github.com/ZiyiSpace/bad-guy-paradise/releases/tag/project-archive-2026-12-02>

| 附件 | 原始文件数 | 内容 |
| --- | ---: | --- |
| `research-evidence.tar.gz` | 40,383 | 原作考据目录中的逐帧图像和超过 128 KiB 的原始 JSON |
| `test-evidence.tar.gz` | 5,688 | 测试目录中的截图和超过 128 KiB 的运行数据 |
| `workspace-evidence.tar.gz` | 4 | 工作区截图及已有 HTML 分享包 |

Git 中保留的原项目文件为 4,632 个；合计公开保留 50,707 个原始文件。另新增仓库 README、运行/测试/打包入口、忽略规则与本归档说明。3 个 `.DS_Store` 文件不公开。

## 校验与恢复

每个附件的 SHA-256、大小及全部成员文件的 SHA-256 见 [archive-manifest.json](archive-manifest.json)。

下载三个附件到仓库根目录后，可以用以下命令验证压缩包：

```bash
python3 - <<'PY'
import hashlib, json
from pathlib import Path
manifest = json.loads(Path("docs/archive-manifest.json").read_text())
for asset in manifest["assets"]:
    path = Path(asset["name"])
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            sha.update(chunk)
    assert path.stat().st_size == asset["bytes"], path
    assert sha.hexdigest() == asset["sha256"], path
    print(path, "OK")
PY
```

校验通过后解压，恢复原目录：

```bash
tar -xzf research-evidence.tar.gz
tar -xzf test-evidence.tar.gz
tar -xzf workspace-evidence.tar.gz
```

这些归档只补入 Git 中没有跟踪的原始数据，不覆盖源码。归档数据在 `.gitignore` 中保留忽略规则，恢复后不会被重复提交。

## 文件定位

清单中每个成员的 `location` 为 `git` 或附件文件名。`path` 是相对于仓库根目录的原路径，`bytes` 和 `sha256` 用于复核。

例如研究脚本与小型观察记录可直接在 Git 中阅读；脚本需要的逐帧 PNG 与大型运行 JSON 则在对应附件中。主游戏、全量路线检查和静态发布构建不需要下载归档即可运行。

这是本次上传时的完整项目快照。后续新增的原始数据可以按新的 Release 再归档，当前附件与清单用于核对这一次快照。
