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
        data = {"as_of": "2026-12-19", "open": [], "closed": [], "merged": [
            {"url": "https://github.com/owner/project/pull/1", "opened": "2026-12-18", "merged": "2026-12-19",
             "title": "fix(x): <script>alert(1)</script> [fix]"}]}
        card = "".join(upstream.repo_cards(data, {}, "en"))
        self.assertNotIn("<script>", card)
        self.assertIn("&lt;script&gt;", card)
        self.assertIn("#1", card)
        self.assertNotIn("fix(x)", card)
    def test_visual_is_static_html(self):
        for lang in upstream.LANGS:
            page = '<section id="contributions"><div class="sh"><p>%%UPSTREAM_SUMMARY%%</p></div><div class="job"></div><p class="inreview">%%UPSTREAM_OPEN%% <a href="x">x</a></p></section>'
            out = upstream.apply(page, self.data, lang)
            self.assertNotIn("%%", out)
            self.assertNotIn("<script", out)
            self.assertIn('class="gh-cal"', out)
            self.assertEqual(out.count('class="gh-repo"'), upstream.counts(self.data, "merged")[1])
            for r in self.data["merged"]:
                self.assertIn(r["url"], out)
    def test_unlisted_owners_not_named(self):
        out = upstream.review_list(self.data, "en")
        self.assertNotIn("quiche", out)
        self.assertNotIn("pingora", out)
        self.assertNotIn("anthropic", out.lower())
    def test_acceptance_rate(self):
        rate, decided = upstream.acceptance({"merged": [1] * 9, "closed": [1]})
        self.assertEqual((rate, decided), (90, 10))
    def test_missing_curated_record_fails_closed(self):
        with self.assertRaises(ValueError):
            upstream.extra_records({"merged": []}, '<a href="https://github.com/owner/project/pull/1">')
    def test_own_repo_excluded(self):
        with self.assertRaises(ValueError):
            upstream.repo("https://github.com/mhmtkcn/project/pull/1")
