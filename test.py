"""Run with: pip install playwright && playwright install chromium && python test.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).parent.resolve()
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 820, "height": 800})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto((root / "index.html").as_uri())
    for name in ("sample.pptx", "sample.docx"):
        page.set_input_files("#file", root / name)
        page.wait_for_selector(".card img")
        assert page.locator(".card").count() == 1, name
        assert page.locator(".keep").evaluate("e => e.style.width") == "60%", name
    page.wait_for_timeout(500)
    page.screenshot(path=root / "docs/screenshot.png", full_page=True)
    assert not errors, errors
    browser.close()
print("All checks passed")
