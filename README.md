# 净稿 / JingGao · Preview 3

**[下载完整 MIT 源码 ZIP（164 个文件）](https://github.com/qiannian077/jinggao-open/raw/refs/heads/main/Jinggao-Preview3-MIT-source.zip)**

当前以源码压缩包发布。请先下载、解压，再在解压后的项目根目录按下文运行；下文文件路径均指压缩包内。此版本未公开 EXE。


**本地文件脱敏工作台。** 识别常见敏感数据，人工逐条复核，生成一份新的脱敏副本，不修改原件。面向 Word、Excel、TXT、CSV 和低复杂度可提取文字 PDF。开源版本发布自研源码，第三方依赖由用户从官方渠道安装。

## 功能

- 中文姓名、联系方式、地址、证件与账号等候选识别；每条结果支持复核，不保证发现所有敏感内容。
- DOCX 支持正文、表格、受支持的页眉/页脚等。XLSX 可纳入隐藏工作表与隐藏行、列。复杂对象与不支持的文件结构会被拒绝。
- PDF 使用 PDFium/pypdfium2 与 pypdf。遮盖选择将像素直接覆写，导出一份全新 **144 DPI 图像 PDF**，不复制原文字层、原文件元数据或附件。输出不能选中文字、搜索或复制原文字。逐页预览使用与导出相同的方法。扫描件、图文混排、独立旋转字形、隐藏文字、复杂结构等不受支持。
- UTF-8 TXT/CSV 支持复核替换；CSV 可添加文本安全前缀。
- 处理端仅监听 `127.0.0.1`；应用无云端模型、文档上传服务、遥测或管理员权限要求。打开网页不等于向网站上传文件。浏览器自身的网络/更新行为不由项目控制。
- 附带五份明确虚构的练习样例，邮件均使用保留域名 `example.invalid`，号码使用占位符。

## 快速运行

安装 Python 3.12 或 3.14 后，在项目根目录运行：

```bash
python -m venv .venv
# 在 macOS/Linux:
.venv/bin/python -m pip install -r app/requirements.txt
.venv/bin/python app/server.py
```

Windows 10/11 x64 建议采用官方渠道安装 Python 3.14 x64 与微软 Visual C++ v14 x64 运行组件，再使用精确轮子 SHA 锁：

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip --isolated install --only-binary=:all: --require-hashes --index-url https://pypi.org/simple -r requirements-win-lock.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe app\server.py
```

第一次安装依赖需要联网；正常处理文件时可断网。若平台/版本/哈希不匹配，请停止，不忽略错误。具体参考 `Windows使用说明.txt`。点击界面“退出净稿”结束本机后台；只关闭浏览器窗口不等于退出。

## 源码结构

- `app/`：Python 识别、复核、Office 与 PDF 处理、本地 HTTP 服务。
- `app/static/`：浏览器界面（HTML/CSS/JS）。
- `app/examples/`：虚构样例。
- `open-source/`：Windows 本地构建脚本及样例生成器。
- `third-party-licenses/`：实际依赖的许可文本；项目 MIT 不覆盖这些第三方内容。
- `requirements-win-lock.txt`、`build-manifest.json`：Windows 精确依赖锁、SHA256 与来源。
- `构建验证.json`：测试状态和明确限制。
- `DEPENDENCIES.md`、`DISTRIBUTION.md`：依赖与分发边界。

## 测试与限制

已有 16/16 PDF 像素独立对照、5 种拒绝路径、5 种示例文件、真实 localhost HTTP API、Python AST 与 JS 语法测试通过；PDF 展示图已通过与导出一致性核验。未完成真实浏览器 UI 或 Windows 双击实机测试。此源码包不包含单文件 EXE、CPython、第三方 DLL/wheel 或历史发行资产。Windows launcher 本地构建方法见 `BUILD.txt`；对外分发完整二进制需额外核实运行库授权。

本工具不是法律合规或匿名化认证。文件上限 12 MiB，PDF 最多 20 页；格式、候选、隐藏内容和其他限制见 `app/先读我.txt`。导出后务必人工逐页检查，保留或未识别内容仍可能含敏感信息。

## 贡献与安全

欢迎修复问题、提交可复现的测试或改进识别规则。仅使用虚构/脱敏样例，不要在公开 Issue、PR 或日志中上传真实文件、密钥、身份信息或敏感业务资料。发现可能导致漏遮盖、安全或隐私问题时，请先报告不含真实敏感内容的最小复现；避免公开披露真实数据。

## 许可证

本项目自研源码与自有文档使用 [MIT License](LICENSE)（Copyright (c) 2026 qiannian077）。第三方材料保留其各自的许可及版权声明，详见 `NOTICE.txt`、`DEPENDENCIES.md` 和 `third-party-licenses/`。MIT 不表示授予第三方运行库的再分发权。
