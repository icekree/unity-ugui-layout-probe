"""Optional offline Chromium smoke test. Run demo.py first."""
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(channel="chrome")
    page = browser.new_page(viewport={"width": 1180, "height": 735})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto((root / "viewer.html").as_uri())
    assert page.locator("nav button").count() == 7
    assert "75.0%" in page.locator("pre").inner_text()
    page.get_by_text("ancestor-clip", exact=True).click()
    assert "clip / box" in page.locator("pre").inner_text()
    assert page.locator("polygon").count() == 4
    page.locator("#search").fill("cli")
    assert page.locator("#nodes button").count() == 1
    page.locator("#nodes button").click()
    assert "clip / box" not in page.locator("pre").inner_text()
    page.set_viewport_size({"width": 375, "height": 780})
    page.get_by_text("unsupported-canvas", exact=True).click()
    assert "UNKNOWN" in page.locator("pre").inner_text()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.locator("#file").set_input_files(root / "examples/layouts.json")
    page.locator("#err").wait_for(state="visible", timeout=3000)
    page.locator("#file").set_input_files(next(root.glob("artifacts/demo/*/summary.json")))
    page.locator("#err").wait_for(state="hidden", timeout=3000)
    assert not errors, errors
    browser.close()
