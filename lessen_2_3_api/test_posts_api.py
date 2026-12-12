import requests
import pytest


def test_creates_post(base_url):
    requests_post = base_url + '/posts'
    payload = {"title": "заметки", "body": "текст", "userId": 1}
    res_post = requests.post(requests_post, json=payload, timeout=10)
    assert res_post.status_code == 201
    data = res_post.json()
    assert data['title'] == payload['title']
    assert 'id' in data

def test_put_post(base_url):
    put_post = base_url + '/posts/1'
    payload = {"id": 1,"title": "new заметки", "body": "  new текст", "userId": 1}
    res_put = requests.put(put_post, json= payload,timeout=10)
    assert res_put.status_code == 200
    data = res_put.json()
    assert data['title'] == payload["title"]

def test_delete_post(base_url):
    delete_post = base_url + '/posts/1'
    data_delete_post = requests.delete(delete_post,timeout=10)
    assert data_delete_post.status_code == 200


@pytest.fixture
def created_post_id(base_url):
    requests_post = base_url + '/posts'
    payload = {"title": "фиксутра", "body": "работает", "userId": 1}
    res_post = requests.post(requests_post, json=payload, timeout=10)
    data = res_post.json()
    yield data['id']
    delet_post_adres = f"{requests_post}/{data['id']}"
    requests.delete(delet_post_adres, timeout=10)

def test_update_created_post(base_url, created_post_id):
    put_post = base_url + '/posts/1'
    payload = {"title": "фиксутра", "body": "работает", "userId": 1}
    assert isinstance(created_post_id, int)
    res_put = requests.put(put_post,json=payload,timeout=20)
    assert res_put.status_code == 200
    




