from faker import Faker
from pydantic import BaseModel
import requests

fake = Faker("ru_RU")

class UserSchema(BaseModel):
    id: int
    email: str 
    name: str
    username: str

def test_user_contract(base_url):
    get_request = base_url + '/users/1'
    respons = requests.get(get_request,timeout=10)
    assert respons.status_code == 200
    data = respons.json()
    UserSchema(**data)

def test_create_post_with_faker(base_url):
    post_request_adres = base_url + '/posts'
    text = fake.text()
    title = fake.sentence()
    payload = {"title": title,"body": text, "userId": 1}
    response = requests.post(post_request_adres,json=payload,timeout=10)
    assert response.status_code == 201
    data = response.json()
    assert data['title'] == title






