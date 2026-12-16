from faker import Faker
from practice_stage_2.exam_todos.models.todo_schema import TodoSchema

def test_get_todo(todos_client):
    response = todos_client.get_todo(1)
    assert response.status_code == 200
    data = response.json()
    assert TodoSchema(**data)

def test_create_todo(todos_client):
    fake = Faker("ru_RU")
    title_text = fake.text()
    payload = {"userId": 1, "title": title_text, "completed": False}
    response =  todos_client.create_todo(payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]