# Multi-platform Auto Comment System (Facebook, TikTok, Instagram)

## CẤU TRÚC

```
project/
│
├── main.py
├── config.json
│
├── account_manager.py
├── proxy_manager.py
├── crawler.py
├── comment_engine.py
├── scheduler.py
│
├── web_dashboard.py
├── templates/
├── static/
│
└── utils.py
```

## HƯỚNG DẪN CÀI ĐẶT

### 1. Yêu cầu môi trường
- Python 3.10+
- Node.js (để cài playwright dependencies)

### 2. Cài Playwright và FastAPI
```bash
pip install playwright fastapi "uvicorn[standard]" jinja2 requests
playwright install
```

### 3. Chạy
Từ thư mục project:
```bash
python main.py
```
Truy cập: [http://localhost:8080](http://localhost:8080)

### 4. CẤU HÌNH
Sửa file `config.json` để thay đổi delay, thread,...

```json
{
  "delay_min": 30,
  "delay_max": 120,
  "account_delay": 60,
  "max_threads": 5
}
```

### 5. Sử dụng
- Vào Dashboard để xem trạng thái tài khoản / task / log
- Thêm tài khoản ở Account Manager (cần cookie, proxy)
- Thêm task ở Task Manager (dán link, nội dung comment dạng spin text)
- Bấm START để chạy tự động

### 6. Thông tin thêm
- Log xem tại mục Log/Log file hoặc terminal.
- Muốn tự crawl list reels? Dùng crawler.py (xem file).

---

## ANTI-DETECT

- Random user-agent, delay, spin-text, chạy threading.
- Proxy mỗi account.
- Không spam liên tục, delay hợp lý.

---

## LƯU Ý

- Cookie phải lấy đúng (từ trình duyệt profile)
- Hạn chế login nhiều lần dễ checkpoint!
- Kịch bản crawl reels chỉ mô phỏng, có thể cần tinh chỉnh selector.

---

**Mọi module, code, giao diện - đều tách riêng. Đủ cho scale & bảo trì nâng cấp.**
