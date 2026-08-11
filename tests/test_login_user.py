import allure
import pytest

from data import INCORRECT_LOGIN_MESSAGE, INVALID_USER_EMAIL, INVALID_USER_PASSWORD


@pytest.mark.api
@allure.feature("Users")
class TestLoginUser:
    @allure.title("Логин существующего пользователя")
    def test_login_existing_user_success(self, client, registered_user):
        payload = {
            "email": registered_user["email"],
            "password": registered_user["password"],
        }

        response = client.login_user(payload)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"]["email"] == registered_user["email"]
        assert body["user"]["name"] == registered_user["name"]
        assert body["accessToken"].startswith("Bearer ")
        assert body["refreshToken"]

    @allure.title("Логин с неверным логином и паролем")
    def test_login_with_invalid_credentials_returns_error(self, client):
        payload = {"email": INVALID_USER_EMAIL, "password": INVALID_USER_PASSWORD}

        response = client.login_user(payload)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] is False
        assert body["message"] == INCORRECT_LOGIN_MESSAGE
