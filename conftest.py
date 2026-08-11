import pytest

from clients import StellarBurgersClient
from helpers import generate_user_data


@pytest.fixture
def client():
    return StellarBurgersClient()


@pytest.fixture
def users_to_delete(client):
    tokens = []
    yield tokens
    for token in tokens:
        client.delete_user(token)


@pytest.fixture
def registered_user(client):
    user_data = generate_user_data()
    response = client.create_user(user_data)
    body = response.json()
    token = body["accessToken"]

    yield {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "access_token": token,
    }

    client.delete_user(token)


@pytest.fixture
def ingredient_ids(client):
    response = client.get_ingredients()
    body = response.json()
    return [ingredient["_id"] for ingredient in body["data"][:2]]
