import pytest
from practice_stage_2.api_framework_5.clients.albums_client  import AlbumsClient




@pytest.fixture
def base_url():
    return "https://" + "jsonplaceholder." + "typicode.com"

@pytest.fixture
def albums_client(base_url):
    return  AlbumsClient(base_url)