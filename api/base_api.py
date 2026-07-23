import requests

class BaseAPI:
    
    BASE_URL = "https://reqres.in/api"
    
    HEADERS = {"x-api-key" : "free_user_3GqlL31FGgfMDEcAepdeIfq5eBG"}
    
    def get(self, endpoint):
         return requests.get(
             f"{self.BASE_URL}{endpoint}",
             headers=self.HEADERS
             )

    def post(self, endpoint, payload):
        return requests.post(
            f"{self.BASE_URL}{endpoint}",
            json= payload,
            headers=self.HEADERS
        )        
    def put (self,endpoint, payload):
        return requests.put(
            f"{self.BASE_URL}{endpoint}",
            json=payload,
            headers=self.HEADERS
        )
    def delete(self,endpoint):
        return requests.delete(
            f"{self.BASE_URL}{endpoint}",
            headers=self.HEADERS
        )
        
    