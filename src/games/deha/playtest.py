import sys, http.server, threading, functools, os
from playwright.sync_api import sync_playwright

root = os.path.dirname(os.path.abspath(sys.argv[1])); name = os.path.basename(sys.argv[1])
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)
H.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8765), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()

def click_text(pg, t): pg.locator("#work button", has_text=t).first.click()

# One solution per mission, driven only through the UI
def solve(pg, i):
    w = "#work "
    if i in (0, 1, 8, 16):
        pg.fill("#response", {0: "18", 1: "East", 8: "22", 16: "10"}[i])
    elif i == 2: pg.click(w + '[data-i="0"]')
    elif i == 3:
        for t in ["Check", "Calibrate", "Seal", "Measure", "Launch"]: click_text(pg, t)
    elif i in (4, 12): click_text(pg, "South")
    elif i == 7: click_text(pg, "MIXED")
    elif i == 5:
        for n in "BCDE": pg.click(w + f'[data-node="{n}"]')
    elif i == 6:
        for mv in ["1,0", "1,0", "0,1", "0,1", "1,0", "1,0", "0,1", "0,1"]: pg.click(w + f'[data-move="{mv}"]')
    elif i == 9:
        for k, v in enumerate(["Lens", "Drone", "Radio", "Compass"]): pg.select_option(f"#assign{k}", v)
    elif i == 10:
        for x in "CD": pg.click(w + f'[data-id="{x}"]')
    elif i == 11:
        for x in [1, 0, 1, 0]: pg.click(w + f'[data-i="{x}"]')
    elif i == 13:
        for k, c in enumerate("0010001110011101111101010"):
            if c == "1": pg.click(w + f'[data-i="{k}"]')
    elif i == 14:
        def sel(*ids):
            for x in ids: pg.click(w + f'[data-person="{x}"]')
            pg.click("#cross")
        sel("A", "B"); sel("A"); sel("C", "D"); sel("B"); sel("A", "B")
    elif i == 15:
        for b in [0, 2, 4, 5, 7]: pg.click(w + f'[data-bit="{b}"]')
    elif i == 17: pg.click(w + '[data-cell="9"]')
    elif i == 18:
        for c in [3, 1, 0, 2]: pg.click(w + f'[data-card="{c}"]')
    elif i == 19:
        for n in [0, 4, 7]: pg.click(w + f'[data-light="{n}"]')

errors = []
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 800})
    pg.on("console", lambda m: m.type in ("error", "warning") and errors.append(m.text))
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(f"http://127.0.0.1:8765/{name}")
    pg.click("#begin")
    for i in range(20):
        if pg.locator("#continue").count(): pg.click("#continue")
        # wrong answer first on text puzzles, to exercise the fail path
        if i == 8:
            pg.fill("#response", "64"); pg.click("button[type=submit]")
            assert "Not yet" in pg.inner_text("#status"), "wrong-answer path"
        solve(pg, i)
        pg.click("#answer button[type=submit]")
        st = pg.inner_text("#status")
        print(f"{i+1:02d}", "OK " if "SIGNAL RESTORED" in st else "FAIL", st[:60].replace("\n", " "))
        pg.click("#next")
    print("debrief:", pg.inner_text(".lede"))
    pg.screenshot(path="/tmp/deha-debrief.png", full_page=False)
    # terminal + XSS probe in the only free-text inputs
    pg.fill("#terminal-input", "<img src=x onerror=alert(1)>"); pg.click("#terminal-form button")
    print("terminal echo safe:", pg.locator("#terminal-output img").count() == 0)
    with pg.expect_download() as d: pg.click("#download")
    print("download:", d.value.suggested_filename)
    b.close()
print("console errors:", [e for e in errors if "favicon" not in e] or "none")
