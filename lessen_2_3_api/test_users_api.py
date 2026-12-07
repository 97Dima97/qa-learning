import pytest, requests
import os
from dotenv import load_dotenv


@pytest.fixture
def base_url():
    return "https://" + "jsonplaceholder." + "typicode.com"


def test_get_user(base_url):
     get_users = base_url + '/users/1'
     response = requests.get(get_users)
     assert response.status_code == 200
     data = response.json()
     assert data['id'] == 1
     assert "@" in data['email']

def test_incorrect_users(base_url):
     incorrect_quantity  = base_url + '/users/9999'
     response = requests.get(incorrect_quantity )
     assert response.status_code == 404

def test_all_users(base_url):
     all_users = base_url + '/users'
     response = requests.get(all_users)
     assert response.status_code == 200
     data = response.json()
     assert isinstance(data, list)
     assert len(data) == 10
     
    


