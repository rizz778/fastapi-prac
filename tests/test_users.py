from fastapi.testclient import TestClient
from main import app
# run using pytest -v
client=TestClient(app) # create test client

def test_read_users():
    response=client.get("/users/") #sends simulated HTTP REQUEST TO OUR APPLICATION

    assert response.status_code==200 #check response
    assert isinstance(response.json(),list) # check if its a valid json response

def test_create_user():
    response = client.post(
        "/users/",
        json={
            "name": "Rahul",
            "email": "rahul@example.com",
            "age": 24,
            "password": "password123"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Rahul"
    assert data["email"] == "rahul@example.com"
    assert "password" not in data
    assert "hashed_password" not in data


def test_user_not_found():
    response = client.get("/users/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"