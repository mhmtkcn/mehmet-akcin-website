"""Offline checks of the generated multilingual website."""
import hashlib
import html
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from xml.etree import ElementTree

from build import LANGS, PRIVACY, SITE, load_posts, PROJ, PROFILE_PATHS, TOPIC_PATHS, TITLE_MAX, DESC_MAX, topics, strip_html

TOOL_SLUGS = [t["slug"] for t in PROJ["tools"]]


ROOT = Path(__file__).resolve().parents[1]


class PageMetadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = None
        self.canonical = []
        self.alternates = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical.append(a.get("href"))
        if tag == "link" and a.get("rel") == "alternate" and "hreflang" in a:
            self.alternates[a["hreflang"]] = a.get("href")


class SiteBuildTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.site = Path(tmp.name)
        for name in ("build.py", "mehmet-akcin.jpg"):
            shutil.copy2(ROOT / name, cls.site / name)
        shutil.copytree(ROOT / "src" / "home", cls.site / "src" / "home")
        shutil.copytree(ROOT / "src" / "brand", cls.site / "src" / "brand")
        shutil.copytree(ROOT / "content", cls.site / "content")
        (cls.site / "assets").mkdir()
        shutil.copy2(ROOT / "assets" / "analytics.js", cls.site / "assets" / "analytics.js")
        cls.env = dict(os.environ, SOURCE_DATE_EPOCH="1797033600",
                       SITE_CONTACT_EMAIL="owner@example.test")
        cls.posts = load_posts()
        cls.pages = [
            {l: lang["prefix"] for l, lang in LANGS.items()},
            {l: lang["prefix"] + "blog/" for l, lang in LANGS.items()},
            {l: lang["prefix"] + "talks/" for l, lang in LANGS.items()},
            {l: lang["prefix"] + "press/" for l, lang in LANGS.items()},
            {l: lang["prefix"] + "tools/" for l, lang in LANGS.items()},
            {l: PRIVACY[l]["path"] for l in LANGS},
        ] + list(PROFILE_PATHS.values()) + list(TOPIC_PATHS.values()) + [{l: post["langs"][l]["path"] for l in LANGS} for post in cls.posts] + [
            {l: lang["prefix"] + "tools/" + slug + "/" for l, lang in LANGS.items()} for slug in TOOL_SLUGS]
        cls.build_site()

    @classmethod
    def build_site(cls):
        subprocess.run([sys.executable, "build.py"], cwd=cls.site,
                       env=cls.env, check=True, capture_output=True, text=True)

    def test_navigation_and_search(self):
        import re
        titles, descriptions = set(), set()
        for paths in self.pages:
            for lang, path in paths.items():
                page = (self.site / path.lstrip("/") / "index.html").read_text()
                with self.subTest(path=path):
                    menu = re.findall(r'<nav id="section-links".*?</nav>', page, re.S)
                    self.assertEqual(len(menu), 1)
                    for destinations in PROFILE_PATHS.values():
                        self.assertIn('href="' + destinations[lang] + '"', menu[0])
                    for target in re.findall(r'href="(/[^"]*)"', menu[0]):
                        url, _, fragment = target.partition("#")
                        self.assertTrue(url.startswith(LANGS[lang]["prefix"]))
                        dest = self.site / url.lstrip("/") / "index.html"
                        self.assertTrue(dest.exists(), target)
                        if fragment:
                            self.assertIn('id="' + fragment + '"', dest.read_text())
                    for pattern, seen in [(r"<title>(.*?)</title>", titles),
                                          (r'<meta name="description" content="([^"]+)">', descriptions)]:
                        values = re.findall(pattern, page)
                        self.assertEqual(len(values), 1)
                        self.assertNotIn(values[0], seen)
                        seen.add(values[0])
                        value = html.unescape(values[0])
                        self.assertLessEqual(len(value), TITLE_MAX if seen is titles else DESC_MAX)
                        self.assertFalse(value.endswith("…"))
                    self.assertIn('href="' + LANGS[lang]["prefix"] + 'topics/"', menu[0])

    def test_profile_resources(self):
        from zipfile import ZipFile
        for key, lang in LANGS.items():
            root = self.site / lang["prefix"].lstrip("/")
            for paths in PROFILE_PATHS.values():
                path = self.site / paths[key].lstrip("/")
                body = (path / "index.html").read_text()
                self.assertEqual(body.count('<main '), 1)
                self.assertNotIn("%%", body)
            with ZipFile(root / "speaker/mehmet-akcin.zip") as kit:
                self.assertIsNone(kit.testzip())
                self.assertIn(b"Mehmet Akcin", kit.read("bio.txt"))
                self.assertIn(b"https://mehmet.edgeuno.com", kit.read("topics.txt"))
                self.assertEqual(kit.read("portrait.jpg"), (self.site / "mehmet-akcin.jpg").read_bytes())
            self.assertEqual((root / "patents/index.html").read_text().count("patents.google.com/"), 10)
            self.assertIn("github.com/", (root / "impact/index.html").read_text())

    def test_homepage_journey(self):
        for lang in LANGS.values():
            prefix = lang["prefix"]
            page = (self.site / prefix.lstrip("/") / "index.html").read_text()
            sections = ["work", "projects", "contributions", "writing-latest", "speaking", "path", "about", "contact"]
            offsets = [page.index(f'<section id="{section}"') for section in sections]
            self.assertEqual(offsets, sorted(offsets))
            for slug in TOOL_SLUGS:
                self.assertEqual(page.count(f'id="p-{slug}"'), 1)
            speak = page[offsets[4]:page.index("</section>", offsets[4])]
            for target in ("teaching/", "speaker/", "talks/"):
                self.assertIn(f'href="{prefix}{target}"', speak)
            self.assertIn('href="https://mehmet.edgeuno.com"', speak)
            self.assertIn(f'href="{prefix}impact/"', page[offsets[2]:offsets[3]])
            self.assertIn(f'href="{prefix}patents/"', page[offsets[5]:offsets[6]])

    def test_profile_timestamps(self):
        import re
        from datetime import datetime
        for path in self.pages[0].values():
            html = (self.site / path.lstrip("/") / "index.html").read_text()
            dates = [datetime.fromisoformat(re.search(r'"' + field + r'": "([^"]+)"', html)[1])
                     for field in ("dateCreated", "dateModified")]
            for date in dates:
                self.assertIsNotNone(date.utcoffset())
            self.assertLessEqual(*dates)

    def test_localized_pages(self):
        for group in self.pages:
            expected = {tag: SITE + group[l] for l, lang in LANGS.items()
                        for tag in lang["hreflang"]}
            expected["x-default"] = SITE + group["en"]
            for l, path in group.items():
                with self.subTest(path=path):
                    page = self.site / path.lstrip("/") / "index.html"
                    meta = PageMetadata()
                    body = page.read_text(encoding="utf-8")
                    meta.feed(body)
                    self.assertEqual(meta.lang, LANGS[l]["html"])
                    self.assertEqual(meta.canonical, [SITE + path])
                    self.assertEqual(meta.alternates, expected)
                    self.assertNotIn("%%HTMLLANG%%", body)

    def test_project_dates(self):
        import json
        import re
        records = json.loads((ROOT / "content" / "project-dates.json").read_text(encoding="utf-8"))
        for l, lang in LANGS.items():
            page = (self.site / lang["prefix"].lstrip("/") / "tools" / "index.html").read_text(encoding="utf-8")
            cards = re.findall(r'<article class="proj" id="p-([a-z0-9-]+)">', page)
            self.assertEqual(set(cards), set(records))
            for key, record in records.items():
                with self.subTest(lang=l, project=key):
                    tool = (self.site / lang["prefix"].lstrip("/") / "tools" / key / "index.html").read_text(encoding="utf-8")
                    dates = re.findall(r'<small class="project-date">[^<]+<time datetime="([^"]+)">', tool)
                    self.assertEqual(dates, [record.get("published", record.get("repository_created")), record["updated"]])

    def test_analytics_markup(self):
        for l, lang in LANGS.items():
            home = (self.site / lang["prefix"].lstrip("/") / "index.html").read_text(encoding="utf-8")
            self.assertEqual(home.count('src="/assets/analytics.js?v='), 1)
            self.assertNotIn('site-visits', home)
            self.assertNotIn('tradingview', home)
            blog = (self.site / lang["prefix"].lstrip("/") / "blog" / "index.html").read_text(encoding="utf-8")
            self.assertEqual(blog.count('src="/assets/analytics.js?v='), 1)
            for post in self.posts:
                article = (self.site / post["langs"][l]["path"].lstrip("/") / "index.html").read_text(encoding="utf-8")
                self.assertEqual(article.count('src="/assets/analytics.js?v='), 1)
            privacy = (self.site / PRIVACY[l]["path"].lstrip("/") / "index.html").read_text(encoding="utf-8")
            self.assertIn("goatcounter.com/help/privacy", privacy)
            self.assertNotIn('src="/assets/analytics.js', privacy)

    def test_feeds_and_sitemap(self):
        namespace = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        sitemap = ElementTree.parse(self.site / "sitemap.xml")
        locs = [x.text for x in sitemap.findall("s:url/s:loc", namespace)]
        self.assertEqual(len(locs), len(set(locs)))
        for group in self.pages:
            for path in group.values():
                self.assertIn(SITE + path, locs)
        for l, lang in LANGS.items():
            with self.subTest(lang=l):
                feed = ElementTree.parse(self.site / lang["prefix"].lstrip("/") / "feed.xml")
                links = [x.text for x in feed.findall("channel/item/link")]
                expected = [SITE + p["langs"][l]["path"] for p in self.posts]
                self.assertEqual(links, expected)
                self.assertEqual(feed.findtext("channel/language"), lang["html"].lower())

    def test_article_visuals_and_search_metadata(self):
        import json
        import re
        for post in self.posts:
            for l in LANGS:
                page = (self.site / post["langs"][l]["path"].lstrip("/") / "index.html").read_text(encoding="utf-8")
                self.assertIn('class="post-visual"', page)
                self.assertIn('rel="author" href="' + LANGS[l]["prefix"] + '"', page)
                related = re.findall(r'<nav [^>]*class="srcs">(.*?)</nav>', page, re.S)
                self.assertEqual(len(related), 1)
                urls = re.findall(r'href="([^"]+)"', related[0])
                self.assertEqual(len(set(urls)), 2)
                for href in urls:
                    self.assertTrue(href.startswith(LANGS[l]["prefix"] + "blog/"))
                    self.assertTrue((self.site / href.lstrip("/") / "index.html").is_file())
                self.assertIn('href="' + SITE + LANGS[l]["prefix"] + 'llms.txt"', page)
                blocks = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)]
                article = next(x for block in blocks for x in block.get("@graph", []) if x.get("@type") == "BlogPosting")
                self.assertEqual(article["author"]["@id"], SITE + "/#person")
                self.assertEqual(article["dateModified"], post["updated"].isoformat())
        for l, lang in LANGS.items():
            page = (self.site / lang["prefix"].lstrip("/") / "index.html").read_text(encoding="utf-8")
            blocks = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)]
            self.assertTrue(any(x.get("@type") == "WebSite" and x.get("url") == SITE + "/" for x in blocks))
        text = (self.site / "llms-full.txt").read_text(encoding="utf-8")
        self.assertIn("48.29 tok/s", text)
        self.assertIn("14.31 s", text)
        self.assertNotIn(".cmap{width:", text)
        self.assertIn("User-agent: *\nAllow: /", (self.site / "robots.txt").read_text())

    def test_localized_machine_readable_projects_and_topics(self):
        for l, lang in LANGS.items():
            prefix = lang["prefix"]
            directory = self.site / prefix.lstrip("/")
            summary = (directory / "llms.txt").read_text(encoding="utf-8")
            full = (directory / "llms-full.txt").read_text(encoding="utf-8")
            self.assertTrue(full.startswith(summary))
            for t in PROJ["tools"]:
                self.assertIn(SITE + prefix + "tools/" + t["slug"] + "/", summary)
                self.assertIn(strip_html(t["about"][l][0]), summary)
                self.assertIn(t["pq"]["detail"][l], summary)
            for post in self.posts:
                self.assertIn(SITE + post["langs"][l]["path"] + "index.md", summary)
            for key in topics.HUBS:
                href = topics.path(prefix, key)
                self.assertIn(SITE + href, summary)
                page = (self.site / href.lstrip("/") / "index.html").read_text(encoding="utf-8")
                articles, tools = topics.listings(l, key, self.posts, PROJ, prefix)
                for target, _, _ in articles + tools:
                    self.assertIn('href="' + target + '"', page)
                    linked = (self.site / target.lstrip("/") / "index.html").read_text(encoding="utf-8")
                    self.assertIn('href="' + href + '"', linked)
        self.assertNotIn("Nabız: an independent health watchdog for Linux servers, standard library only", (self.site / "llms.txt").read_text())

    def test_published_sitemap_links(self):
        """Check all committed/published sitemap pages, including standalone apps."""
        from urllib.parse import urljoin, urlsplit, unquote

        class Links(HTMLParser):
            def __init__(self):
                super().__init__()
                self.ids = set()
                self.links = []
            def handle_starttag(self, tag, attrs):
                a = dict(attrs)
                if a.get("id"):
                    self.ids.add(a["id"])
                if tag == "a" and a.get("name"):
                    self.ids.add(a["name"])
                if tag in ("a", "link") and a.get("href"):
                    self.links.append(a["href"])
                if tag in ("img", "script", "source") and a.get("src"):
                    self.links.append(a["src"])

        namespace = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        urls = [x.text for x in ElementTree.parse(ROOT / "sitemap.xml").findall("s:url/s:loc", namespace)]
        parsed = {}
        for location in urls:
            path = ROOT / urlsplit(location).path.lstrip("/") / "index.html"
            self.assertTrue(path.is_file(), location)
            p = Links()
            p.feed(path.read_text(encoding="utf-8"))
            parsed[path] = p
        for path, p in parsed.items():
            origin = SITE + "/" + str(path.parent.relative_to(ROOT)).rstrip(".") + "/"
            for href in p.links:
                dest = urlsplit(urljoin(origin, href))
                if dest.netloc != urlsplit(SITE).netloc or dest.scheme not in ("http", "https"):
                    continue
                target = ROOT / unquote(dest.path).lstrip("/")
                if target.is_dir():
                    target /= "index.html"
                with self.subTest(page=str(path.relative_to(ROOT)), link=href):
                    self.assertTrue(target.is_file(), href)
                    if dest.fragment and target in parsed:
                        self.assertIn(unquote(dest.fragment), parsed[target].ids)

    def test_standalone_discovery_and_retirement(self):
        import json
        import re
        sitemap = (self.site / "sitemap.xml").read_text()
        self.assertIn("<loc>" + SITE + "/mx480/</loc>", sitemap)
        self.assertNotIn("<loc>" + SITE + "/mx480/light.html</loc>", sitemap)
        for file in ("mx480/index.html", "mx480/light.html"):
            markup = (ROOT / file).read_text()
            self.assertIn('href="' + SITE + '/mx480/"', markup)
            self.assertIn('name="description"', markup)
        self.assertIn('content="noindex, follow"', (ROOT / "mx480/light.html").read_text())
        game = (ROOT / "games/deha/index.html").read_text()
        data = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', game, re.S)[1])
        self.assertEqual(data["@type"], "VideoGame")
        self.assertEqual(data["url"], SITE + "/games/deha/")
        self.assertTrue(data["isAccessibleForFree"])
        script = re.search(r'<script>(.*?)</script>', game, re.S)[1]
        import base64
        digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
        self.assertIn("sha256-" + digest, game)
        self.assertFalse(list((ROOT / "bekchi").glob("*.zip")))
        self.assertFalse((ROOT / "bekchi/latest.json").exists())
        self.assertFalse((ROOT / "bekchi/latest.json.sig").exists())
        self.assertIn("/tools/bekchi/", (ROOT / "bekchi/index.html").read_text())

    def test_istanbul_guide_recommendations(self):
        """Ten distinct categories, direct Maps links and machine-readable picks in all languages."""
        import json
        import re
        guide = next(p for p in self.posts if p["id"] == "2026-12-28-istanbul-local-guide")
        for lang in LANGS:
            data = guide["langs"][lang]
            page = (self.site / data["path"].lstrip("/") / "index.html").read_text(encoding="utf-8")
            with self.subTest(lang=lang):
                links = set(re.findall(r'https://www.google.com/maps/search/\?api=1&amp;query=[^"]+', page))
                self.assertEqual(len(links), 11)
                self.assertEqual(len(re.findall(r'<h2 id="[^"]+">[0-9]+\.', page)), 10)
                self.assertNotRegex(page, r"\bYPO\b")
                blocks = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)]
                items = next(x for block in blocks for x in block.get("@graph", []) if x.get("@type") == "ItemList")
                self.assertEqual(items["numberOfItems"], 10)
                self.assertEqual(len({x["url"] for x in items["itemListElement"]}), 10)
                self.assertTrue(all(x["item"]["@type"] in {"Restaurant", "Bakery"} and x["item"]["hasMap"] for x in items["itemListElement"]))
                self.assertEqual(sum(x["item"]["@type"] == "Bakery" for x in items["itemListElement"]), 2)
                selected = {x["item"]["name"] for x in items["itemListElement"]}
                self.assertTrue({"Pelit Pastanesi Etiler", "Tarihi Karagümrük Simit Fırını", "Ciğerci Bahattin Levent", "Sinop Mantı", "Şehzade Cağ Kebap", "Haçapuri Karadeniz Pidesi", "Tarihi Merkezefendi Köftecisi"} <= selected)
                hotels = [x for block in blocks for x in block.get("@graph", []) if x.get("@type") == "Hotel"]
                self.assertEqual(len(hotels), 1)
                self.assertEqual(hotels[0]["name"], "Four Seasons Hotel Istanbul at the Bosphorus")
                self.assertNotIn('src="/assets/istanbul-guide/bosphorus.jpg"', page)
                self.assertNotIn("Kılıç Ali Paşa", page)
                self.assertNotIn("Rahmi M.", page)
                self.assertNotIn('id="sources"', page)
                article = next(x for block in blocks for x in block.get("@graph", []) if x.get("@type") == "BlogPosting")
                self.assertNotIn("citation", article)
                self.assertNotIn("Vedat Milor", page)
                self.assertNotIn("Michelin", page)
                md = (self.site / data["path"].lstrip("/") / "index.md").read_text(encoding="utf-8")
                self.assertNotIn("Vedat Milor", md)
                self.assertNotIn("## " + {"en":"Sources", "tr":"Kaynaklar", "es":"Fuentes", "pt":"Fontes"}[lang], md)

    def test_no_third_party_assets(self):
        """Scripts, styles, fonts and images load only from this site (no trackers, no CDNs)."""
        import re
        pattern = re.compile(r'<(?:script|img|source|iframe)[^>]+src="(https?://[^"]+)"|<link[^>]+rel="(?:stylesheet|preload|modulepreload|icon)"[^>]*href="(https?://[^"]+)"')
        for page in self.site.rglob("*.html"):
            for m in pattern.finditer(page.read_text(encoding="utf-8")):
                src = m.group(1) or m.group(2)
                with self.subTest(page=str(page.relative_to(self.site)), src=src):
                    self.assertTrue(src.startswith(SITE + "/"), src)

    def test_homepage_weight_budget(self):
        """Each homepage plus the local files it loads stays under 300 KB."""
        import re
        for l, lang in LANGS.items():
            page = self.site / lang["prefix"].lstrip("/") / "index.html"
            text = page.read_text(encoding="utf-8")
            total = len(text.encode("utf-8"))
            refs = set(re.findall(r'<(?:script|img)[^>]+src="(/[^"]+)"', text)) | set(
                re.findall(r'<link[^>]+rel="(?:stylesheet|preload)"[^>]*href="(/[^"]+)"', text))
            for ref in refs:
                f = self.site / ref.lstrip("/").split("?")[0]
                if not f.is_file():
                    f = ROOT / ref.lstrip("/").split("?")[0]
                if f.is_file():
                    total += f.stat().st_size
            with self.subTest(lang=l):
                self.assertLess(total, 300 * 1024, f"{l} homepage is {total // 1024} KB")

    def test_every_tool_has_a_page(self):
        for l, lang in LANGS.items():
            for slug in TOOL_SLUGS:
                with self.subTest(lang=l, tool=slug):
                    self.assertTrue((self.site / lang["prefix"].lstrip("/") / "tools" / slug / "index.html").is_file())

    def test_tool_faq_sections(self):
        import json
        import re
        data = json.loads((ROOT / "content" / "projects.json").read_text(encoding="utf-8"))
        rows_by_slug = {t["slug"]: t.get("faq") for t in data["tools"]}
        for l, lang in LANGS.items():
            for slug, rows in rows_by_slug.items():
                if not rows:
                    continue
                path = self.site / lang["prefix"].lstrip("/") / "tools" / slug / "index.html"
                page = path.read_text(encoding="utf-8")
                with self.subTest(lang=l, tool=slug):
                    m = re.search(r'<section class="tsec faq">(.*?)</section>', page, re.S)
                    self.assertIsNotNone(m, f"faq section missing on {slug}")
                    faq_html = m.group(1)
                    qs = re.findall(r"<summary>(.*?)</summary>", faq_html)
                    lang_rows = rows[l]
                    self.assertEqual(len(qs), len(lang_rows))
                    for q, a in lang_rows:
                        self.assertIn(html.escape(q), faq_html)
                        self.assertIn(html.escape(a), faq_html)
                    ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)
                    self.assertIsNotNone(ld)
                    graph = json.loads(ld.group(1))["@graph"]
                    faq_nodes = [g for g in graph if g.get("@type") == "FAQPage"]
                    self.assertEqual(len(faq_nodes), 1)
                    main = faq_nodes[0]["mainEntity"]
                    self.assertEqual(len(main), len(lang_rows))
                    for node, (q, a) in zip(main, lang_rows):
                        self.assertEqual(node["name"], q)
                        self.assertEqual(node["acceptedAnswer"]["text"], a)


    def test_local_assets_exist(self):
        """Every stylesheet, script, font and image a page asks for under /assets/ exists."""
        import re
        for page in list(self.site.rglob("*.html")) + list(ROOT.glob("privacy/index.html")) + list(ROOT.glob("*/gizlilik/index.html")) + list(ROOT.glob("*/privacidad/index.html")) + list(ROOT.glob("*/privacidade/index.html")):
            for ref in set(re.findall(r'(?:href|src)="(/assets/[^"?#]+)"', page.read_text(encoding="utf-8"))):
                with self.subTest(page=str(page), ref=ref):
                    self.assertTrue((self.site / ref.lstrip("/")).is_file() or (ROOT / ref.lstrip("/")).is_file(), ref)

    def test_invalid_build_epoch(self):
        env = dict(self.env, SOURCE_DATE_EPOCH="not-a-date")
        result = subprocess.run([sys.executable, "build.py"], cwd=self.site,
                                env=env, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SOURCE_DATE_EPOCH", result.stderr)

    def test_reproducible_artifacts(self):
        def snapshot():
            return {str(p.relative_to(self.site)): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in self.site.rglob("*")
                    if p.is_file() and p.relative_to(self.site).parts[0] not in
                    ("src", "content", "__pycache__", "build.py", "mehmet-akcin.jpg")}
        first = snapshot()
        self.assertIn("og/default.png", first)
        self.assertIn("index.html", first)
        self.build_site()
        self.assertEqual(snapshot(), first)


if __name__ == "__main__":
    unittest.main()
