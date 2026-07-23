from api.users_api import UsersAPI

def test_user_api():
    
    api = UsersAPI()
    
    response = api.get_users()
    body = response.json()
   

def test_get_single_user():
    api = UsersAPI()
    
    response = api.get_single_user(2)
    
    assert response.json()['data']['id'] == 2

def test_get_user_not_found():
    api = UsersAPI()
    
    response = api.get_single_user(23)
    
    assert response.status_code == 404

        
    