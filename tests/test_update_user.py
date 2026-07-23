from api.users_api import UsersAPI

def test_update_user():
    
    api = UsersAPI()
    
    payload = {
        "name" : "SiddharTh",
        "job"  : "Senior QA Engineer"
    }
    
    response = api.update_user (2, payload)
    assert response.status_code == 200
    assert response.json()["name"] == "SiddharTh"
    assert response.json()["job"] == "Senior QA Engineer"
    
    
    