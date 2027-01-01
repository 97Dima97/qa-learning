import pytest
from practice_stage_3.comments_exam.clients.comments_api_client import CommentsApiClient
from practice_stage_3.comments_exam.clients.comments_db_client import CommentsDbClient

@pytest.fixture
def base_url():
    return "https://" + "jsonplaceholder." + "typicode.com"

@pytest.fixture
def  api_client(base_url):
    return CommentsApiClient(base_url)

@pytest.fixture
def db_client():
    client = CommentsDbClient("practice_stage_3/comments_archive.db")
    yield client
    client.close()