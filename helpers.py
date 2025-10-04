import random


class DataUser:

    @staticmethod
    def create_email():
        email = f'testuser{random.randint(0, 999)}@ya.ru'
        return email

    @staticmethod
    def create_password():
        password = f'password{random.randint(0, 999)}'
        return password

    @staticmethod
    def create_name():
        name = f'username{random.randint(0, 999)}'
        return name

    @staticmethod
    def create_user_data():
        user_data = {
            "email": DataUser.create_email(),
            "password": DataUser.create_password(),
            "name": DataUser.create_name()
        }
        return user_data

    @staticmethod
    def create_user_no_email():
        user_data = {
            "password": DataUser.create_password(),
            "name": DataUser.create_name()
        }
        return user_data

    @staticmethod
    def create_user_no_password():
        user_data = {
            "email": DataUser.create_email(),
            "name": DataUser.create_name()
        }
        return user_data

    @staticmethod
    def create_user_no_name():
        user_data = {
            "email": DataUser.create_email(),
            "password": DataUser.create_password()
        }
        return user_data

    @staticmethod
    def create_user_empty_email():
        user_data = {
            "email": "",
            "password": DataUser.create_password(),
            "name": DataUser.create_name()
        }
        return user_data

    @staticmethod
    def create_user_empty_password():
        user_data = {
            "email": DataUser.create_email(),
            "password": "",
            "name": DataUser.create_name()
        }
        return user_data

    @staticmethod
    def create_user_empty_name():
        user_data = {
            "email": DataUser.create_email(),
            "password": DataUser.create_password(),
            "name": ""
        }
        return user_data