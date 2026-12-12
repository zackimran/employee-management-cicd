
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["status"] == "Running"

def test_employees():
    client = app.test_client()
    response = client.get("/employees")
    assert response.status_code == 200
    assert len(response.json) == 3

def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

