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
    codes = []
    for i in range(20):
        if pg.locator("#continue").count(): pg.click("#continue")
        if i == 0:
            # two quick wrong answers = guessing: puzzle resets, coach shows, check locks
            pg.fill("#response", "17"); pg.click("#checkBtn")
            pg.fill("#response", "19"); pg.click("#checkBtn")
            assert pg.locator("#coach").is_visible(), "coach should show after guessing"
            assert pg.input_value("#response") == "", "puzzle should reset"
            assert pg.locator("#checkBtn").is_disabled(), "think-time lock"
            print("guess detection: reset + coach + lock OK")
            pg.wait_for_timeout(15500)
        if i == 8:
            pg.fill("#response", "64"); pg.click("button[type=submit]")
            assert "Not yet" in pg.inner_text("#status"), "wrong-answer path"
        if i == 12:
            pg.click("#hint")
        solve(pg, i)
        pg.click("#answer button[type=submit]")
        st = pg.inner_text("#status")
        print(f"{i+1:02d}", "OK " if "SIGNAL RESTORED" in st else "FAIL", st[:48].replace("\n", " "))
        pg.click("#next")
        if pg.locator("#go-on").count():
            head = pg.inner_text(".brief-grid")
            code = pg.inner_text("#reward-code") if pg.locator("#reward-code").count() else None
            print("   chapter", " ".join(head.split()), "code:", code)
            codes.append(code)
            if i == 4:
                # replay chapter 1 and finish it again, to check replay keeps the run consistent
                pg.click("#replay"); assert pg.locator("#continue").count(), "replay should show chapter intro"
                pg.click("#continue")
                for j in range(5):
                    if j == 0: pg.wait_for_timeout(100)
                    solve(pg, j); pg.click("#answer button[type=submit]"); pg.click("#next")
                print("   replayed chapter 1:", " ".join(pg.inner_text(".brief-grid").split()))
            pg.click("#go-on")
    print("score text:", pg.inner_text(".brief-grid").split())
    pg.click(".parent-guide >> nth=-1 >> summary")
    for c in codes:
        pg.fill("#verify-input", c); pg.click("#verify-btn"); print("verify", c, "->", pg.inner_text("#verify-out"))
    pg.fill("#verify-input", "DEHA-1G-AAAA-BBBB"); pg.click("#verify-btn"); print("verify fake ->", pg.inner_text("#verify-out"))
    print("debrief:", pg.inner_text(".lede"))
    pg.screenshot(path="/tmp/deha-debrief.png", full_page=False)
    # terminal + XSS probe in the only free-text inputs
    pg.fill("#terminal-input", "score"); pg.click("#terminal-form button"); print("terminal score:", pg.locator("#terminal-output div").last.inner_text())
    pg.fill("#terminal-input", "verify " + codes[0]); pg.click("#terminal-form button"); print("terminal verify:", pg.locator("#terminal-output div").last.inner_text())
    pg.fill("#terminal-input", "<img src=x onerror=alert(1)>"); pg.click("#terminal-form button")
    print("terminal echo safe:", pg.locator("#terminal-output img").count() == 0)
    with pg.expect_download() as d: pg.click("#download")
    print("download:", d.value.suggested_filename)
    b.close()
print("console errors:", [e for e in errors if "favicon" not in e] or "none")
