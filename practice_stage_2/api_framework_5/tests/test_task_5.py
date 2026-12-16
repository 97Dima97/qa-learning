from practice_stage_2.api_framework_5.models.schemas import AlbumSchema
from faker import Faker

def test_get_album_architecture(albums_client):
    response = albums_client.get_album(1)
    assert response.status_code == 200
    data = response.json()
    assert AlbumSchema(**data)    

def test_create_album_architecture(albums_client):
    fake = Faker("ru_RU")
    title = fake.text()
    payload = {"title": title,"userId": 1}
    response = albums_client.create_album(payload)
    assert response.status_code == 201
    data = response.json()
    assert  data["title"] == payload["title"]
    

