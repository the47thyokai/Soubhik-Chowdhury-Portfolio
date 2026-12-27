import sys
from playwright.sync_api import sync_playwright

PAGES = ["index.html", "tournaments.html", "scrims.html", "admin.html"]
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page()
    ok = True
    for p in PAGES:
        errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(f"http://127.0.0.1:8090/{p}", wait_until="networkidle")
        pg.wait_for_timeout(1500)
        # page-specific render checks
        if p == "index.html":
            got = pg.locator(".news-feature, .news-card").count()
            hap = pg.locator(".hap-row").count()
            print(f"{p}: news cards={got} hap rows={hap}")
            ok &= got > 0
        if p == "tournaments.html":
            tabs = pg.locator(".bracket-tabs button").count()
            print(f"{p}: tabs={tabs}")
            ok &= tabs == 3
        if p == "scrims.html":
            days = pg.locator(".scrim-day").count()
            print(f"{p}: scrim days={days}")
            ok &= days > 0
        if p == "admin.html":
            rows = pg.locator(".ad-row").count()
            print(f"{p}: admin rows={rows}")
            ok &= rows > 0
        for e in errs:
            print(f"  [console] {e}")
            ok = False
    print("ALL OK" if ok else "FAILURES PRESENT")
    b.close()
    sys.exit(0 if ok else 1)
