from api_framework.models.schemas import UserSchema
from faker import Faker

def test_get_user_clean(client_api):
    user = client_api.get_user(1)
    assert user.status_code == 200
    data = user.json()
    UserSchema(**data)


def test_create_post_clean(client_api):
    fake = Faker('ru_RU')
    text = fake.text()
    title = fake.sentence()
    pyload = {"title": title,"body": text, "userId": 1}
    response = client_api.create_post(pyload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == pyload["title"]
