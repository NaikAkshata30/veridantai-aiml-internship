from fastapi.testclient import TestClient

from day05_model_api.app.main import app

import pytest


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client

def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "model_loaded": True
    }

def test_valid_prediction(client):
    payload = {
        "MedInc": 8.5,
        "HouseAge": 25,
        "AveRooms": 6.2,
        "AveBedrms": 1.1,
        "Population": 1200,
        "AveOccup": 3.0,
        "Latitude": 34.05,
        "Longitude": -118.25
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200
    assert isinstance(response.json()["predicted_price"], (int, float))
    assert response.json()["currency"] == "USD"

def test_missing_field(client):
    payload = {
        "MedInc": 8.5,
        "HouseAge": 25,
        "AveRooms": 6.2,
        "AveBedrms": 1.1,
        "Population": 1200,
        "AveOccup": 3.0,
        "Latitude": 34.05
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422

def test_negative_value(client):
    payload = {
        "MedInc": -8.5,
        "HouseAge": 25,
        "AveRooms": 6.2,
        "AveBedrms": 1.1,
        "Population": 1200,
        "AveOccup": 3.0,
        "Latitude": 34.05,
        "Longitude": -118.25
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422