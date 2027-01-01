"""Check the homepage selection and complete localized contribution records."""

import re
import unittest
from pathlib import Path

from content import upstream
from content.profile import downstream_adoption

ROOT = Path(__file__).resolve().parents[1]


class ContributionTests(unittest.TestCase):
    def test_upstream_links(self):
        source = (ROOT / "src/home/04-upstream.html").read_text(encoding="utf-8")
        pattern = r'<li><a href="(https://github.com/[^/"]+/[^/"]+/pull/[0-9]+)"'
        links = re.findall(pattern, source)
        self.assertTrue(links)
        self.assertEqual(len(links), len(set(links)))
        self.assertEqual(len(links), source.count("<li>"))
        for link in links:
            self.assertNotEqual(link.split("/")[3].lower(), "mhmtkcn")
        merged_links = [record["url"] for record in upstream.load()["merged"]]
        self.assertTrue(set(links).issubset(merged_links))
        for language in ("", "tr", "es", "pt"):
            with self.subTest(language=language):
                page = (ROOT / language / "index.html").read_text(encoding="utf-8")
                self.assertIn('href="' + ("/" + language if language else "") + '/#contributions"', page)
                self.assertEqual(page.count('id="contributions"'), 1)
                section = page.split('id="contributions"', 1)[1].split("</section>", 1)[0]
                pr = r'<a href="(https://github.com/[^/"]+/[^/"]+/pull/[0-9]+)"'
                # The homepage shows only the totals and a link; the impact page
                # lists every merged snapshot record exactly once.
                self.assertEqual(re.findall(pr, section), [])
                self.assertNotIn('class="gh-cal"', section)
                self.assertEqual(section.count('class="gh-stats"'), 1)
                self.assertIn('href="' + ("/" + language if language else "") + '/impact/"', section)
                full = (ROOT / language / "impact/index.html").read_text(encoding="utf-8")
                self.assertIn('class="gh-cal"', full)
                self.assertCountEqual(re.findall(pr, full.split('class="gh"', 1)[1].split('id="downstream-adoption"', 1)[0]), merged_links)


    def test_downstream_adoption_is_separate(self):
        for lang, folder in (("en", ""), ("tr", "tr"), ("es", "es"), ("pt", "pt")):
            with self.subTest(lang=lang):
                impact = (ROOT / folder / "impact/index.html").read_text(encoding="utf-8")
                home = (ROOT / folder / "index.html").read_text(encoding="utf-8")
                section = downstream_adoption(lang)
                self.assertEqual(impact.count(section), 1)
                self.assertIn("https://github.com/opengeoip/geoip-builder/pull/117", section)
                self.assertIn("https://github.com/bgpkit/bgpkit-parser/releases/tag/v0.25.2", section)
                self.assertNotIn('id="downstream-adoption"', home)
                self.assertNotIn("<li>", section)
