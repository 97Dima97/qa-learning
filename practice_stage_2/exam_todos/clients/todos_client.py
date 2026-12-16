import requests

class TodosClient:
    def __init__(self,base_url):
        self.base_url = base_url

    def get_todo(self, todo_id: int):
        response = requests.get(f"{self.base_url}/todos/{todo_id}",timeout=20)
        return response
    def create_todo(self, payload: dict):
        response = requests.post(f"{self.base_url}/todos",json=payload,timeout=20)
        return response