import json
import allure
import pytest
import requests
from data import ApiEndpoints, ErrorMessages
from helpers import DataUser


class TestUserProfile:

    @allure.title("Изменение данных пользователя с авторизацией")
    @pytest.mark.parametrize("field, value_generator, expected_field", [
        ("email", DataUser.create_email, "email"),
        ("name", DataUser.create_name, "name")
    ])
    def test_update_user_data_success(self, register_user, field, value_generator, expected_field):
        user_data, token = register_user
        new_value = value_generator()
        update_data = {field: new_value}
        
        response = requests.patch(ApiEndpoints.user,
                                headers={
                                    "Content-type": "application/json",
                                    "Authorization": token
                                },
                                data=json.dumps(update_data))
        assert response.status_code == 200 and response.json()["user"][expected_field] == new_value

    @allure.title("Изменение пароля пользователя с авторизацией")
    def test_update_user_password_success(self, register_user):
        user_data, token = register_user
        new_password = DataUser.create_password()
        update_data = {"password": new_password}
        
        response = requests.patch(ApiEndpoints.user,
                                headers={
                                    "Content-type": "application/json",
                                    "Authorization": token
                                },
                                data=json.dumps(update_data))
        assert response.status_code == 200 and response.json()["success"] == True

    @allure.title("Ошибка при изменении данных без авторизации")
    def test_update_without_auth_error(self):
        update_data = {"name": "New Name"}
        response = requests.patch(ApiEndpoints.user,
                                headers={"Content-type": "application/json"},
                                data=json.dumps(update_data))
        assert response.status_code == 401 and response.json()["message"] == ErrorMessages.error_401_not_authorized
