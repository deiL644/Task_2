import allure
import pytest

from data import AUTH_REQUIRED_MESSAGE


@pytest.mark.api
@allure.feature("Orders")
class TestGetUserOrders:
    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_user_orders_with_authorization_success(
        self, client, registered_user, ingredient_ids
    ):
        client.create_order(
            {"ingredients": ingredient_ids},
            token=registered_user["access_token"],
        )

        response = client.get_user_orders(token=registered_user["access_token"])
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert isinstance(body["orders"], list)
        assert body["orders"]
        assert body["total"] >= len(body["orders"])
        assert body["totalToday"] >= 0

    @allure.title("Нельзя получить заказы неавторизованного пользователя")
    def test_get_user_orders_without_authorization_returns_error(self, client):
        response = client.get_user_orders()
        body = response.json()

        assert response.status_code == 401
        assert body["success"] is False
        assert body["message"] == AUTH_REQUIRED_MESSAGE
