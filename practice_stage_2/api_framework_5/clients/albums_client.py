
import requests

class AlbumsClient:
    def __init__(self,base_url):
        self.base_url = base_url

    def get_album(self,album_id: int):
        response = requests.get(f'{self.base_url}/albums/{album_id}',timeout=20) 
        return response

    def create_album(self, payload: dict):
        response = requests.post(f'{self.base_url}/albums',json=payload ,timeout=20)
        return response





