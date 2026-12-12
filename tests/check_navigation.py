"""Exercise the built pages with the runner's installed Chrome."""
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


ROOT = Path(__file__).resolve().parents[1]


def check_home(page, directory, width):
    page.set_viewport_size({"width": width, "height": 900})
    page.goto((ROOT / directory / "index.html").as_uri())
    page.evaluate("document.fonts.ready")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (directory, width)
    links = page.locator('.routebox a[href^="#"]')
    assert links.count() > 0
    for link in links.all():
        expect(page.locator(link.get_attribute("href"))).to_have_count(1)

    field = page.locator("#try-pq")
    field.focus()
    field.press("Control+k")
    for key in ("Tab", "Shift+Tab"):
        page.keyboard.press(key)
        expect(page.locator("#palq")).to_be_focused()
    page.keyboard.press("Escape")
    expect(field).to_be_focused()

    button = page.locator("#palbtn")
    if button.is_visible():
        button.click()
        page.keyboard.press("Escape")
        expect(button).to_be_focused()


if __name__ == "__main__":
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="chrome")
        page = browser.new_page()
        for language in (".", "tr", "es", "pt"):
            for viewport in (390, 1363):
                check_home(page, language, viewport)
        browser.close()
