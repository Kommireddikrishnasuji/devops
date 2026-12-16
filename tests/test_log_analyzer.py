import tempfile
import unittest
from pathlib import Path

from log_analyzer import analyze_log, write_report

class TestLogAnalyzer(unittest.TestCase):
    def test_counts_log_levels(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            log_file = Path(temp_dir) / "sample.log"
            log_file.write_text(
                "2026-12-16 09:00:00 INFO Started\n"
                "2026-12-16 09:01:00 ERROR Failed\n"
                "2026-12-16 09:02:00 WARNING Check disk\n",
                encoding="utf-8",
            )
            total, counts = analyze_log(log_file)
            self.assertEqual(total, 3)
            self.assertEqual(counts["INFO"], 1)
            self.assertEqual(counts["ERROR"], 1)
            self.assertEqual(counts["WARNING"], 1)

    def test_missing_file_raises_error(self):
        with self.assertRaises(FileNotFoundError):
            analyze_log("this-file-does-not-exist.log")

    def test_report_is_created(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            report = write_report(2, {"INFO": 1, "ERROR": 1},
                                  Path(temp_dir) / "report.txt")
            self.assertTrue(report.exists())
            self.assertIn("Total log entries: 2",
                          report.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
