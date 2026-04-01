import socket
import random
import requests

class ProxyManager:
    def __init__(self, proxies: list):
        self.proxies = proxies or []

    def assign_proxy(self, idx=None):
        """Random proxy nếu idx=None, hoặc lấy theo idx (dùng cho gắn cố định account)."""
        if not self.proxies:
            return None
        return self.proxies[idx % len(self.proxies)] if idx is not None else random.choice(self.proxies)

    def test_proxy(self, proxy, timeout=10):
        """Test proxy. Trả về True nếu OK."""
        try:
            proxies = {
                "http": proxy,
                "https": proxy
            }
            resp = requests.get("https://api.ipify.org?format=json", proxies=proxies, timeout=timeout)
            return resp.status_code == 200
        except:
            return False

    def filter_working_proxies(self):
        """Trả list proxy hoạt động được."""
        return [proxy for proxy in self.proxies if self.test_proxy(proxy)]

    def format_playwright(self, proxy):
        """
        Chuyển proxy về dict Playwright require, ví dụ:
        socks5://user:pass@host:port
        """
        if not proxy:
            return None
        if proxy.startswith('http'):
            return {"server": proxy}
        elif proxy.startswith('socks5'):
            return {"server": proxy}
        else:
            return {"server": "http://" + proxy}