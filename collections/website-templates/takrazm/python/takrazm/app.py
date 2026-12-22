from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE = Path(__file__).resolve().parent
app = FastAPI(title="Takrazm Reference Storefront", version="0.1.0")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")
templates = Jinja2Templates(directory=BASE / "templates")

CATEGORIES = [
    {"name": "تجهیزات رزمی", "slug": "combat"},
    {"name": "بدنسازی و تناسب اندام", "slug": "fitness"},
    {"name": "تجهیزات هوازی", "slug": "cardio"},
    {"name": "کراس‌فیت", "slug": "crossfit"},
    {"name": "یوگا و پیلاتس", "slug": "yoga-pilates"},
]
PRODUCTS = [
    {"name": "دستکش تمرین رزمی", "category": "تجهیزات رزمی", "price": "استعلام قیمت", "tag": "تمرین"},
    {"name": "دمبل قابل تنظیم", "category": "بدنسازی و تناسب اندام", "price": "استعلام قیمت", "tag": "قدرتی"},
    {"name": "تردمیل ورزشی", "category": "تجهیزات هوازی", "price": "استعلام قیمت", "tag": "هوازی"},
    {"name": "مت یوگا", "category": "یوگا و پیلاتس", "price": "استعلام قیمت", "tag": "انعطاف"},
]

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {
        "title": "فروشگاه تجهیزات ورزشی",
        "categories": CATEGORIES,
        "products": PRODUCTS,
    })

@app.get("/health")
async def health():
    return {"status": "ok", "version": app.version}
