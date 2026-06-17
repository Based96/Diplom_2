import allure
from helpers.api_client import ApiClient

class TestLoginUser:

    @allure.title("Логин под существующим пользователем")
    @allure.description("Проверка успешного входа зарегистрированного пользователя")
    def test_login_existing_user_success(self, created_user):
        user_data = created_user["user_data"]

        response = ApiClient.login_user(
            user_data["email"],
            user_data["password"])

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"]["email"] == user_data["email"]
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @allure.title("Логин с неверным логином и паролем")
    @allure.description("Проверка ошибки при входе с некорректными данными")
    def test_login_with_invalid_credentials_returns_error(self):
        response = ApiClient.login_user(
            "nonexistent@example.com",
            "wrong_password")

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "email or password are incorrect"