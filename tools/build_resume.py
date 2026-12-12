"""Build the resume PDF from tools/resume.html with headless Chromium (Playwright).

    python tools/build_resume.py                       # -> resume.pdf (the public copy the site offers)
    python tools/build_resume.py --phone "555 0100" --out "C:/somewhere/Resume.pdf"   # a private copy

The public copy never carries a phone number: the site is public. A phone number is only ever
passed on the command line, so it is not stored in this repo.
"""

import argparse
import asyncio
import re
from html import escape
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--phone", default="")
    ap.add_argument("--out", default=str(ROOT / "resume.pdf"))
    args = ap.parse_args()

    html = (ROOT / "tools" / "resume.html").read_text(encoding="utf-8")
    phone = f"{escape(args.phone)} · " if args.phone else ""
    html = html.replace("{{PHONE}}", phone)

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.set_content(html)
        await page.pdf(path=args.out, format="Letter", print_background=True,
                       margin={"top": "0.4in", "bottom": "0.4in", "left": "0.6in", "right": "0.6in"})
        await browser.close()

    pages = len(re.findall(rb"/Type\s*/Page\b", Path(args.out).read_bytes()))
    print(f"saved {args.out} ({pages} page{'s' if pages != 1 else ''})")


asyncio.run(main())
