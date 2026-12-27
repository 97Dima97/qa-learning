import requests
from faker import Faker

def test_create_user_and_save_to_db(users_db):
    fake = Faker("ru_RU")
    name = fake.name()
    email = fake.email()
    payload = {"name":name,"email":email,"user_id":1}
    website = "https://jsonplaceholder.typicode.com/users"
    response = requests.post(website,json=payload,timeout=20)
    assert response.status_code == 201
    resp_data = response.json()
    users_db.execute("INSERT INTO users_cache (name, email) VALUES (?,?)", (resp_data["name"], resp_data["email"]))
    users_db.connection.commit()
    users_db.execute("SELECT name, email FROM users_cache WHERE email = ?",(email,))
    rows = users_db.fetchone()
    assert rows is not None
    assert rows[0] == name and rows[1] == email


