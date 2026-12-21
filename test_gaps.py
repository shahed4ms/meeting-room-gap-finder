import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(path):
    return subprocess.run(
        [sys.executable, str(ROOT / "gaps.py"), str(path)],
        capture_output=True,
        text=True,
    )


class GapTests(unittest.TestCase):
    def test_clips_and_merges_unordered_bookings(self):
        result = run(ROOT / "demo.csv")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            "09:30-10:00 (30 min)",
            "12:00-13:00 (60 min)",
            "15:00-17:00 (120 min)",
        ])

    def test_reversed_booking_rejected_before_printing(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "invalid.csv"
            path.write_text("start,end\n10:00,11:00\n15:00,14:00\n", encoding="utf-8")
            result = run(path)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("row 3: booking must end after it starts", result.stderr)
