import json
import allure
import pytest
import requests
from data import ApiEndpoints, ErrorMessages
from helpers import DataUser


class TestUserRegistration:

    @allure.title("Регистрация нового уникального пользователя")
    def test_create_user_success(self, create_user_data):
        response = requests.post(ApiEndpoints.register,
                               headers={"Content-type": "application/json"},
                               data=json.dumps(create_user_data))
        assert response.status_code == 200 and response.json()["success"] == True

    @allure.title("Ошибка при регистрации существующего пользователя")
    def test_create_existing_user_error(self, register_user):
        user_data, _ = register_user
        response = requests.post(ApiEndpoints.register,
                               headers={"Content-type": "application/json"},
                               data=json.dumps(user_data))
        assert response.status_code == 403 and response.json()["message"] == ErrorMessages.error_403_user_already_exists and response.json()["success"] == False


    @allure.title("Ошибка статуса при регистрации с отсутствующими или пустыми полями")
    @pytest.mark.parametrize("user_data_generator", [
        DataUser.create_user_no_email,
        DataUser.create_user_no_password,
        DataUser.create_user_no_name,
        DataUser.create_user_empty_email,
        DataUser.create_user_empty_password,
        DataUser.create_user_empty_name
    ])
    def test_create_user_incorrect_data_error(self, user_data_generator):
        user_data = user_data_generator()
        response = requests.post(ApiEndpoints.register,
                               headers={"Content-type": "application/json"},
                               data=json.dumps(user_data))
        assert response.status_code == 403 and response.json()["message"] == ErrorMessages.error_403_fields_required
        