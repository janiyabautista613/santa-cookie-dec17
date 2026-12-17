# SPDX-License-Identifier: MIT
"""Tests: exactly 12 words, gate-sized, written where the grader looks."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import main  # noqa: E402


class TestNote(unittest.TestCase):
    def test_exactly_twelve_words(self):
        self.assertEqual(len(main.NOTE.split()), 12)

    def test_gate_size_and_text(self):
        self.assertTrue(1 <= len(main.NOTE) <= 200)
        self.assertTrue(main.NOTE.strip())
        main.NOTE.encode("utf-8")  # must be valid UTF-8 text

    def test_mentions_cookies_and_thanks(self):
        lowered = main.NOTE.lower()
        self.assertIn("cookies", lowered)
        self.assertIn("thank you", lowered)

    def test_writes_entry_txt_to_output_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
            subprocess.run(
                [sys.executable, "-P", "-s", str(HERE / "main.py")],
                check=True,
                env=env,
                capture_output=True,
                text=True,
            )
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written.strip(), main.NOTE)
            self.assertEqual(len(written.split()), 12)


if __name__ == "__main__":
    unittest.main()
