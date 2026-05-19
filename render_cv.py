import asyncio
from playwright.async_api import async_playwright
from pathlib import Path

DIR = Path(__file__).parent.resolve()

async def render():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(f"file://{DIR / 'cv.html'}")
        await page.evaluate("document.fonts.ready")
        await page.pdf(
            path=str(DIR / "Curriculo.pdf"),
            format="A4",
            print_background=True,
            prefer_css_page_size=True,
        )
        await browser.close()
        print(f"PDF gerado: {DIR / 'Curriculo.pdf'}")

asyncio.run(render())