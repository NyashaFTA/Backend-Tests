import os
import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "http://127.0.0.1:8000/api/v1"


@pytest.fixture(scope="session")
def test_user():
    valid_user_email = os.getenv("TEST_USER_EMAIL")
    valid_user_password = os.getenv("TEST_USER_PASSWORD")

    if not valid_user_email or not valid_user_password:
        raise ValueError(
        )

    return valid_user_email, valid_user_password


@pytest.fixture(scope="session")
def api_session(test_user):
    session = requests.Session()

    email, password = test_user

    auth_data = {"email": email, "password": password}

    response = session.post(f"{BASE_URL}/login", json=auth_data)
    response.raise_for_status()

    token = response.json()["access_token"]
    session.headers.update({"Authorization": f"Bearer {token}"})

    yield session

    session.close()