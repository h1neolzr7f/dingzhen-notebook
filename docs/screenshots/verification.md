# 本地验证记录

日期：2026-08-31。基础源码快照：`db36648b2fbe02acfefdad1511cf2db576bfe8e4`。

本次修改仅涉及 README、英文 README、截图及说明、截图脚本和忽略文档验证环境的规则；未修改应用核心功能。

## 环境

Windows，CPython 3.12.12，独立 `.venv-docs` 环境。为了进行这次有限验证，安装了桌面渲染和测试所需的依赖子集，没有安装 PaddleOCR 或连接 Android 设备。

实际主要依赖：PySide6 6.11.2、SQLAlchemy 2.0.52、Pillow 12.3.0、pydantic 2.13.5、pydantic-settings 2.15.0、pytest 9.1.1、Jinja2 3.1.6、reportlab 5.0.1、PyMuPDF 1.28.2。它们与仓库锁文件不完全一致，因此该结果不是锁定发行环境的完整复现。没有改写项目锁文件或支持的 Python 范围。

## 执行结果

```powershell
.\.venv-docs\Scripts\python.exe scripts/capture_demo_screenshots.py
```

退出码 0，生成两张 1280 × 840 PNG。人工查看后确认中文字段可读、原图及校对字段有显示；缺失解析样例的解析框为空并显示缺失字段。

```powershell
.\.venv-docs\Scripts\python.exe -m pytest tests/integration/test_golden_contract.py tests/integration/test_desktop_persistence.py tests/unit/test_core_data.py tests/unit/test_ocr_parser.py tests/unit/test_mistake_package_and_review.py tests/unit/test_ai_service.py -o addopts= -q -p no:cacheprovider
```

结果：**25 passed in 1.70s**，退出码 0。所选既有测试涉及 golden 合约、字段与证据完整性、SQLite 持久化、OCR 文本解析、错题包与复习、AI 服务边界。

## 未验证范围

- 没有运行全量测试、GitHub Actions 或 Android Gradle 测试。
- 没有运行 PaddleOCR、下载模型、评估真实截图识别准确率。
- 没有连接手机、运行自动翻页或验证 Android 权限与系统兼容性。
- 没有安装发行包、校对发布附件与源码的二进制对应关系。
- 没有读取私人试卷、现有本地数据库或第三方账号。

截图脚本显式使用 Mock 引擎，绕过交互式文件选择并调用现有导入、分组和校对方法加载 fixture；它不是人工完整操作流程的录像。

## English summary

On 2026-08-31, 25 selected existing tests passed in 1.70 seconds on Windows / Python 3.12.12. Two real Qt offscreen screenshots were produced from synthetic golden fixtures. Dependencies were a desktop/test subset and differed from the repository lockfile. This was not a full test run, locked-release reproduction, PaddleOCR evaluation, Android device test or installer validation.
