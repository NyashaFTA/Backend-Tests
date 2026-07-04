from api_tests.models import UserResponse, FakeUserCreate
import requests
import pytest

BASE_URL = "http://127.0.0.1:8000/api/v1"

def test_get_user(api_session):
    response = api_session.get(f"{BASE_URL}/users/1")

    assert response.status_code == 200, f"Ошибка. Сервер ответил: {response.text}"

    json_data = response.json()
    user = UserResponse(**json_data)

    assert user.id == 1
    assert user.name == "Test"
    assert user.email == "test@abc.c"
    assert user.is_active is True

def test_register_new_user(api_session):

    fake_user = FakeUserCreate()
    response = api_session.post(f"{BASE_URL}/register", json=fake_user.model_dump())

    assert response.status_code == 201

    json_data = response.json()
    created_user = UserResponse.model_validate(json_data["user"])

    assert created_user.name == fake_user.name
    assert created_user.email == fake_user.email

def test_get_user_unathorized():
     
    response = requests.get(f"{BASE_URL}/users/1")
    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"