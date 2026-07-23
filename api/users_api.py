from api.base_api import BaseAPI
import time

class UsersAPI(BaseAPI):
    
    def get_users(self):
        return self.get('/user?page=2')
    
    def get_single_user(self, user_id):
        return self.get(f"/user/{user_id}")
    
    def create_user(self, payload):
        return self.post ("/user", payload)
    
    def update_user(self,user_id, payload):
        return self.put(f'/users/{user_id}',payload)
    
    def delete_user(self, user_id):
        return self.delete(f"/users/{user_id}")
    