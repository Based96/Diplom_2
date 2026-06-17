import allure
from helpers.api_client import ApiClient
from helpers.data_generator import generate_unique_user_data


class TestUpdateUser:

    @allure.title("Изменение данных авторизованного пользователя")
    @allure.description("Проверка успешного изменения email, password и name")
    def test_update_user_with_auth_success(self, created_user, unique_user_data):
        access_token = created_user["access_token"]
        new_data = generate_unique_user_data()

        # Меняем все поля
        response = ApiClient.update_user(
            access_token,
            email=new_data["email"],
            password=new_data["password"],
            name=new_data["name"])

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"]["email"] == new_data["email"]
        assert response.json()["user"]["name"] == new_data["name"]

        # Проверяем, что можно войти с новыми данными
        login_response = ApiClient.login_user(new_data["email"], new_data["password"])
        assert login_response.status_code == 200

        # Чистим: удаляем пользователя с новыми данными
        new_token = login_response.json().get("accessToken", "")
        if new_token:
            ApiClient.delete_user(new_token)

    @allure.title("Изменение данных без авторизации")
    @allure.description("Проверка ошибки при попытке изменить данные без токена")
    def test_update_user_without_auth_returns_error(self, unique_user_data):
        response = ApiClient.update_user(
            access_token="",
            email=unique_user_data["email"],
            name=unique_user_data["name"])

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "You should be authorised"

    @allure.title("Изменение одного поля авторизованного пользователя")
    @allure.description("Проверка, что можно изменить только имя, не трогая email и пароль")
    def test_update_single_field_with_auth_success(self, created_user):
        access_token = created_user["access_token"]
        new_name = f"Updated_{generate_unique_user_data()['name']}"

        response = ApiClient.update_user(
            access_token,
            name=new_name)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"]["name"] == new_name