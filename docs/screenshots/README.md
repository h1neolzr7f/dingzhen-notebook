# 截图来源与复现

本目录两张 PNG 是现有 `apps.desktop.gui.MainWindow` 的实际 Qt 渲染结果，使用 `QWidget.grab()` 直接保存，没有重新绘制界面或替换控件。为避免打开用户桌面窗口，脚本使用 Qt 的 `offscreen` 平台；它证明界面可渲染，不代表已完成桌面交互测试。

| 文件 | 合成样例 | 展示内容 |
| --- | --- | --- |
| `desktop-review.png` | `samples/golden/verified_wrong` | 原图与可校对字段并排，用户答案 B、预设答案 C |
| `desktop-needs-review.png` | `samples/golden/missing_official_explanation` | 解析为空时显示缺失字段提示 |

样例图片和 OCR sidecar 均来自仓库，不涉及真实试卷。Mock OCR 读取预置文本，不对像素做真实识别；这些截图不能用作准确率、真实用户或平台授权的证据。样例图中个别长行的截断来自原有 fixture，本轮未修改它们。

在已安装桌面依赖的 Python 3.12 环境中，从仓库根目录执行：

```powershell
.\.venv\Scripts\python.exe scripts/capture_demo_screenshots.py
```

脚本只读两个 golden 样例，在 `data/` 下创建独立临时目录用于空数据库和运行状态，结束后清理；它不会读取已有的个人数据库，不启动手机采集、LAN 接收或 AI 请求。输出固定为本目录两张 PNG。Windows offscreen 环境会从系统已安装的微软雅黑加载中文字体，字体不会打包进仓库。

界面里“粉笔官方解析”等名称沿用现有产品；截图中的答案与解析都是合成样例内容。

## English

These PNGs are direct `QWidget.grab()` captures of the existing PySide6 `MainWindow`, rendered with Qt's offscreen platform. No UI was redrawn. They demonstrate rendering and mock review states, not interactive desktop testing or OCR accuracy.

Run `python scripts/capture_demo_screenshots.py` from the repository root in a Python 3.12 environment with desktop dependencies. It uses only the two checked-in synthetic golden fixtures, creates a temporary isolated database under `data/`, and does not start device capture, LAN receiving or AI requests. Mock OCR reads fixture sidecars. On Windows, the script registers the installed Microsoft YaHei font for Chinese rendering without distributing that font.
