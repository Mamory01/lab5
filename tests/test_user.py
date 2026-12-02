from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

users = [
    {'id': 1, 'name': 'Ivan Ivanov', 'email': 'i.i.ivanov@mail.com'},
    {'id': 2, 'name': 'Petr Petrov', 'email': 'p.p.petrov@mail.com'},
]

def test_get_existed_user():
    response = client.get("/api/v1/user", params={'email': users[0]['email']})
    assert response.status_code == 200
    assert response.json() == users[0]

def test_get_unexisted_user():
    response = client.get("/api/v1/user", params={'email': 'unexisted@mail.com'})
    assert response.status_code == 404
    assert response.json() == {'detail': 'User not found'}

def test_create_user_with_valid_email():
    new_user = {'name': 'Daniil Anisimov', 'email': 'd.anisimov@example.org'}
    response = client.post("/api/v1/user", json=new_user)
    assert response.status_code == 201
    assert response.json() == 3

def test_create_user_with_invalid_email():
    existing_user = {'name': 'Duplicate User', 'email': users[0]['email']}
    response = client.post("/api/v1/user", json=existing_user)
    assert response.status_code == 409
    assert response.json() == {'detail': 'User with this email already exists'}

def test_delete_user():
    email_to_delete = 'd.anisimov@example.org'
    response = client.delete("/api/v1/user", params={'email': email_to_delete})
    assert response.status_code == 204
    get_response = client.get("/api/v1/user", params={'email': email_to_delete})
    assert get_response.status_code == 404
