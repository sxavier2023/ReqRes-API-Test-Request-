from api.users_api import UsersAPI

def test_create_new_user():

    api = UsersAPI()

    payload = {
        "name": "Siddharth",
        "job": "QA Engineer"
    }

    response = api.create_user(payload)

    assert response.status_code == 201
    assert response.json()["name"] == "Siddharth"
    assert response.json()["job"] == "QA Engineer"