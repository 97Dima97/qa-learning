import requests
import pytest
from faker import Faker
from pydantic import BaseModel
from models.schemas import comments

def test_check_comment(base_url):
    url_comment = base_url + '/comments/1'
    respons  = requests.get(url_comment,timeout=20)
    assert  respons.status_code ==  200
    data = respons.json()
    comments(**data)

def test_create_comment(base_url):
    post_url = base_url + '/comments'
    fake = Faker("ru_RU")
    name = fake.name()
    email = fake.email()
    text = fake.text()
    pyload = {"name": name, "email": email  , "text": text, "postId": 1}
    respons = requests.post(post_url,json=pyload,timeout=20)
    assert respons.status_code == 201
    data = respons.json()
    assert data["email"] == email
    assert isinstance(data["id"], int)








