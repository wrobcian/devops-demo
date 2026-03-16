import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_returns_200(client):
    response = client.get('/')
    assert response.status_code == 200

def test_home_has_message(client):
    response = client.get('/')
    data = response.get_json()
    assert "message" in data
    assert "hostname" in data

def test_health_returns_200(client):
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"

def test_info_returns_correct_app(client):
    response = client.get('/info')
    assert response.status_code == 200
    data = response.get_json()
    assert data["app"] == "devops-demo"

def test_status_endpoint(client):
    response = client.get('/api/status')
    assert response.status_code == 200
    data = response.get_json()
    assert "services" in data

def test_visit_counter(client):
    response1 = client.get('/')
    count1 = response1.get_json()["visit_count"]
    response2 = client.get('/')
    count2 = response2.get_json()["visit_count"]
    assert count2 == count1 + 1