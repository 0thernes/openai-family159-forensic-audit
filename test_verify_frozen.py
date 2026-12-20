"""Mutation checks exercise the receipt rules independently of its pinned digest."""
import json
import unittest

from verify_frozen import ROOT, check_receipt


class ReceiptTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "audit_results.json").read_bytes())
        self.cycles = self.data["point_45_zero_error_torus_lovasz"]["records"]

    def test_original(self):
        check_receipt(self.data)

    def test_missing_cycle(self):
        self.cycles.pop()
        self.assertRaises(ValueError, check_receipt, self.data)

    def test_pass_flag_cannot_override_tighter_bound(self):
        self.cycles[0]["recorded_lovasz_upper_bound"] = "12.4505218082"
        self.assertRaises(ValueError, check_receipt, self.data)

    def test_changed_scope(self):
        self.data["point_30_openai_family159"]["comparator_config"]["theorem_names"] = []
        self.assertRaises(ValueError, check_receipt, self.data)

    def test_repeated_doi_file(self):
        hits = self.data["point_46_simplex_laver_mazzotta_doi"]["files_with_canonical_doi"]
        hits[0] = hits[1]
        self.assertRaises(ValueError, check_receipt, self.data)
