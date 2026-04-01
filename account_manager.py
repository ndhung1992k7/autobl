import threading
import json
import os

ACCOUNT_FILE = "accounts.json"
lock = threading.Lock()

class AccountManager:
    def __init__(self, file=ACCOUNT_FILE):
        self.accounts_file = file
        self._ensure_file()

    def _ensure_file(self):
        if not os.path.exists(self.accounts_file):
            with open(self.accounts_file, 'w') as f:
                json.dump([], f)

    def load_accounts(self):
        with lock, open(self.accounts_file, 'r') as f:
            return json.load(f)

    def save_accounts(self, accounts):
        with lock, open(self.accounts_file, 'w') as f:
            json.dump(accounts, f, indent=2)

    def list_accounts(self):
        return self.load_accounts()

    def add_account(self, username, cookie, proxy, status="active", platform="facebook"):
        accounts = self.load_accounts()
        accounts.append({
            "username": username,
            "cookie": cookie,
            "proxy": proxy,
            "status": status,
            "platform": platform  # facebook | tiktok | instagram
        })
        self.save_accounts(accounts)
        return True

    def update_status(self, username, status):
        accounts = self.load_accounts()
        for acc in accounts:
            if acc["username"] == username:
                acc["status"] = status
        self.save_accounts(accounts)

    def remove_account(self, username):
        accounts = self.load_accounts()
        accounts = [acc for acc in accounts if acc["username"] != username]
        self.save_accounts(accounts)