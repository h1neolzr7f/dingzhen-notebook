# 丁真笔记本

把已完成试卷的截图整理为本地错题本：导入、OCR、人工校对、复习和组卷。桌面端使用 Python / PySide6，Android 端负责采集和本机错题管理。

[English](README_EN.md) · [下载](https://github.com/h1neolzr7f/dingzhen-notebook/releases) · [使用指南](docs/user-guide.md) · [更新记录](CHANGELOG.md) · [路线图](ROADMAP.md)

> 非官方项目，与粉笔、猿辅导、今知没有隶属或合作关系。软件不登录粉笔，不索要密码、Cookie 或 Token；只处理你已经完成、且有权查看的试卷。缺少官方答案或解析的题目需要人工校对，AI 不能代填或覆盖官方字段。

## 桌面预览

![桌面校对界面，展示合成题目的原图、答案和解析](docs/screenshots/desktop-review.png)

实际 PySide6 窗口的 Qt 渲染截图，使用仓库 `samples/golden/verified_wrong` 合成样例。左侧保留题目截图，右侧核对题干、选项、用户答案和解析。图中的“粉笔官方解析”是现有界面字段名称，展示内容是合成测试数据，不是真实试卷。

![缺少解析时的桌面校对界面](docs/screenshots/desktop-needs-review.png)

第二张使用 `missing_official_explanation` 样例，展示缺少解析时的提示。两张图均使用 **Mock OCR** 读取预置文本，只演示处理流程，不代表实际 OCR 准确率。复现方法见[截图说明](docs/screenshots/README.md)。

## 能做什么

- **整理截图**：批量导入、去重、题目与解析分组，保留原始截图作为证据。
- **人工校对**：缺答案、缺解析或内容冲突时进入待校对；校对结果与原图分开保存。
- **复习与组卷**：记录复习阶段，导出错题卷、解析册和今知兼容错题包。
- **手机与电脑配合**：Android 采集截图，电脑运行 OCR；通过导入导出在两端交换题目。
- **可选本机 AI**：提供学习分析，分析结果与官方答案、解析分开存储。

本地数据默认保存在 `data/`，导出文件在 `exports/`。手机不运行 PaddleOCR；首次使用电脑端真实 OCR 需要下载模型。

## Windows 开始使用

1. 安装 **Python 3.12 x64**，或按仓库启动脚本提示通过 uv 安装。
2. 从 [Releases](https://github.com/h1neolzr7f/dingzhen-notebook/releases) 下载 Windows 一键包，按对应发布说明核对 SHA-256，完整解压后阅读 `先看这个.txt`。
3. 双击 `一键开始.bat` 试用界面。它默认使用 **Mock OCR**，不会识别任意新截图；要处理自己的截图，请运行 `start_windows.bat` 安装并启用 PaddleOCR。

首次启动会安装依赖。Mock 模式不下载 OCR 模型，但依赖安装仍可能需要网络。遇到识别错误，请对照原图校对，不要把“字段齐全”当成“内容一定正确”。

### Android

从同一 [Release](https://github.com/h1neolzr7f/dingzhen-notebook/releases) 下载 APK。先在粉笔官方 App 中登录并打开已完成试卷，再进入采集端。自动翻页需要用户手动授予相关权限，也可以选择手动翻页。

采集后将截图传入电脑识别，再把试卷 JSON 或错题包导回手机。具体步骤见[Android 说明](docs/p4-android-capture.md)。当前 APK 使用 **debug 证书**，适合个人侧载，不应作为应用商店发行包。

## 从源码运行

在 Windows PowerShell 中执行，使用 Python 3.12：

```powershell
git clone https://github.com/h1neolzr7f/dingzhen-notebook.git
cd dingzhen-notebook
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
.\.venv\Scripts\python.exe -m apps.desktop.main --ocr-engine mock
```

真实 OCR 使用 `requirements-ocr.lock` 和 `--ocr-engine paddle`，也可以直接运行 `start_windows.bat`。项目当前声明支持 Python `>=3.12,<3.13`。

## 开发与验证

```powershell
.\.venv\Scripts\python.exe -m pip install pytest==9.0.3
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```

CI 在 Windows / Python 3.12 上执行 pytest。`samples/golden/` 提供合成截图和预期结果，用于检查字段完整性、证据保留、去重和持久化等行为；Mock 测试通过不等于真实 OCR 或真机采集通过。

Android 单元测试需要 JDK 17 和 Android SDK 35；准备好[开发环境](CONTRIBUTING.md)后，在 `apps/android-capture/` 下运行 `.\gradlew.bat testDebugUnitTest`。本轮文档更新的具体本地验证范围见[验证记录](docs/screenshots/verification.md)。

```text
apps/desktop/          PySide6 桌面界面与处理流程
apps/android-capture/  Android 采集端
packages/              OCR、数据、复习、分析与导出模块
samples/golden/        合成截图与预期结果
tests/                 单元与集成测试
scripts/               启动、验证与打包脚本
```

## 反馈、贡献与许可

Bug 请附版本、系统、复现步骤和脱敏日志。文档、校对流程、导出兼容性及测试改进都可以提交；开始前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

请勿在 Issue、PR 或截图中上传真实试卷、账号、配对密钥或个人数据库。项目不支持绕过登录、付费或其他访问控制；详情见[负责任使用](RESPONSIBLE_USE.md)、[免责声明](DISCLAIMER.md)和[安全报告方式](SECURITY.md)。

代码采用 [MIT License](LICENSE)，不授予任何第三方试卷内容、商标或平台数据的权利。
