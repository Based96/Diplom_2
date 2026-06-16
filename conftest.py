import pytest
from helpers.api_client import ApiClient
from helpers.data_generator import generate_unique_user_data


@pytest.fixture
def unique_user_data():
    #Генерирует уникальные данные пользователя.
    return generate_unique_user_data()


@pytest.fixture
def created_user(unique_user_data):
    response = ApiClient.create_user(
        unique_user_data["email"],
        unique_user_data["password"],
        unique_user_data["name"])
    # Получаем access_token через логин
    login_response = ApiClient.login_user(
        unique_user_data["email"],
        unique_user_data["password"])
    access_token = login_response.json().get("accessToken", "")

    yield {
        "user_data": unique_user_data,
        "create_response": response,
        "access_token": access_token}

    # Удаляем пользователя после теста
    if access_token:
        ApiClient.delete_user(access_token)

@pytest.fixture
def auth_token(created_user):
    #Возвращает токен авторизованного пользователя.
    return created_user["access_token"]


@pytest.fixture
def ingredient_hashes():
    #Получает список хешей ингредиентов для создания заказа.
    response = ApiClient.get_ingredients()
    ingredients = response.json().get("data", [])
    return [ing["_id"] for ing in ingredients[:2]]  # берём первые два