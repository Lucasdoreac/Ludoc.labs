import pytest
from fastapi.testclient import TestClient
from main import app, fake_users_db

@pytest.fixture(autouse=True)
def run_around_tests():
    # Code that will run before each test
    fake_users_db.clear()
    yield
    # Code that will run after each test
    fake_users_db.clear()


client = TestClient(app)

def test_register_user():
    response = client.post(
        "/users/register",
        json={"email": "test@example.com", "password": "password"},
    )
    assert response.status_code == 201
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"

def test_register_existing_user():
    client.post(
        "/users/register",
        json={"email": "test@example.com", "password": "password"},
    )
    response = client.post(
        "/users/register",
        json={"email": "test@example.com", "password": "password"},
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Email already registered"

def test_login_for_access_token():
    client.post(
        "/users/register",
        json={"email": "test@example.com", "password": "password"},
    )
    response = client.post(
        "/token",
        data={"username": "test@example.com", "password": "password"},
    )
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"

def test_login_with_incorrect_password():
    client.post(
        "/users/register",
        json={"email": "test@example.com", "password": "password"},
    )
    response = client.post(
        "/token",
        data={"username": "test@example.com", "password": "wrongpassword"},
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Incorrect username or password"
