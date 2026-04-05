import pytest
from app import app, is_valid_cep


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_valid_cep_format():
    assert is_valid_cep("01001000") is True


def test_invalid_cep_format():
    assert is_valid_cep("0100100") is False
    assert is_valid_cep("0100100a") is False
    assert is_valid_cep("") is False


def test_invalid_cep_returns_400(client):
    response = client.get("/cep/123")
    assert response.status_code == 400


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"
