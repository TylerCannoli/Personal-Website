"""Screenshot the running site: desktop, phone, and desktop with Lamplight on.

    streamlit run streamlit_app.py --server.port 8501 &   # in another terminal
    pip install playwright && python -m playwright install chromium
    python tools/screenshot.py                            # writes to docs/reference/_check/

Streamlit scrolls inside its own container, so a "full page" screenshot only
captures the viewport. That's why the viewport is made very tall instead.
"""

import asyncio
import sys
from pathlib import Path

from playwright.async_api import async_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8501"
OUT = Path(__file__).resolve().parent.parent / "docs" / "reference" / "_check"


async def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for name, width, height in [("desktop", 1280, 5200), ("mobile", 390, 7600)]:
            page = await browser.new_page(viewport={"width": width, "height": height})
            page.on("pageerror", lambda e: errors.append(str(e)))
            await page.goto(URL)
            await page.wait_for_selector("text=Send Word", timeout=30000)
            await page.wait_for_timeout(2500)
            await page.screenshot(path=str(OUT / f"{name}.png"))
            if name == "desktop":
                await page.click("text=Read the chapter >> nth=0")
                await page.get_by_text("Lamplight").click()
                await page.wait_for_timeout(2500)
                await page.screenshot(path=str(OUT / "lamplight.png"))
        await browser.close()
    print("page errors:", errors or "none")
    print("saved to", OUT)


asyncio.run(main())
