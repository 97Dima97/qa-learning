import pytest
from practice_stage_3.posts_framework.clients.posts_api_client import PostsApiClient
from practice_stage_3.posts_framework.clients.posts_db_client import PostsDbClient


@pytest.fixture
def base_url():
    return "https://" + "jsonplaceholder." + "typicode.com"

@pytest.fixture
def api_client():
    return PostsApiClient("https://jsonplaceholder.typicode.com")

@pytest.fixture
def db_client():
   client =  PostsDbClient("practice_stage_3/posts_archive.db")
   yield client
   client.close()
