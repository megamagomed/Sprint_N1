import allure

from api.client import update_ad
from helpers import pick_random_category
from test_data.test_data import AD_TITLE_EDITED, AD_DESCRIPTION, CATEGORIES


class TestEditAd:
    @allure.title("Проверка редактирования объявления")
    def test_edit_ad(self, session, auth_token, created_ad_id):
        category = pick_random_category(CATEGORIES)
        resp = update_ad(
            session, auth_token, created_ad_id,
            title=AD_TITLE_EDITED,
            description=AD_DESCRIPTION,
            category=category,
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["name"] == AD_TITLE_EDITED

    @allure.title("Проверка редактирования объявления, созданного не тем пользователем, под токеном которого производится редактирование")
    def test_edit_ad_wrong_user(
        self, session, created_ad_id, another_user_token
    ):
        category = pick_random_category(CATEGORIES)
        resp = update_ad(
            session, another_user_token, created_ad_id,
            title=AD_TITLE_EDITED,
            description=AD_DESCRIPTION,
            category=category,
        )
        assert resp.status_code == 401
