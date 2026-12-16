"""Keep the same upstream pull requests on each published homepage."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ContributionTests(unittest.TestCase):
    def test_upstream_links(self):
        source = (ROOT / "src/home/05-upstream.html").read_text(encoding="utf-8")
        pattern = r'<li><a href="(https://github.com/[^/"]+/[^/"]+/pull/[0-9]+)"'
        links = re.findall(pattern, source)
        self.assertTrue(links)
        self.assertEqual(len(links), len(set(links)))
        self.assertEqual(len(links), source.count("<li>"))
        for link in links:
            self.assertNotEqual(link.split("/")[3].lower(), "mhmtkcn")
        for language in ("", "tr", "es", "pt"):
            with self.subTest(language=language):
                page = (ROOT / language / "index.html").read_text(encoding="utf-8")
                self.assertIn('href="#contributions"', page)
                self.assertEqual(page.count('id="contributions"'), 1)
                section = page.split('id="contributions"', 1)[1].split("</section>", 1)[0]
                self.assertEqual(re.findall(pattern, section), links)
