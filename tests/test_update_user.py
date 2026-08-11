import allure
import pytest

from data import (
    AUTH_REQUIRED_MESSAGE,
    UPDATED_USER_EMAIL,
    UPDATED_USER_NAME,
    UPDATED_USER_PASSWORD,
)
from helpers import generate_user_data


@pytest.mark.api
@allure.feature("Users")
class TestUpdateUser:
    @allure.title("Авторизованный пользователь может изменить email")
    def test_update_user_email_with_authorization_success(self, client, registered_user):
        new_email = generate_user_data()["email"]

        response = client.update_user(
            {"email": new_email},
            token=registered_user["access_token"],
        )
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"]["email"] == new_email

    @allure.title("Авторизованный пользователь может изменить password")
    def test_update_user_password_with_authorization_success(
        self, client, registered_user
    ):
        response = client.update_user(
            {"password": UPDATED_USER_PASSWORD},
            token=registered_user["access_token"],
        )
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"]["email"] == registered_user["email"]
        assert body["user"]["name"] == registered_user["name"]

    @allure.title("Авторизованный пользователь может изменить name")
    def test_update_user_name_with_authorization_success(self, client, registered_user):
        response = client.update_user(
            {"name": UPDATED_USER_NAME},
            token=registered_user["access_token"],
        )
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"]["name"] == UPDATED_USER_NAME

    @allure.title("Неавторизованный пользователь не может изменить email")
    def test_update_user_email_without_authorization_returns_error(self, client):
        response = client.update_user({"email": UPDATED_USER_EMAIL})
        body = response.json()

        assert response.status_code == 401
        assert body["success"] is False
        assert body["message"] == AUTH_REQUIRED_MESSAGE

    @allure.title("Неавторизованный пользователь не может изменить password")
    def test_update_user_password_without_authorization_returns_error(self, client):
        response = client.update_user({"password": UPDATED_USER_PASSWORD})
        body = response.json()

        assert response.status_code == 401
        assert body["success"] is False
        assert body["message"] == AUTH_REQUIRED_MESSAGE

    @allure.title("Неавторизованный пользователь не может изменить name")
    def test_update_user_name_without_authorization_returns_error(self, client):
        response = client.update_user({"name": UPDATED_USER_NAME})
        body = response.json()

        assert response.status_code == 401
        assert body["success"] is False
        assert body["message"] == AUTH_REQUIRED_MESSAGE
