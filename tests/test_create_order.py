import allure
from helpers.api_client import ApiClient


class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    @allure.description("Проверка успешного создания заказа авторизованным пользователем")
    def test_create_order_with_auth_and_ingredients_success(self, auth_token, ingredient_hashes):
        response = ApiClient.create_order(auth_token, ingredient_hashes)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["order"]["owner"] is not None
        returned_ingredient_ids = [
            ing["_id"] for ing in response.json()["order"]["ingredients"]]

        assert returned_ingredient_ids == ingredient_hashes

    @allure.title("Создание заказа без авторизации")
    @allure.description("Проверка ошибки при создании заказа неавторизованным пользователем")
    def test_create_order_without_auth_success(self, ingredient_hashes):
        response = ApiClient.create_order("", ingredient_hashes)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()
        assert "number" in response.json()["order"]
        assert "owner" not in response.json()["order"]

    @allure.title("Создание заказа без ингредиентов")
    @allure.description("Проверка ошибки при создании заказа с пустым списком ингредиентов")
    def test_create_order_without_ingredients_returns_error(self, auth_token):
        response = ApiClient.create_order(auth_token, [])

        assert response.status_code == 400
        assert response.json()["success"] is False
        assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    @allure.description("Проверка ошибки при передаче некорректного хеша ингредиента")
    def test_create_order_with_invalid_ingredient_hash_returns_error(self, auth_token):
        invalid_hashes = ["invalid_hash_12345"]

        response = ApiClient.create_order(auth_token, invalid_hashes)

        assert response.status_code == 500
        assert "Internal Server Error" in response.text