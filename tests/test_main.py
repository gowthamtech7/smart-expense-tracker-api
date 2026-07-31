from fastapi.testclient import TestClient
from src.main import app
import os
import src.database as db

client = TestClient(app)

def setup_module(module):
    # Setup test file
    db.DATA_FILE = "test_data.json"
    if os.path.exists(db.DATA_FILE):
        os.remove(db.DATA_FILE)

def teardown_module(module):
    # Clean up test file
    if os.path.exists(db.DATA_FILE):
        os.remove(db.DATA_FILE)

def test_create_expense():
    response = client.post("/expenses", json={"title": "Coffee", "amount": 5.5, "category": "Food", "date": "2026-07-31"})
    assert response.status_code == 201
    assert response.json()["title"] == "Coffee"
    assert "id" in response.json()

def test_get_expenses():
    response = client.get("/expenses")
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_get_total():
    response = client.get("/expenses/total")
    assert response.status_code == 200
    assert response.json()["total"] == 5.5

def test_delete_expense():
    response = client.get("/expenses")
    expense_id = response.json()[0]["id"]
    delete_response = client.delete(f"/expenses/{expense_id}")
    assert delete_response.status_code == 204
    
    # Verify deletion
    verify_response = client.get("/expenses")
    assert len(verify_response.json()) == 0
