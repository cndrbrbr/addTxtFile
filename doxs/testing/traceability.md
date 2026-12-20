# Rückverfolgbarkeit

| Anforderung | Baustein | Test |
|---|---|---|
| Bilder → TXT (Kap. 1.1) | `converters/image.py`, `ocr.py` | `test_image.py::test_text_is_recognised`, `::test_jpeg_supported` |
| Scan-PDF → TXT, nur Scan-Seiten (ADR-003) | `converters/pdf_scan.py` | `test_pdf_scan.py::*` |
| SQLite → TXT (ADR-004) | `converters/sqlite_db.py` | `test_sqlite.py::test_text_columns_only` |
| Ausgabe `<datei>.<ext>.txt` (ADR-001) | `output.py` | `test_output.py::test_target_keeps_source_extension` |
| Q-1 richtige Dateien | `runner.py` | `test_runner.py::test_q1_q4_q6_first_run` |
| Q-2/Q-3 inkrementell | `output.is_up_to_date`, `runner` | `test_runner.py::test_q2_q3_incremental`, `test_output.py::test_up_to_date_by_mtime` |
| Q-4 Suite-Index ausgeschlossen (8.3) | `sqlite_db.is_suite_index` | `test_sqlite.py::test_allmydox_index_is_skipped`, `::test_findethedox_cache_is_skipped`, Q-1-Test |
| Q-5 Fehler stoppen Lauf nicht | `runner._one` | `test_runner.py::test_q5_broken_file_does_not_stop_run`, `::test_unwritable_folder_reports_error` |
| Q-6 Quellen unverändert | alle Konverter | `test_sqlite.py::test_read_only_source_unchanged`, Q-1-Test |
| Q-7 ohne Tesseract | `ocr.check_tesseract`, `runner` | `test_runner.py::test_q7_no_tesseract_sqlite_still_runs` |
| Exportordner/`.qea` ausgeschlossen (8.3) | `runner.plan` | `test_runner.py::test_export_folders_images_skipped`, `::test_qea_only_when_enabled` |
| Limits (8.4) | `Options` | `test_sqlite.py::test_max_rows_truncates_and_reports`, `test_image.py::test_blank_image_yields_skip`, `::test_tiny_image_skipped_without_ocr` |
| allmydox liest Ausgabe (Kap. 3) | Dateischnittstelle | `test_allmydox_contract.py` |
| CLI (ADR-005) | `main.py` | `test_cli.py::*` |
| GUI (ADR-005) | `gui.py` | `test_gui_smoke.py` |
| Q-9 Merkliste (ADR-006) | `skiplist.py`, `runner.py` | `test_skiplist.py::*`, `test_runner.py::test_q9_*`, `::test_force_and_no_skip_list_bypass`, `::test_errors_and_dry_run_are_not_remembered`, `::test_image_that_later_yields_text_leaves_list`, `::test_remembered_files_skip_even_without_tesseract`, `::test_readonly_folder_does_not_abort`, `::test_corrupt_list_is_reported_and_replaced`, `test_cli.py::test_cli_no_skip_list`, `test_allmydox_contract.py::test_allmydox_default_extensions_ignore_skip_list` |
