
import pytest
import requests

@pytest.fixture
def base_url():
    return "https://" + "jsonplaceholder." + "typicode.com"

@pytest.fixture
def created_todo_id(base_url):
 get_post_url = base_url + '/todos'
 payload = {"title": 'Random text', "completed": False, "userId": 1}
 respons = requests.post(get_post_url, json=payload,timeout=20)
 assert  respons.status_code == 201
 data = respons.json()
 yield data["id"]
 requests.delete(f"{get_post_url}/{data['id']}",timeout=20)

 
