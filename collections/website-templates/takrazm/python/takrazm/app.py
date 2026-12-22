from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE = Path(__file__).resolve().parent
app = FastAPI(title="Takrazm Reference Storefront", version="0.2.0")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")
templates = Jinja2Templates(directory=BASE / "templates")

CATEGORIES = [
    {"name": "تجهیزات ایمنی", "slug": "safety", "count": 501},
    {"name": "تجهیزات باشگاهی", "slug": "gym", "count": 1200},
    {"name": "پوشاک رزمی", "slug": "apparel", "count": 800},
    {"name": "سلاح‌های ورزشی", "slug": "training-weapons", "count": 250},
    {"name": "یوگا و پیلاتس", "slug": "yoga-pilates", "count": 320},
    {"name": "تجهیزات هوازی", "slug": "cardio", "count": 450},
]
PRODUCTS = [
    {"name": "فوم رولر", "slug": "foam-roller", "category": "یوگا و پیلاتس", "category_slug": "yoga-pilates", "price": "استعلام قیمت", "tag": "ریکاوری", "description": "نمونه نمایشی محصول با ساختار گالری، مشخصات و متغیرهای قابل انتخاب.", "images": ["نمای تصویر ۱", "نمای تصویر ۲", "نمای تصویر ۳"], "attributes": {"طول": ["۳۰ سانتی‌متر", "۴۵ سانتی‌متر", "۶۰ سانتی‌متر", "۹۰ سانتی‌متر"], "رنگ": ["بنفش", "آبی"]}},
    {"name": "دستکش تمرین رزمی", "slug": "training-gloves", "category": "تجهیزات ایمنی", "category_slug": "safety", "price": "استعلام قیمت", "tag": "محافظتی", "description": "نمونه نمایشی برای صفحه محصول و مشخصات فنی.", "images": ["نمای تصویر ۱"], "attributes": {"سایز": ["S", "M", "L"], "رنگ": ["مشکی", "قرمز"]}},
    {"name": "دمبل قابل تنظیم", "slug": "adjustable-dumbbell", "category": "تجهیزات باشگاهی", "category_slug": "gym", "price": "استعلام قیمت", "tag": "قدرتی", "description": "نمونه نمایشی تجهیزات قدرتی.", "images": ["نمای تصویر ۱"], "attributes": {"وزن": ["۵ کیلوگرم", "۱۰ کیلوگرم"]}},
    {"name": "مت یوگا", "slug": "yoga-mat", "category": "یوگا و پیلاتس", "category_slug": "yoga-pilates", "price": "استعلام قیمت", "tag": "انعطاف", "description": "نمونه نمایشی تجهیزات تمرین.", "images": ["نمای تصویر ۱"], "attributes": {"رنگ": ["آبی", "سبز"]}},
    {"name": "تردمیل ورزشی", "slug": "treadmill", "category": "تجهیزات هوازی", "category_slug": "cardio", "price": "استعلام قیمت", "tag": "هوازی", "description": "نمونه نمایشی دستگاه هوازی.", "images": ["نمای تصویر ۱"], "attributes": {"مدل": ["خانگی", "باشگاهی"]}},
]

def render(request: Request, template: str, **context):
    return templates.TemplateResponse(request, template, context)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return render(request, "index.html", title="فروشگاه تجهیزات ورزشی", categories=CATEGORIES, products=PRODUCTS)

@app.get("/shop", response_class=HTMLResponse)
async def shop(request: Request, q: str = ""):
    filtered = [p for p in PRODUCTS if q.casefold() in p["name"].casefold()] if q else PRODUCTS
    return render(request, "shop.html", title="فروشگاه", products=filtered, query=q, result_count=len(filtered))

@app.get("/category/{slug}", response_class=HTMLResponse)
async def category(request: Request, slug: str):
    selected = next((c for c in CATEGORIES if c["slug"] == slug), None)
    if selected is None:
        return render(request, "category.html", title="دسته‌بندی یافت نشد", category=None, products=[])
    products = [p for p in PRODUCTS if p["category_slug"] == slug]
    return render(request, "category.html", title=selected["name"], category=selected, products=products)

@app.get("/product/{slug}", response_class=HTMLResponse)
async def product(request: Request, slug: str):
    selected = next((p for p in PRODUCTS if p["slug"] == slug), None)
    return render(request, "product.html", title=selected["name"] if selected else "محصول یافت نشد", product=selected)

@app.get("/health")
async def health():
    return {"status": "ok", "version": app.version}
