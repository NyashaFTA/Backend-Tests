from api_tests.models import UserResponse
import requests

BASE_URL = "http://127.0.0.1:8000/api/v1"

def test_get_user():
    response = requests.get(f"{BASE_URL}/users/2")
    json_data = response.json()

    user = UserResponse(**json_data)

    assert user.id == 2
    assert user.name == "Nicole"
    assert user.email == "dawngomez@example.com"
    assert user.is_active is True

#def test_get_user_list():

#def test_post_user():

#def test_update_user():

#def test_delete_user():