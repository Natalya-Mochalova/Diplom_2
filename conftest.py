import json
import random
import pytest
import requests
from data import ApiEndpoints
from helpers import DataUser


@pytest.fixture
def create_user_data():
    user_data = DataUser.create_user_data()
    return user_data


@pytest.fixture
def register_user():
    user_data = DataUser.create_user_data()
    
    response = requests.post(ApiEndpoints.register,
                           headers={"Content-type": "application/json"},
                           data=json.dumps(user_data))
    
    token = response.json()["accessToken"]

    yield user_data, token

    requests.delete(ApiEndpoints.user, headers={"Authorization": token})


@pytest.fixture
def get_ingredients():
    response = requests.get(ApiEndpoints.ingredients)
    ingredients_data = response.json()["data"]
    return [item["_id"] for item in ingredients_data]


@pytest.fixture
def select_ingredients(get_ingredients):
    ingredients = get_ingredients
    selected = []
    selected.append(random.choice(ingredients))
    selected.append(random.choice(ingredients))
    selected.append(random.choice(ingredients))
    return selected


@pytest.fixture
def user_with_order(register_user, select_ingredients):
    user_data, token = register_user
    
    order_data = {"ingredients": select_ingredients}
    requests.post(ApiEndpoints.orders,
                 headers={
                     "Content-type": "application/json",
                     "Authorization": token
                 },
                 data=json.dumps(order_data))

    return token