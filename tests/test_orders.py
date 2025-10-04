import json
import allure
import requests
from data import ApiEndpoints, ErrorMessages


class TestOrders:

    @allure.title("Создание заказа с корректными ингридиентами с авторизацией")
    def test_create_order_with_auth__success(self, register_user, select_ingredients):
        user_data, token = register_user
        response = requests.post(ApiEndpoints.orders,
                               headers={
                                   "Content-type": "application/json",
                                   "Authorization": token
                               },
                               data=json.dumps({"ingredients": select_ingredients}))
        assert response.status_code == 200 and response.json()["success"] == True

    @allure.title("Создание заказа с корректными ингридиентами без авторизации")
    def test_create_order_no_auth_success(self, select_ingredients):
        response = requests.post(ApiEndpoints.orders,
                               headers={"Content-type": "application/json"},
                               data=json.dumps({"ingredients": select_ingredients}))
        assert response.status_code == 200 and response.json()["success"] == True

    @allure.title("Ошибка при создании заказа без ингредиентов с авторизацией")
    def test_create_order_no_ingredients_error(self, register_user):
        user_data, token = register_user
        response = requests.post(ApiEndpoints.orders,
                               headers={
                                   "Content-type": "application/json",
                                   "Authorization": token
                               },
                               data=json.dumps({"ingredients": []}))
        assert response.status_code == 400 and response.json()["message"] == ErrorMessages.error_400_no_ingredient

    @allure.title("Ошибка при создании заказа с неверным хешем")
    def test_create_order_invalid_hash_error(self, register_user):
        user_data, token = register_user
        response = requests.post(ApiEndpoints.orders,
                               headers={
                                   "Content-type": "application/json",
                                   "Authorization": token
                               },
                               data=json.dumps({"ingredients": [ErrorMessages.incorrect_hash]}))
        assert response.status_code == 500 and 'Internal Server Error' in response.text

    @allure.title("Получение заказов с авторизацией")
    def test_get_orders_with_auth_success(self, user_with_order):
        response = requests.get(ApiEndpoints.orders,
                              headers={"Authorization": user_with_order})
        assert response.status_code == 200 and response.json()["success"] == True

    @allure.title("Ошибка при получении заказов без авторизации")
    def test_get_orders_no_auth_error(self):
        response = requests.get(ApiEndpoints.orders)
        assert response.status_code == 401 and response.json()["message"] == ErrorMessages.error_401_not_authorized
