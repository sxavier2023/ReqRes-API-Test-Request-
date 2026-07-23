from api.users_api import UsersAPI

def test_response_users():
    
    api = UsersAPI()
    
    response = api.get_users()
    
    assert response.elapsed.total_seconds() < 2
    print (response.elapsed.total_seconds())

def test_response_for_single_user():
    
    api = UsersAPI()
    
    response = api.get_single_user(4)
    assert response.elapsed.total_seconds() < 2
    print (response.elapsed.total_seconds())

def test_response_for_create_user():
    
    api = UsersAPI()
    
    payload = {
        "name": "Siddharth",
        "job": "QA Engineer"
    }

    response = api.create_user(payload)
    print (response.elapsed.total_seconds())

    assert response.elapsed.total_seconds() < 2

    
