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
