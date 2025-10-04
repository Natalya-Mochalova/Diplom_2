class ApiEndpoints:
    base_url = 'https://stellarburgers.nomoreparties.site'
    login = f'{base_url}/api/auth/login'
    user = f'{base_url}/api/auth/user'
    register = f'{base_url}/api/auth/register'
    ingredients = f'{base_url}/api/ingredients'
    orders = f'{base_url}/api/orders'


class ErrorMessages:
    error_403_user_already_exists = 'User already exists'
    error_403_fields_required = 'Email, password and name are required fields'
    error_401_incorrect = 'email or password are incorrect'
    error_401_not_authorized = 'You should be authorised'
    error_400_no_ingredient = 'Ingredient ids must be provided'
    incorrect_hash = 'test-hash-123'