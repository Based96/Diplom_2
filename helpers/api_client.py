import requests

BASE_URL = "https://qa-stellarburgers.education-services.ru"

class ApiClient:
    @staticmethod
    def create_user(email, password, name):
        #Создание пользователя. POST /api/auth/register
        url = f"{BASE_URL}/api/auth/register"
        payload = {"email": email, "password": password, "name": name}
        return requests.post(url, json=payload)

    @staticmethod
    def login_user(email, password):
        #Логин пользователя. POST /api/auth/login
        url = f"{BASE_URL}/api/auth/login"
        payload = {"email": email, "password": password}
        return requests.post(url, json=payload)

    @staticmethod
    def update_user(access_token, email=None, password=None, name=None):
        #Изменение данных пользователя. PATCH /api/auth/user
        url = f"{BASE_URL}/api/auth/user"
        headers = {"Authorization": access_token}
        payload = {}
        if email is not None:
            payload["email"] = email
        if password is not None:
            payload["password"] = password
        if name is not None:
            payload["name"] = name
        return requests.patch(url, json=payload, headers=headers)

    @staticmethod
    def get_ingredients():
        #Получение списка ингредиентов. GET /api/ingredients
        url = f"{BASE_URL}/api/ingredients"
        return requests.get(url)

    @staticmethod
    def create_order(access_token, ingredients):
        #Создание заказа. POST /api/orders
        url = f"{BASE_URL}/api/orders"
        headers = {"Authorization": access_token} if access_token else {}
        payload = {"ingredients": ingredients}
        return requests.post(url, json=payload, headers=headers)

    @staticmethod
    def get_user_orders(access_token):
        #Получение заказов пользователя. GET /api/orders
        url = f"{BASE_URL}/api/orders"
        headers = {"Authorization": access_token}
        return requests.get(url, headers=headers)

    @staticmethod
    def delete_user(access_token):
        #Удаление пользователя. DELETE /api/auth/user
        url = f"{BASE_URL}/api/auth/user"
        headers = {"Authorization": access_token}
        return requests.delete(url, headers=headers)