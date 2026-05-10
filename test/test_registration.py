import allure

from api.client import register_user
from helpers import generate_random_user_credentials


class TestRegistration:
    @allure.title("Проверка регистрации нового пользователя")
    def test_register_new_user(self, session):
        user = generate_random_user_credentials()
        resp = register_user(
            session,
            user["email"],
            user["password"],
            user["name"],
        )
        assert resp.status_code == 201
        assert resp.json()['user']['email'] == user['email']

    @allure.title("Проверка невозможности регистрации с дублирующимся email")
    def test_signup_existent_user(self, session, registered_user):
        resp = register_user(
            session,
            registered_user["email"],
            registered_user["password"],
            registered_user["name"],
        )
        assert resp.status_code == 400
