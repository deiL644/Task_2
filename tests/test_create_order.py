import allure
import pytest

from data import (
    INCORRECT_INGREDIENTS_MESSAGE,
    INGREDIENTS_REQUIRED_MESSAGE,
    INVALID_INGREDIENT_HASH,
)


@pytest.mark.api
@allure.feature("Orders")
class TestCreateOrder:
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_authorization_success(
        self, client, registered_user, ingredient_ids
    ):
        response = client.create_order(
            {"ingredients": ingredient_ids},
            token=registered_user["access_token"],
        )
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["order"]["number"] > 0
        assert body["name"]

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_authorization_success(self, client, ingredient_ids):
        response = client.create_order({"ingredients": ingredient_ids})
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["order"]["number"] > 0
        assert body["name"]

    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients_success(self, client, ingredient_ids):
        response = client.create_order({"ingredients": ingredient_ids})
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["order"]["number"] > 0

    @allure.title("Нельзя создать заказ без ингредиентов")
    def test_create_order_without_ingredients_returns_error(self, client):
        response = client.create_order({"ingredients": []})
        body = response.json()

        assert response.status_code == 400
        assert body["success"] is False
        assert body["message"] == INGREDIENTS_REQUIRED_MESSAGE

    @allure.title("Нельзя создать заказ с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash_returns_error(self, client):
        response = client.create_order({"ingredients": [INVALID_INGREDIENT_HASH]})
        body = response.json()

        assert response.status_code == 400
        assert body["success"] is False
        assert body["message"] == INCORRECT_INGREDIENTS_MESSAGE
