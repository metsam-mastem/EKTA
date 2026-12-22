from fastapi.testclient import TestClient
from takrazm.app import app

client = TestClient(app)

def test_health_endpoint_reports_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_homepage_is_persian_rtl():
    response = client.get("/")
    assert response.status_code == 200
    assert 'lang="fa" dir="rtl"' in response.text
    assert "دسته‌بندی محصولات" in response.text
    assert "تجهیزات ایمنی" in response.text

def test_shop_archive_and_search():
    response = client.get("/shop")
    assert response.status_code == 200
    assert "فروشگاه" in response.text
    assert "فوم رولر" in response.text
    filtered = client.get("/shop?q=فوم")
    assert filtered.status_code == 200
    assert "فوم رولر" in filtered.text
    assert "دمبل قابل تنظیم" not in filtered.text

def test_category_archive():
    response = client.get("/category/safety")
    assert response.status_code == 200
    assert "تجهیزات ایمنی" in response.text
    assert "دستکش تمرین رزمی" in response.text
    assert "278 محصول" in response.text

def test_product_detail_contains_gallery_and_attributes():
    response = client.get("/product/foam-roller")
    assert response.status_code == 200
    assert "فوم رولر" in response.text
    assert "نمای تصویر" in response.text
    assert "۳۰ سانتی‌متر" in response.text
    assert "بنفش" in response.text


def test_unknown_category_and_product_return_404():
    assert client.get("/category/does-not-exist").status_code == 404
    assert client.get("/product/does-not-exist").status_code == 404
