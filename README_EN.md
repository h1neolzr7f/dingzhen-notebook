# Dingzhen Notebook

A local workbook for screenshots of papers you have already completed: import, OCR, manual review, revision and printable question sets. The desktop app uses Python and PySide6; the Android app handles capture and local question management.

[中文](README.md) · [Downloads](https://github.com/h1neolzr7f/dingzhen-notebook/releases) · [User guide (Chinese)](docs/user-guide.md) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md)

> This is an unofficial project, not affiliated with Fenbi, Yuanfudao or Jinzhi. It does not log into Fenbi or request passwords, cookies or tokens. Only process completed papers you are authorized to view. Missing official answers or explanations require manual review; AI must not supply or overwrite those fields.

## Desktop preview

![Actual desktop review UI with a synthetic question](docs/screenshots/desktop-review.png)

This is a Qt-rendered capture of the actual PySide6 window using the synthetic `samples/golden/verified_wrong` fixture. The source screenshot stays beside the editable question, answers and explanation. The UI label referring to an official Fenbi explanation is part of the application; the displayed content is synthetic test data, not a real paper.

![Review UI showing a missing explanation](docs/screenshots/desktop-needs-review.png)

The second screenshot uses `missing_official_explanation` to show the missing-field prompt. Both use **Mock OCR**, which reads fixture text. They demonstrate the workflow, not real OCR accuracy. See [reproduction instructions](docs/screenshots/README.md).

## Features

- Import screenshots in batches, deduplicate them and group question and explanation pages while preserving source images.
- Review missing or conflicting fields manually; store corrections separately from the original screenshots.
- Track revision stages and export question sets, explanation booklets and Jinzhi-compatible mistake packages.
- Capture on Android, recognize on the desktop, and exchange questions through import and export.
- Optionally run local AI study analysis, stored separately from official answers and explanations.

Desktop data defaults to `data/` and exports to `exports/`. Android does not run PaddleOCR. Real desktop OCR requires an initial model download.

## Windows setup

1. Install **Python 3.12 x64**, or use uv as described by the startup scripts.
2. Download the Windows bundle from [Releases](https://github.com/h1neolzr7f/dingzhen-notebook/releases), check its SHA-256 against the matching release notes and extract it fully. Read `先看这个.txt` first.
3. Launch `一键开始.bat` to try the interface. It uses **Mock OCR**, which cannot recognize arbitrary new screenshots. Use `start_windows.bat` to install and enable PaddleOCR for your own screenshots.

The first launch installs dependencies. Mock mode skips OCR model downloads, but dependency installation may still need a network connection. Review recognized text against the source image: complete fields do not guarantee correct content.

### Android

Download the APK from the same [release page](https://github.com/h1neolzr7f/dingzhen-notebook/releases). Log into the official Fenbi app yourself and open a completed paper before starting capture. Automatic page turning requires permissions granted by the user; manual page turning is also available.

Transfer screenshots to the desktop for recognition, then import the paper JSON or mistake package back into the phone. See the [Android guide (Chinese)](docs/p4-android-capture.md). The current APK uses a **debug signing certificate** and is intended for personal sideloading, not app-store distribution.

## Run from source

Use Python 3.12 in Windows PowerShell:

```powershell
git clone https://github.com/h1neolzr7f/dingzhen-notebook.git
cd dingzhen-notebook
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
.\.venv\Scripts\python.exe -m apps.desktop.main --ocr-engine mock
```

For real OCR, use `requirements-ocr.lock` and `--ocr-engine paddle`, or run `start_windows.bat`. The declared Python range is `>=3.12,<3.13`.

## Development and checks

```powershell
.\.venv\Scripts\python.exe -m pip install pytest==9.0.3
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```

CI runs pytest on Windows with Python 3.12. The synthetic fixtures in `samples/golden/` cover field completeness, evidence preservation, deduplication and persistence, among other behavior. Passing mock tests does not establish OCR accuracy or physical-device capture reliability.

Android unit tests require JDK 17 and Android SDK 35. After setting up the [development environment](CONTRIBUTING.md), run `.\gradlew.bat testDebugUnitTest` from `apps/android-capture/`. The exact local checks performed for this documentation update are recorded in the [verification note](docs/screenshots/verification.md).

```text
apps/desktop/          PySide6 UI and desktop workflow
apps/android-capture/  Android capture app
packages/              OCR, data, revision, analysis and exports
samples/golden/        Synthetic screenshots and expected results
tests/                 Unit and integration tests
scripts/               Startup, verification and packaging
```

## Contributing and license

For bugs, include the version, operating system, reproduction steps and sanitized logs. Documentation, review workflows, export compatibility and tests are useful areas to contribute. Read [CONTRIBUTING.md](CONTRIBUTING.md) first.

Do not upload real papers, accounts, pairing secrets or personal databases in issues, PRs or screenshots. The project does not support bypassing login, payments or other access controls. See [responsible use](RESPONSIBLE_USE.md), the [disclaimer](DISCLAIMER.md) and [security reporting](SECURITY.md).

The code is licensed under the [MIT License](LICENSE). This does not grant rights to third-party papers, trademarks or platform data.
