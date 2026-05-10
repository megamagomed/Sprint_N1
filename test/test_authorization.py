import allure

from api.client import authorized_user, get_token


class TestAuthorization:
    @allure.title("Проверка авторизация пользователя")
    def test_signin(self, session, registered_user):
        resp = authorized_user(
            session,
            registered_user["email"],
            registered_user["password"],
        )
        assert resp.status_code == 201
        assert get_token(resp.json())
