
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "SMS Spam Classifier API is running"
    }


def test_spam_message():
    response = client.post(
        "/classify",
        json={"message": "Congratulations! You won a free prize. Call now!"}
    )
    assert response.status_code == 200
    assert response.json()["prediction"] == "spam"


def test_ham_message():
    response = client.post(
        "/classify",
        json={"message": "Hey, are we still meeting for lunch tomorrow?"}
    )
    assert response.status_code == 200
    assert response.json()["prediction"] == "ham"


def test_empty_message():
    response = client.post(
        "/classify",
        json={"message": ""}
    )
    assert response.status_code == 200
    assert response.json()["prediction"] in ["ham", "spam"]


def test_missing_message():
    response = client.post("/classify", json={})
    assert response.status_code == 422
