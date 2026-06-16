import allure
from helpers.api_client import ApiClient


class TestGetUserOrders:

    @allure.title("Получение заказов авторизованного пользователя")
    @allure.description("Проверка получения списка заказов авторизованным пользователем")
    def test_get_orders_with_auth_success(self, auth_token, ingredient_hashes):
        # Сначала создаём заказ, чтобы было что получать
        ApiClient.create_order(auth_token, ingredient_hashes)

        response = ApiClient.get_user_orders(auth_token)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert isinstance(response.json()["orders"], list)
        assert len(response.json()["orders"]) > 0
        assert response.json()["total"] > 0
        assert response.json()["totalToday"] > 0

    @allure.title("Получение заказов неавторизованного пользователя")
    @allure.description("Проверка ошибки при запросе заказов без авторизации")
    def test_get_orders_without_auth_returns_error(self):
        response = ApiClient.get_user_orders("")

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "You should be authorised"