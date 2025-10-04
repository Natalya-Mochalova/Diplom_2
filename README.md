## Структура проекта

### tests/ - Тесты
- test_register.py - Тесты создания пользователя
- test_login.py - Тесты авторизации
- test_user_profile.py - Тесты обновления данных пользователя
- test_orders.py - Тесты создания и получения заказов

### conftest.py - Фикстуры
- create_user_data - генерация данных пользователя
- register_user - регистрация пользователя с автоматической очисткой
- get_ingredients - получение списка ингредиентов
- select_ingredients - выбор случайных ингредиентов
- user_with_order - пользователь с готовым заказом

### data.py - Константы
- ApiEndpoints - URL адреса API endpoints
- ErrorMessages - сообщения об ошибках API

### helpers.py - Генераторы тестовых данных
- DataUser - методы для создания тестовых данных пользователя

### requirements.txt - Зависимости