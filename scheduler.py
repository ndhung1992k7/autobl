import threading
import asyncio
from queue import Queue
from comment_engine import CommentEngine
from account_manager import AccountManager
import logging
import time

class Task:
    def __init__(self, platform, link, comment_text, username):
        self.platform = platform
        self.link = link
        self.comment_text = comment_text
        self.username = username

class Scheduler:
    def __init__(self, config, engine=None):
        self.queue = Queue()
        self.config = config
        self.account_mgr = AccountManager()
        self.engine = engine or CommentEngine(config.get("delay_min", 30), config.get("delay_max", 120))
        self.running = False
        self.threads = []

    def add_task(self, platform, link, comment_text, username):
        self.queue.put(Task(platform, link, comment_text, username))

    def start(self):
        self.running = True
        max_threads = self.config.get("max_threads", 5)
        for _ in range(max_threads):
            t = threading.Thread(target=self.worker)
            t.start()
            self.threads.append(t)
        logging.info(f"Scheduler started with {max_threads} threads")

    def stop(self):
        self.running = False

    def worker(self):
        while self.running:
            try:
                task = self.queue.get(timeout=2)
            except:
                continue
            accs = self.account_mgr.list_accounts()
            account = next((a for a in accs if a['username'] == task.username), None)
            if not account or account['status'] != 'active':
                logging.warning(f"Account {task.username} không khả dụng")
                continue

            # NOTE: Có thể get proxy/account từ acc/proxy manager
            try:
                asyncio.run(self.engine.comment(task.platform, task.link, task.comment_text, account['cookie'], proxy=None))  # proxy=None vì cấu hình ở acc
                logging.info(f"Task {task.link} {task.username} done")
            except Exception as e:
                logging.error(f"Task fail {task.link} {task.username}: {e}")
            finally:
                time.sleep(self.config.get("account_delay", 60))
                self.queue.task_done()