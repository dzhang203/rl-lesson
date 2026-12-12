"""Exercise the running marimo gallery with local Chrome. See README."""

from pathlib import Path
from time import monotonic
import sys
from playwright.sync_api import sync_playwright, expect


def check(page, file, url):
    start = monotonic()
    page.goto(url + "/?file=" + file.name)
    slider = page.get_by_role("slider").first
    radio = page.get_by_role("radio").first
    expect(radio).to_be_visible()
    expect(slider).not_to_be_visible()
    radio.click()
    table = page.locator("table").first
    expect(table).to_be_visible()
    expect(page.locator("svg[role=img]").first).to_be_visible()
    old = page.locator("table").all_text_contents()
    slider.press("ArrowRight")
    page.wait_for_timeout(550)
    if file.name.startswith("12"):
        page.get_by_text("Trade", exact=True).first.click()
        expect(page.get_by_text("A before", exact=True)).to_be_visible()
        page.get_by_text("Raid", exact=True).first.click()
        expect(page.get_by_text("Expected transfer", exact=True)).to_be_visible()
    elif file.name.startswith("07"):
        page.get_by_role("slider").last.press("ArrowRight")
        page.wait_for_timeout(550)
    elif file.name.startswith("13"):
        # The one-off price has no effect on the independent repeated policy table.
        page.get_by_role("slider").nth(1).press("ArrowRight")
        page.wait_for_timeout(550)
    elif file.name.startswith("09"):
        page.get_by_text("Rollout", exact=True).first.click()
    elif file.name.startswith("14"):
        slider.press("End")
        expect(
            page.get_by_role("heading", name="Both · follow week 52", exact=True)
        ).to_be_visible()
    elif file.name.startswith("06"):
        page.get_by_text("Reveal", exact=True).first.click()
    if not file.name.startswith("12"):
        assert old != page.locator("table").all_text_contents(), file
    page.get_by_text("Reveal worked answer", exact=True).first.click()
    page.wait_for_timeout(250)
    expect(page.locator(".katex-error")).to_have_count(0)
    expect(page.get_by_text("Traceback", exact=False)).to_have_count(0)
    page.get_by_text("Reset lesson", exact=True).first.click()
    expect(slider).not_to_be_visible()
    print(f"{file.name} passed in {monotonic() - start:.1f}s", flush=True)


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        for lesson in sorted(Path("lessons").glob("*.py")):
            page = browser.new_page()
            check(page, lesson, sys.argv[1] if len(sys.argv) > 1 else "http://localhost:2792")
            page.close()
        browser.close()
