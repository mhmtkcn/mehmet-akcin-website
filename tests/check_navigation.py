"""Exercise the built pages with the runner's installed Chrome: navigation, layout and accessibility."""
import functools
import http.server
import os
import threading
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


ROOT = Path(__file__).resolve().parents[1]
AXE = Path(os.environ.get("AXE_JS", ROOT / "node_modules" / "axe-core" / "axe.min.js"))
QUALITY_PAGES = ["teaching/", "tr/speaker/", "es/impact/", "pt/patents/", "research/", "behind-the-internet/", "", "tr/", "es/", "pt/", "press/", "talks/", "blog/", "tools/", "tools/pq/", "tr/tools/ferman/", "topics/", "tr/topics/dns/", "es/topics/bgp/", "pt/topics/post-quantum/", "topics/latin-america/", "topics/ai-infrastructure/"]


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    handler = functools.partial(Quiet, directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}/"


def check_quality(page, base, path, width):
    """No sideways scrolling, and no serious or critical accessibility issues (axe-core)."""
    page.set_viewport_size({"width": width, "height": 900})
    page.goto(base + path)
    page.evaluate("document.fonts.ready")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), ("overflow", path, width)
    if not AXE.is_file():
        print("axe-core not installed; skipping accessibility check for", path)
        return
    page.add_script_tag(content=AXE.read_text(encoding="utf-8"))
    problems = page.evaluate("""async () => (await axe.run(document, {resultTypes: ['violations']})).violations
        .filter(v => v.impact === 'serious' || v.impact === 'critical')
        .map(v => v.id + ': ' + v.nodes.slice(0, 3).map(n => n.target.join(' ')).join(', '))""")
    assert not problems, (path, width, problems)


def check_csp(context, base):
    """Every built page runs under its Content-Security-Policy with no violations."""
    page = context.new_page()
    page.add_init_script("""window.__csp = [];
        document.addEventListener('securitypolicyviolation', e => window.__csp.push(e.violatedDirective + ' ' + (e.blockedURI || 'inline')));""")
    pages = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("index.html")
                   if not p.relative_to(ROOT).as_posix().startswith(("games/", "src/", "node_modules/", "pq/", "bekchi/")))
    redirects = {
        "contact/": "#contact", "path/": "#path",
        "pt/life/": "pt/#life", "pt/path/": "pt/#path",
    }
    for route, target in redirects.items():
        source = (ROOT / route / "index.html").read_text(encoding="utf-8")
        assert "Content-Security-Policy" in source, ("no CSP", route)
        assert f'http-equiv="refresh" content="0; url=/{target}"' in source, route
        for variant in (route.rstrip("/"), route):
            page.goto(base + variant, wait_until="commit")
            page.wait_for_url(base + target, wait_until="load")
            expect(page.locator("#" + target.split("#")[1])).to_be_visible()
            assert not page.evaluate("window.__csp"), variant
    for rel in pages:
        route = rel[:-len("index.html")]
        if route in redirects:
            continue  # Checked above, including the destination fragment.
        page.goto(base + route)
        assert "Content-Security-Policy" in page.content(), ("no CSP", rel)
        page.mouse.wheel(0, 20000)
        page.wait_for_timeout(50)
        violations = page.evaluate("window.__csp")
        assert not violations, (rel, violations)
    page.close()
    return len(pages)


def check_phone_width(page, base):
    """No page may be wider than a phone screen; the smallest and a typical width are checked."""
    pages = sorted(p.relative_to(ROOT).as_posix()[:-len("index.html")] for p in ROOT.rglob("index.html")
                   if not p.relative_to(ROOT).as_posix().startswith(("src/", "node_modules/")))
    pages = [route for route in pages
             if 'http-equiv="refresh"' not in (ROOT / route / "index.html").read_text(encoding="utf-8")]
    too_wide = []
    for width in (320, 390):
        page.set_viewport_size({"width": width, "height": 800})
        for route in pages:
            page.goto(base + route)
            page.evaluate("document.fonts.ready")
            extra = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
            if extra > 0:
                too_wide.append((route, width, extra))
    assert not too_wide, too_wide
    return len(pages)


def check_menu(page, base, prefix, width):
    page.set_viewport_size({"width": width, "height": 800})
    page.goto(base + prefix + "impact/")
    page.evaluate("document.fonts.ready")
    menu = page.locator("#menu-toggle")
    nav = page.locator("#section-links")
    if width <= 1120:
        menu.click()
    expect(nav).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (prefix, width)
    for group in nav.locator("details").all():
        toggle = group.locator("summary")
        toggle.click()
        expect(group.locator("a").first).to_be_visible()
        page.keyboard.press("Escape")
        expect(toggle).to_be_focused()
        expect(group.locator("a").first).to_be_hidden()
    nav.locator("summary").nth(1).click()
    nav.locator('a[href$="/teaching/"]').click()
    expect(page).to_have_url(base + prefix + "teaching/")
    if width <= 1120:
        expect(nav).to_be_hidden()


def check_home(page, base, directory, width):
    page.set_viewport_size({"width": width, "height": 900})
    page.goto(base + ("" if directory == "." else directory + "/"))
    page.evaluate("document.fonts.ready")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (directory, width)
    links = page.locator(".hop a")
    assert links.count() > 0
    for link in links.all():
        assert (ROOT / link.get_attribute("href").lstrip("/") / "index.html").exists(), link.get_attribute("href")

    field = page.locator("#try-pq")
    field.focus()
    field.press("Control+k")
    for key in ("Tab", "Shift+Tab"):
        page.keyboard.press(key)
        expect(page.locator("#palq")).to_be_focused()
    page.keyboard.type("zzzz")
    expect(page.locator("#pall .none")).to_be_visible()
    page.keyboard.press("Enter")
    page.keyboard.press("Escape")
    expect(field).to_be_focused()

    button = page.locator("#palbtn")
    if button.is_visible():
        button.click()
        page.keyboard.press("Escape")
        expect(button).to_be_focused()


if __name__ == "__main__":
    with sync_playwright() as playwright:
        executable = os.environ.get("CHROME_EXECUTABLE")
        browser = playwright.chromium.launch(**({"executable_path": executable} if executable else
                                                {"channel": os.environ.get("CHROME_CHANNEL", "chrome") or None}))
        server, base = serve()
        print("CSP clean on", check_csp(browser.new_context(), base), "pages")
        # The accessibility checker is injected as an inline script, which the pages' own policy correctly blocks.
        page = browser.new_context(bypass_csp=True).new_page()
        print("Phone width clean on", check_phone_width(page, base), "pages")
        for language in (".", "tr", "es", "pt"):
            for viewport in (375, 1121, 1440):
                check_menu(page, base, "" if language == "." else language + "/", viewport)
            for viewport in (390, 1363):
                check_home(page, base, language, viewport)
        for scheme in ("light", "dark"):
            page.emulate_media(color_scheme=scheme)
            for path in QUALITY_PAGES:
                for viewport in (390, 834, 1440):
                    check_quality(page, base, path, viewport)
        server.shutdown()
        browser.close()
