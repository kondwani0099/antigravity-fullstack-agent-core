import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

from scripts import verify

class TestVerify(unittest.TestCase):
    def test_detect(self):
        checks = verify.detect()
        self.assertIsInstance(checks, list)
        self.assertTrue(all({"section", "name", "status", "detail"} <= set(c) for c in checks))

    def test_statuses_are_valid(self):
        checks = verify.detect()
        self.assertTrue(checks)
        for check in checks:
            self.assertIn(check["status"], (verify.PASS, verify.FAIL, verify.SKIP))

    def test_main(self):
        # main() must complete without throwing; it returns PASS/FAIL/INCOMPLETE
        self.assertIn(verify.main(), (verify.EXIT_PASS, verify.EXIT_FAIL, verify.EXIT_INCOMPLETE))

    def test_check_go_without_go_mod(self):
        results = verify.check_go()
        self.assertTrue(results)
        for name, status, detail in results:
            self.assertIsInstance(name, str)
            self.assertIn(status, (verify.PASS, verify.FAIL, verify.SKIP))
            self.assertIsInstance(detail, str)

    def test_summarize(self):
        self.assertEqual(
            verify.summarize([{"status": verify.PASS}, {"status": verify.PASS}]),
            (verify.PASS, verify.EXIT_PASS),
        )
        self.assertEqual(
            verify.summarize([{"status": verify.PASS}, {"status": verify.SKIP}]),
            (verify.INCOMPLETE, verify.EXIT_INCOMPLETE),
        )
        self.assertEqual(
            verify.summarize([{"status": verify.PASS}, {"status": verify.FAIL}]),
            (verify.FAIL, verify.EXIT_FAIL),
        )
        self.assertEqual(
            verify.summarize([{"status": verify.SKIP}, {"status": verify.FAIL}]),
            (verify.FAIL, verify.EXIT_FAIL),
        )

if __name__ == '__main__':
    unittest.main()
