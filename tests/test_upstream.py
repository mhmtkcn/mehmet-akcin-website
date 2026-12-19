import unittest
from content import upstream

class UpstreamTests(unittest.TestCase):
    def setUp(self):
        self.data = upstream.load()
    def test_snapshot(self):
        self.assertEqual(upstream.counts(self.data, "merged")[0], len(self.data["merged"]))
        for state in ("merged", "open"):
            for item in self.data[state]:
                self.assertFalse(upstream.repo(item["url"]).lower().startswith("mhmtkcn/"))
    def test_new_merge_escapes_title(self):
        data = {"as_of": "2026-12-19", "open": [], "merged": [
            {"url": "https://github.com/owner/project/pull/1", "title": "<script>alert(1)</script> [fix]"}]}
        card = upstream.extra_cards(data, "", "en")
        self.assertNotIn("<script>", card)
        self.assertIn("&lt;script&gt;", card)
        self.assertIn("#1", card)
    def test_missing_curated_record_fails_closed(self):
        with self.assertRaises(ValueError):
            upstream.extra_records({"merged": []}, '<a href="https://github.com/owner/project/pull/1">')
    def test_own_repo_excluded(self):
        with self.assertRaises(ValueError):
            upstream.repo("https://github.com/mhmtkcn/project/pull/1")
