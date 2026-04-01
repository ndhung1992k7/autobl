import asyncio
from playwright.async_api import async_playwright
from utils import random_user_agent, sleep_random, spin_text, retry_on_exception
import logging

class CommentEngine:
    def __init__(self, delay_min=30, delay_max=120):
        self.delay_min = delay_min
        self.delay_max = delay_max

    @retry_on_exception(max_retries=3, delay_sec=5)
    async def comment(self, platform, link, comment_text, cookie, proxy=None):
        """Comment lên link cụ thể."""
        playwright = await async_playwright().start()
        browser = await playwright.chromium.launch(headless=True, proxy=proxy)
        context = await browser.new_context(user_agent=random_user_agent())

        # Thêm cookie
        if cookie:
            context.add_cookies([
                {"name": c.split('=')[0], "value": c.split('=')[1], "domain": "." + link.split('/')[2]}
                for c in cookie.split("; ") if "=" in c
            ])
        page = await context.new_page()
        await page.goto(link)

        # Anti detect: random delay
        await asyncio.sleep(random.uniform(2, 6))

        # Tùy nền tảng chọn selector
        if platform == "facebook":
            textarea_selector = "div[contenteditable='true']"
        elif platform == "tiktok":
            textarea_selector = "div[role='textbox']"
        elif platform == "instagram":
            textarea_selector = "textarea"
        else:
            logging.error("Unsupported platform: " + platform)
            return False

        await page.wait_for_selector(textarea_selector, timeout=15000)
        text = spin_text(comment_text)
        await page.click(textarea_selector)
        await page.keyboard.type(text, delay=random.randint(30, 100))
        await asyncio.sleep(random.uniform(1, 2))
        await page.keyboard.press("Enter")
        logging.info(f"[COMMENT] {platform}: {link} - {text}")

        await asyncio.sleep(random.randint(self.delay_min, self.delay_max))
        await browser.close()
        return True