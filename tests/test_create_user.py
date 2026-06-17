import allure
from helpers.api_client import ApiClient

class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    @allure.description("Проверка успешного создания нового пользователя с уникальными данными")
    def test_create_unique_user_success(self, created_user):
        response = created_user["create_response"]
        user_data = created_user["user_data"]

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"]["email"] == user_data["email"]
        assert response.json()["user"]["name"] == user_data["name"]
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @allure.title("Создание уже зарегистрированного пользователя")
    @allure.description("Проверка ошибки при попытке создать пользователя с существующим email")
    def test_create_existing_user_returns_error(self, created_user):
        user_data = created_user["user_data"]

        # Пытаемся создать пользователя с теми же данными
        response = ApiClient.create_user(
            user_data["email"],
            user_data["password"],
            user_data["name"])

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == "User already exists"

    @allure.title("Создание пользователя без обязательного поля")
    @allure.description("Проверка ошибки при создании пользователя без заполнения email")
    def test_create_user_without_required_field_returns_error(self, unique_user_data):
        response = ApiClient.create_user(
            "",  # пустой email
            unique_user_data["password"],
            unique_user_data["name"])

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == "Email, password and name are required fields"