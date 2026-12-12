import requests

class JsonPlaceholderClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    def get_user(self, user_id: int):
        response = requests.get(f"{self.base_url}/users/{user_id}",timeout=10)
        return response
    
    def create_post(self, payload: dict):
        response = requests.post(f"{self.base_url}/posts",json=payload,timeout=10)
        return response

