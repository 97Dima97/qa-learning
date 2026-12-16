import requests
import pytest
from faker import Faker
from pydantic import BaseModel

def test_update_created_todo(base_url, created_todo_id):
    assert isinstance(created_todo_id, int)
    requests_url = base_url + "/todos/1"
    payload = {"id": 1, "title": "New title", "completed": True, "userId": 1}
    respons = requests.put(requests_url,json=payload,timeout=20)
    assert respons.status_code == 200
    data = respons.json()
    assert data["completed"] == True