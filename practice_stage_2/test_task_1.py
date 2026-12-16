import requests
import pytest

def test_get_problem_five(base_url):
    endpoint_five = base_url + '/todos/5'
    respons = requests.get(endpoint_five,timeout=10)
    assert respons.status_code == 200
    data = respons.json()
    assert data["id"] == 5
    assert data["userId"] == 1
    assert "completed" in data and isinstance(data["completed"], bool)

def test_get_master_list_problem(base_url):
    endpoint_master = base_url + "/todos"
    respons = requests.get(endpoint_master,timeout=10)
    assert respons.status_code == 200
    data = respons.json()
    assert isinstance(data, list)
    assert  len(data) == 200

