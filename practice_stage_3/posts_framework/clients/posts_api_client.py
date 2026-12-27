import requests

class PostsApiClient():
    def __init__(self, base_url: str):
        self.base_url = base_url

    def create_post(self, payload: dict):
        response = requests.post(f'{self.base_url}/posts',json=payload,timeout=20)
        return response
    


