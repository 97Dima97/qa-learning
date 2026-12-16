import pytest
from practice_stage_2.exam_todos.clients.todos_client import TodosClient

@pytest.fixture
def base_url():
    return "https://" + "jsonplaceholder." + "typicode.com"

@pytest.fixture
def todos_client(base_url):
    return TodosClient(base_url)

    


