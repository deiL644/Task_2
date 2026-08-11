import allure
import requests

from data import BASE_URL


class StellarBurgersClient:
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url

    @allure.step("Prepare request headers")
    def _headers(self, token=None):
        headers = {"Content-Type": "application/json"}
        if token:
            headers["Authorization"] = token
        return headers

    @allure.step("Create user")
    def create_user(self, payload):
        return requests.post(
            f"{self.base_url}/api/auth/register",
            json=payload,
            headers=self._headers(),
        )

    @allure.step("Login user")
    def login_user(self, payload):
        return requests.post(
            f"{self.base_url}/api/auth/login",
            json=payload,
            headers=self._headers(),
        )

    @allure.step("Update user")
    def update_user(self, payload, token=None):
        return requests.patch(
            f"{self.base_url}/api/auth/user",
            json=payload,
            headers=self._headers(token),
        )

    @allure.step("Delete user")
    def delete_user(self, token):
        return requests.delete(
            f"{self.base_url}/api/auth/user",
            headers=self._headers(token),
        )

    @allure.step("Get ingredients")
    def get_ingredients(self):
        return requests.get(f"{self.base_url}/api/ingredients")

    @allure.step("Create order")
    def create_order(self, payload, token=None):
        return requests.post(
            f"{self.base_url}/api/orders",
            json=payload,
            headers=self._headers(token),
        )

    @allure.step("Get user orders")
    def get_user_orders(self, token=None):
        return requests.get(
            f"{self.base_url}/api/orders",
            headers=self._headers(token),
        )
