import requests

class CommentsApiClient:
    def __init__(self, base_url):
        self.base_url = base_url
    def create_comment(self, payload: dict):
        response = requests.post(f'{self.base_url}/comments',json=payload,timeout=15)
        return response