"""Render the real Qt review UI with synthetic golden fixtures, without a device.

Run from the repository root: python scripts/capture_demo_screenshots.py
Mock OCR reads checked-in sidecar text; these images are not accuracy evidence.
"""

from __future__ import annotations

import os
import gc
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
# Qt renders the actual widgets without opening a desktop window.
os.environ["QT_QPA_PLATFORM"] = "offscreen"

from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QFont, QFontDatabase
from apps.desktop.gui import MainWindow


class NoDeviceCapture:
    def capture(self, *args, **kwargs):
        raise RuntimeError("The documentation demo must not access a device.")


def main() -> None:
    output = ROOT / "docs" / "screenshots"
    output.mkdir(parents=True, exist_ok=True)
    original = Path.cwd()
    (ROOT / "data").mkdir(exist_ok=True)
    # MainWindow derives its database and export paths from cwd. Keep both isolated.
    with tempfile.TemporaryDirectory(prefix="dingzhen-golden-", dir=ROOT / "data") as scratch:
        os.chdir(scratch)
        try:
            app = QApplication.instance() or QApplication([])
            # Offscreen Qt on Windows does not always discover system CJK fonts.
            # Register the installed font; no application widgets or text are replaced.
            font_path = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts" / "msyh.ttc"
            if font_path.is_file():
                font_id = QFontDatabase.addApplicationFont(str(font_path))
                families = QFontDatabase.applicationFontFamilies(font_id)
                if families:
                    app.setFont(QFont(families[0], 10))
            window = MainWindow("mock", capture_service=NoDeviceCapture())
            window.resize(1280, 840)
            window.show()
            app.processEvents()
            for case, filename in (
                ("verified_wrong", "desktop-review.png"),
                ("missing_official_explanation", "desktop-needs-review.png"),
            ):
                source = ROOT / "samples" / "golden" / case / "screen_01.png"
                window.workflow.import_paths([source])
                window.workflow.assign([0], "q001", "analysis")
                window.workflow.recognize_group("q001")
                window.group_ids = ["q001"]
                window.review_index = 0
                window._goto(2, "校对")
                app.processEvents()
                window._load_review()
                app.processEvents()
                target = output / filename
                if not window.grab().save(str(target)):
                    raise RuntimeError(f"Failed to save {target}")
                print(target.relative_to(ROOT))
            window.close()
            app.processEvents()
            # Release short-lived SQLite engine cycles before Windows temp cleanup.
            gc.collect()
        finally:
            os.chdir(original)


if __name__ == "__main__":
    main()
