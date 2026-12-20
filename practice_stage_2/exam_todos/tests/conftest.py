import pytest
from practice_stage_2.exam_todos.clients.todos_client import TodosClient
from faker import Faker

@pytest.fixture
def base_url():
    return "https://" + "jsonplaceholder." + "typicode.com"

@pytest.fixture
def todos_client(base_url):
    return TodosClient(base_url)


@pytest.fixture(scope="session")
def fake():
    return Faker("ru_RU")

    


