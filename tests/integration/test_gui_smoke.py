"""GUI smoke test (ADR-005): window builds and runs one conversion offscreen."""
import os

import pytest

from tests.conftest import make_sqlite

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
QtWidgets = pytest.importorskip("PyQt6.QtWidgets", exc_type=ImportError)


def test_window_runs_conversion(tmp_path):
    from PyQt6.QtCore import QEventLoop, QTimer
    import gui
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    win = gui.MainWindow()
    make_sqlite(tmp_path / "kunden.db")
    win.folder.setText(str(tmp_path))
    win.cb_image.setChecked(False)
    win.cb_pdf.setChecked(False)
    loop = QEventLoop()
    win.toggle()
    win.worker.finished.connect(loop.quit)
    QTimer.singleShot(20000, loop.quit)
    loop.exec()
    app.processEvents()
    assert (tmp_path / "kunden.db.txt").exists()
    assert "1 geschrieben" in win.log.toPlainText()
    win.close()
