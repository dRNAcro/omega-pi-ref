# AR252 real synthetic controls, NON_CANONICAL
import hashlib
import unittest
from tools.p0_guards import evaluate_synthetic_verdict
from tools.strict_documents import is_git_commit_id, load_json, sha256_matches


class T(unittest.TestCase):
    def test_t01(self):
        self.assertEqual(
            evaluate_synthetic_verdict("BLOCKED", {"a": "BLOCKED"}),
            "BLOCKED",
        )

    def test_t02(self):
        self.assertEqual(
            evaluate_synthetic_verdict(
                "PASS", {"a": "PASS"}, authorized=True, required_criteria=("a",)
            ),
            "PASS",
        )

    def test_t03(self):
        self.assertEqual(
            evaluate_synthetic_verdict(
                "PASS", {}, authorized=True, required_criteria=("a",)
            ),
            "REJECT",
        )

    def test_t04(self):
        digest = hashlib.sha256(b"x").hexdigest()
        self.assertTrue(sha256_matches(b"x", digest))
        self.assertFalse(sha256_matches(b"x", "0" * 64))

    def test_t05(self):
        self.assertTrue(is_git_commit_id("a" * 40))
        self.assertFalse(is_git_commit_id("0" * 40))
        self.assertFalse(is_git_commit_id("0" * 40 + "0"))

    def test_t06(self):
        self.assertEqual(
            evaluate_synthetic_verdict("PASS", {"a": "PASS"}),
            "REJECT",
        )

    def test_t07(self):
        self.assertEqual(
            evaluate_synthetic_verdict(
                "BLOCKED", {"a": "PASS"}, authorized=True, required_criteria=("a",)
            ),
            "BLOCKED",
        )

    def test_t08(self):
        with self.assertRaises(ValueError):
            load_json(b'{"a":1,"a":2}')

    def test_t09(self):
        self.assertEqual(
            evaluate_synthetic_verdict(
                "PASS", {"a": "INCONCLUSIVE"}, authorized=True,
                required_criteria=("a",),
            ),
            "REJECT",
        )

    def test_t10(self):
        self.assertEqual(
            evaluate_synthetic_verdict(
                "PASS", {"a": "PASS", "b": "PASS"}, authorized=True,
                required_criteria=("a", "b"),
            ),
            "PASS",
        )

    def test_t11(self):
        original_digest = hashlib.sha256(b"orig").hexdigest()
        self.assertTrue(sha256_matches(b"orig", original_digest))
        self.assertFalse(sha256_matches(b"mod", original_digest))

    def test_t12_known_gap(self): self.skipTest("KNOWN_GAP provenance")
    def test_t13_known_gap(self): self.skipTest("KNOWN_GAP allowlist")
    def test_t14_known_gap(self): self.skipTest("KNOWN_GAP approval authenticity")
    def test_t15_known_gap(self): self.skipTest("KNOWN_GAP tolerance chronology")
    def test_t16(self):
        self.assertEqual(
            evaluate_synthetic_verdict(
                "PASS", {"a": "PASS"}, holds={"AR225": "PAUSED"}, authorized=True,
                required_criteria=("a",),
            ),
            "REJECT",
        )
    def test_t17_known_gap(self): self.skipTest("KNOWN_GAP evidence alignment")
    def test_t18_known_gap(self): self.skipTest("KNOWN_GAP reference data")
if __name__=="__main__": unittest.main()
