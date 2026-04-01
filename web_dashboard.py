from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

import json
import os

from account_manager import AccountManager
from scheduler import Scheduler
from utils import setup_logger

setup_logger()
app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

with open("config.json", "r") as f:
    config = json.load(f)
account_mgr = AccountManager()
scheduler = Scheduler(config)

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    accounts = account_mgr.list_accounts()
    return templates.TemplateResponse("dashboard.html", {"request": request, "accounts": accounts})

@app.get("/accounts", response_class=HTMLResponse)
async def accounts(request: Request):
    accounts = account_mgr.list_accounts()
    return templates.TemplateResponse("account_manager.html", {"request": request, "accounts": accounts})

@app.post("/accounts/add", response_class=HTMLResponse)
async def add_account(username: str = Form(...), cookie: str = Form(...), proxy: str = Form(...), platform: str = Form(...)):
    account_mgr.add_account(username, cookie, proxy, "active", platform)
    return RedirectResponse("/accounts", status_code=302)

@app.get("/tasks", response_class=HTMLResponse)
async def tasks(request: Request):
    return templates.TemplateResponse("task_manager.html", {"request": request})

@app.post("/tasks/add", response_class=HTMLResponse)
async def add_task(platform: str = Form(...), link: str = Form(...), comment_text: str = Form(...), username: str = Form(...)):
    scheduler.add_task(platform, link, comment_text, username)
    return RedirectResponse("/tasks", status_code=302)

@app.post("/start", response_class=HTMLResponse)
async def start_scheduler():
    scheduler.start()
    return RedirectResponse("/", status_code=302)

@app.post("/stop", response_class=HTMLResponse)
async def stop_scheduler():
    scheduler.stop()
    return RedirectResponse("/", status_code=302)

# Dữ liệu log thực tế - recommend dùng websocket/log file với js trên frontend,
# Ở đây chỉ mô phỏng cơ bản
@app.get("/logs", response_class=HTMLResponse)
async def logs(request: Request):
    with open("log.txt", "r") as f:
        logs = f.readlines()[-100:]
    return templates.TemplateResponse("logs.html", {"request": request, "logs": logs})