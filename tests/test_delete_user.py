from api.users_api import UsersAPI

def test_delete_user():
    api = UsersAPI()
    response = api.delete_user(2)    
    assert response.status_code == 204
