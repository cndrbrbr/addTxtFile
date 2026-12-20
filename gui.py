#!/usr/bin/env python3
"""addTxtFile GUI (ADR-005): folder, options, start, log, progress. Work runs in a QThread."""
import sys
from pathlib import Path

from PyQt6.QtCore import QThread, pyqtSignal
from PyQt6.QtWidgets import (QApplication, QCheckBox, QFileDialog, QHBoxLayout, QLabel, QLineEdit,
                             QMainWindow, QPlainTextEdit, QProgressBar, QPushButton, QVBoxLayout, QWidget)

import ocr
import runner
from converters import Options
from main import __version__


class Worker(QThread):
    line = pyqtSignal(str)
    progress = pyqtSignal(int, int)
    finished_stats = pyqtSignal(int, int, int)

    def __init__(self, root: Path, opts: Options, force: bool):
        super().__init__()
        self.root, self.opts, self.force = root, opts, force
        self._cancel = False

    def cancel(self):
        self._cancel = True

    def run(self):
        root = self.root.resolve()

        def log(r: runner.Result):
            try:
                rel = r.path.relative_to(root)
            except ValueError:
                rel = r.path
            self.line.emit(f"{r.status:<12} {rel}" + (f"  ({r.detail})" if r.detail else ""))

        try:
            s = runner.run(root, self.opts, force=self.force, log=log,
                           progress=lambda i, n: self.progress.emit(i, n),
                           cancelled=lambda: self._cancel)
            self.finished_stats.emit(s.written, s.skipped, s.failed)
        except Exception as exc:
            self.line.emit(f"Abbruch: {exc}")
            self.finished_stats.emit(0, 0, 1)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"addTxtFile {__version__}")
        self.resize(820, 560)
        self.worker = None

        self.folder = QLineEdit()
        browse = QPushButton("Ordner…")
        browse.clicked.connect(self.pick_folder)
        row1 = QHBoxLayout()
        row1.addWidget(QLabel("Ordner:"))
        row1.addWidget(self.folder, 1)
        row1.addWidget(browse)

        self.cb_image = QCheckBox("Bilder (OCR)")
        self.cb_pdf = QCheckBox("Gescannte PDFs (OCR)")
        self.cb_sqlite = QCheckBox("SQLite-Datenbanken")
        for cb in (self.cb_image, self.cb_pdf, self.cb_sqlite):
            cb.setChecked(True)
        self.cb_force = QCheckBox("Alles neu erzeugen")
        self.cb_skip = QCheckBox("Bilder ohne Text merken")
        self.cb_skip.setChecked(True)
        self.lang = QLineEdit("deu+eng")
        self.lang.setMaximumWidth(110)
        row2 = QHBoxLayout()
        for w in (self.cb_image, self.cb_pdf, self.cb_sqlite, self.cb_force, self.cb_skip):
            row2.addWidget(w)
        row2.addStretch(1)
        row2.addWidget(QLabel("OCR-Sprachen:"))
        row2.addWidget(self.lang)

        self.start = QPushButton("Start")
        self.start.clicked.connect(self.toggle)
        self.bar = QProgressBar()
        row3 = QHBoxLayout()
        row3.addWidget(self.start)
        row3.addWidget(self.bar, 1)

        self.log = QPlainTextEdit()
        self.log.setReadOnly(True)
        self.status = QLabel()

        lay = QVBoxLayout()
        for r in (row1, row2, row3):
            lay.addLayout(r)
        lay.addWidget(self.log, 1)
        lay.addWidget(self.status)
        w = QWidget()
        w.setLayout(lay)
        self.setCentralWidget(w)
        self.show_ocr_state()

    def show_ocr_state(self):
        try:
            self.status.setText(f"Tesseract {ocr.check_tesseract()} gefunden.")
        except ocr.OcrUnavailable as exc:
            self.status.setText(f"OCR nicht verfügbar: {exc}")

    def pick_folder(self):
        d = QFileDialog.getExistingDirectory(self, "Ordner wählen", self.folder.text())
        if d:
            self.folder.setText(d)

    def toggle(self):
        if self.worker and self.worker.isRunning():
            self.worker.cancel()
            self.start.setEnabled(False)
            return
        root = Path(self.folder.text().strip())
        if not root.is_dir():
            self.log.appendPlainText("Bitte einen vorhandenen Ordner wählen.")
            return
        types = {n for n, cb in (("image", self.cb_image), ("pdf", self.cb_pdf),
                                 ("sqlite", self.cb_sqlite)) if cb.isChecked()}
        opts = Options(lang=self.lang.text().strip() or "deu+eng", types=types,
                       use_skip_list=self.cb_skip.isChecked())
        self.log.clear()
        self.worker = Worker(root, opts, self.cb_force.isChecked())
        self.worker.line.connect(self.log.appendPlainText)
        self.worker.progress.connect(lambda i, n: (self.bar.setMaximum(n), self.bar.setValue(i)))
        self.worker.finished_stats.connect(self.done)
        self.start.setText("Abbrechen")
        self.worker.start()

    def done(self, written, skipped, failed):
        self.log.appendPlainText(f"\nFertig: {written} geschrieben, {skipped} übersprungen, {failed} Fehler.")
        self.start.setText("Start")
        self.start.setEnabled(True)


def main():
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
