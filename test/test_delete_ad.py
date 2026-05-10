import allure

from api.client import delete_ad


class TestDeleteAd:
    @allure.title("Проверка удаления объявления")
    def test_delete_ad(self, session, auth_token, created_ad_id):
        resp = delete_ad(session, auth_token, created_ad_id)
        assert resp.status_code == 200
