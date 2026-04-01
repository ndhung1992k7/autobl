import random
import time
import logging
import re

USER_AGENTS = [
    # Một số user-agent phổ biến, có thể mở rộng thêm
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.4 Safari/605.1.15",
    "Mozilla/5.0 (Linux; Android 12; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Mobile Safari/537.36",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 14_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Mobile Safari/604.1"
]

def random_user_agent():
    """Chọn random user agent."""
    return random.choice(USER_AGENTS)

def sleep_random(delay_min, delay_max):
    """Sleep với thời gian random."""
    t = random.randint(delay_min, delay_max)
    logging.info(f"Sleeping for {t} seconds")
    time.sleep(t)

def spin_text(text: str):
    """Spin text theo dạng {A|B|C}"""
    pattern = re.compile(r'\{([^{}]*)\}')

    while True:
        match = pattern.search(text)
        if not match:
            break
        options = match.group(1).split('|')
        text = text[:match.start()] + random.choice(options) + text[match.end():]
    return text

def setup_logger():
    """Init logger."""
    logging.basicConfig(
        level=logging.INFO,
        format='[%(asctime)s][%(levelname)s]: %(message)s',
        handlers=[logging.StreamHandler()]
    )

def retry_on_exception(max_retries=3, delay_sec=5):
    """Decorator tự động retry khi function lỗi."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            tries = 0
            while tries < max_retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    logging.warning(f"Error: {e}. Retry in {delay_sec}s [{tries+1}/{max_retries}]")
                    time.sleep(delay_sec)
                    tries += 1
            raise Exception("Max retries reached.")
        return wrapper
    return decorator

setup_logger()