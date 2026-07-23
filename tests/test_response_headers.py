from api.users_api import UsersAPI

def test_response_headers():
    api = UsersAPI()
    response = api.get_users()
    
    assert response.status_code == 200 
    assert "application/json" in response.headers["Content-Type"]
    print(response.headers)
    