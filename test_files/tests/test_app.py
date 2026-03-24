
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_order():
    r = client.post('/orders', json={'customer_name':'Test','product':'Item'})
    assert r.status_code == 200
    assert 'order_id' in r.json()
