import pytest
from api_framework.clients.jsonplaceholder_client import JsonPlaceholderClient


@pytest.fixture
def base_url():
    return "https://" + "jsonplaceholder." + "typicode.com"

@pytest.fixture
def client_api(base_url):
    return JsonPlaceholderClient(base_url)
