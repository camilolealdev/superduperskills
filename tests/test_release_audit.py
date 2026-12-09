import unittest
from pathlib import Path

from scripts.release_audit import run_audit


ROOT = Path(__file__).resolve().parents[1]


class ReleaseAuditTests(unittest.TestCase):
    def test_release_gate_is_green_for_checkout(self):
        result = run_audit(ROOT)
        self.assertEqual(result["status"], "PASSED", result["failed"])
        self.assertEqual(result["version"], "6.1.0")


if __name__ == "__main__":
    unittest.main()
