from faker import Faker
from practice_stage_3.posts_framework.models.post_schema import PostSchema



def test_create_and_archive_post(api_client, db_client):
    fake = Faker("ru_RU")
    body = fake.text()
    title = fake.text()
    payload = {"userId": 1, "title": title, "body": body}
    response = api_client.create_post(payload)
    assert response.status_code == 201
    post = PostSchema(**response.json())

    db_client.save_post(post.userId,post.title,post.body)
    rows = db_client.get_post_by_title(title)
    assert rows is not None 
    assert payload["userId"] == rows[0] and payload["title"] == rows[1] and payload["body"] == rows[2]
