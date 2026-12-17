import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

from scripts import pre_push


class TestPrePush(unittest.TestCase):
    def test_run_gate_passes_when_all_zero(self):
        with mock.patch.object(pre_push, "run_step", return_value=("step", 0, "ok")):
            self.assertEqual(pre_push.run_gate(strict=True), 0)

    def test_run_gate_blocks_on_failure(self):
        with mock.patch.object(pre_push, "run_step", return_value=("Security & Secret Scan", 1, "violation")):
            self.assertEqual(pre_push.run_gate(strict=False), 1)

    def test_run_gate_handles_incomplete_verify(self):
        side_effects = [
            ("Structural Validation", 0, "OK"),
            ("Security & Secret Scan", 0, "OK"),
            ("Test & Verification Suite", 2, "INCOMPLETE"),
        ]
        with mock.patch.object(pre_push, "run_step", side_effect=side_effects):
            self.assertEqual(pre_push.run_gate(strict=False), 0)
        with mock.patch.object(pre_push, "run_step", side_effect=side_effects):
            self.assertEqual(pre_push.run_gate(strict=True), 1)


if __name__ == "__main__":
    unittest.main()
