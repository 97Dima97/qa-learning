
from faker import Faker
from practice_stage_3.comments_exam.models.comment_schema import CommentSchema
def test_create_and_save_comment(api_client, db_client):
    faker = Faker("ru_RU")
    name = faker.name()
    email = faker.email()
    body = faker.text()
    payload = {"postId": 1, "name": name, "email": email, "body": body}
    response = api_client.create_comment(payload)
    assert response.status_code == 201
    post = CommentSchema(**response.json())
    db_client.save_comment(post.postId, post.name, post.email, post.body)
    rows = db_client.get_comment_by_email(email)
    assert rows is not None
    assert rows[0] == payload["postId"]
    assert rows[1] == payload["name"]
    assert rows[2] == payload["email"]
    assert rows[3] == payload["body"]

