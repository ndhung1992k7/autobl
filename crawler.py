import asyncio
from playwright.async_api import async_playwright
from utils import random_user_agent, sleep_random, retry_on_exception
import logging

PLATFORM_CONFIG = {
    "facebook": {
        "feed_url": "https://www.facebook.com/reels/",
        "link_selector": "a[href*='/reel/']"
    },
    "tiktok": {
        "feed_url": "https://www.tiktok.com/foryou",
        "link_selector": "a[href*='/video/']"
    },
    "instagram": {
        "feed_url": "https://www.instagram.com/explore/",
        "link_selector": "a[href*='/reel/'], a[href*='/p/']"
    }
}

@retry_on_exception(max_retries=3, delay_sec=5)
async def auto_scroll(page, scroll_times=20, scroll_delay=(1, 2)):
    for _ in range(scroll_times):
        await page.keyboard.down("PageDown")
        await asyncio.sleep(random.uniform(*scroll_delay))

async def crawl(platform="facebook", cookie="", proxy=None, max_links=20, outfile="links.txt"):
    config = PLATFORM_CONFIG[platform]
    url = config["feed_url"]
    selector = config["link_selector"]

    playwright = await async_playwright().start()
    browser = await playwright.chromium.launch(headless=True, proxy=proxy)
    context = await browser.new_context(user_agent=random_user_agent())
    if cookie:
        # cookie theo định dạng playwright (list of dict)
        context.add_cookies([
            {"name": c.split('=')[0], "value": c.split('=')[1], "domain": "." + url.split('/')[2]}
            for c in cookie.split("; ") if "=" in c
        ])
    page = await context.new_page()
    await page.goto(url)

    await auto_scroll(page)
    elements = await page.query_selector_all(selector)
    links = set()

    for el in elements:
        href = await el.get_attribute("href")
        if href and href.startswith("http"):
            links.add(href)
        elif href:
            links.add("https://" + url.split("/")[2] + href)

    browser.close()
    with open(outfile, "w") as f:
        for link in list(links)[:max_links]:
            f.write(link + "\n")

    logging.info(f"[CRAWLER] {platform} - Crawled {len(links)} links -> {outfile}")
    return list(links)[:max_links]

# Ví dụ chạy module đơn lẻ
if __name__ == "__main__":
    asyncio.run(crawl(platform="facebook", cookie="", max_links=10, outfile="facebook_links.txt"))