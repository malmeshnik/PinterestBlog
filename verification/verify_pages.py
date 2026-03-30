import asyncio
import os
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        # Test Homepage
        print("Taking homepage screenshots...")
        await page.set_viewport_size({"width": 1280, "height": 800})
        await page.goto('http://localhost:8000/', wait_until='networkidle')
        await page.screenshot(path='verification/screenshots/homepage_desktop.png', full_page=True)

        await page.set_viewport_size({"width": 375, "height": 812})
        await page.screenshot(path='verification/screenshots/homepage_mobile.png', full_page=True)

        # Test Post Detail
        print("Taking post detail screenshots...")
        await page.set_viewport_size({"width": 1280, "height": 800})
        await page.goto('http://localhost:8000/', wait_until='networkidle')
        post_link = await page.query_selector('.post-card-link')
        if post_link:
            href = await post_link.get_attribute('href')
            await page.goto(f'http://localhost:8000{href}', wait_until='networkidle')
            await page.screenshot(path='verification/screenshots/post_detail_desktop.png', full_page=True)

            await page.set_viewport_size({"width": 375, "height": 812})
            await page.screenshot(path='verification/screenshots/post_detail_mobile.png', full_page=True)

        # Test Category Page
        print("Taking category page screenshots...")
        await page.set_viewport_size({"width": 1280, "height": 800})
        await page.goto('http://localhost:8000/', wait_until='networkidle')
        cat_link = await page.query_selector('.header-nav a')
        if cat_link:
            href = await cat_link.get_attribute('href')
            await page.goto(f'http://localhost:8000{href}', wait_until='networkidle')
            await page.screenshot(path='verification/screenshots/category_desktop.png', full_page=True)

        await browser.close()
        print("Done.")

if __name__ == "__main__":
    asyncio.run(run())
