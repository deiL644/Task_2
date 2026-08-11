import allure
import pytest

from data import REQUIRED_FIELDS_MESSAGE, USER_ALREADY_EXISTS_MESSAGE
from helpers import generate_user_data


@pytest.mark.api
@allure.feature("Users")
class TestCreateUser:
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self, client, users_to_delete):
        user_data = generate_user_data()
        response = client.create_user(user_data)
        body = response.json()
        users_to_delete.append(body["accessToken"])

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"]["email"] == user_data["email"]
        assert body["user"]["name"] == user_data["name"]
        assert body["accessToken"].startswith("Bearer ")
        assert body["refreshToken"]

    @allure.title("Нельзя создать пользователя, который уже зарегистрирован")
    def test_create_existing_user_returns_error(self, client, registered_user):
        payload = {
            "email": registered_user["email"],
            "password": registered_user["password"],
            "name": registered_user["name"],
        }

        response = client.create_user(payload)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] is False
        assert body["message"] == USER_ALREADY_EXISTS_MESSAGE

    @allure.title("Нельзя создать пользователя без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field_returns_error(
        self, client, missing_field
    ):
        user_data = generate_user_data()
        payload = user_data.copy()
        payload.pop(missing_field)

        response = client.create_user(payload)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] is False
        assert body["message"] == REQUIRED_FIELDS_MESSAGE
