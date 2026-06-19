import pytest 
from fastapi.testclient import TestClient
from main import app 

client = TestClient(app)

def test_get_all_quotes():
    response = client.get('/quote')
    assert response.status_code == 200

