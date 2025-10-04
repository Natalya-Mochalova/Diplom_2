import json
import allure
import requests
from data import ApiEndpoints, ErrorMessages


class TestUserLogin:

    @allure.title("Успешный вход c корректными логином и паролем")
    def test_login_success(self, register_user):
        user_data, _ = register_user
        login_data = {"email": user_data["email"], "password": user_data["password"]}
        response = requests.post(ApiEndpoints.login,
                               headers={"Content-type": "application/json"},
                               data=json.dumps(login_data))
        assert response.status_code == 200 and response.json()["success"] == True

    @allure.title("Ошибка при входе с неверным email")
    def test_login_incorrect_email_error(self):
        login_data = {"email": "wrong@yandex.ru", "password": "password123"}
        response = requests.post(ApiEndpoints.login,
                               headers={"Content-type": "application/json"},
                               data=json.dumps(login_data))
        assert response.status_code == 401 and response.json()["message"] == ErrorMessages.error_401_incorrect

    @allure.title("Ошибка при входе с неверным паролем")
    def test_login_incorrect_password_error(self, register_user):
        user_data, _ = register_user
        login_data = {"email": user_data["email"], "password": "wrongpassword"}
        response = requests.post(ApiEndpoints.login,
                               headers={"Content-type": "application/json"},
                               data=json.dumps(login_data))
        assert response.status_code == 401 and response.json()["message"] == ErrorMessages.error_401_incorrect
