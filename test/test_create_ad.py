import allure

from api.client import create_ad
from helpers import (
    generate_random_price,
    pick_random_category,
    pick_random_city,
    pick_random_condition,
)
from test_data.test_data import AD_TITLE, AD_DESCRIPTION, CATEGORIES, CITIES, CONDITIONS


class TestCreateAd:
    @allure.title("Проверка создания обьявления")
    def test_create_ad(self, session, auth_token):
        category = pick_random_category(CATEGORIES)
        city = pick_random_city(CITIES)
        condition = pick_random_condition(CONDITIONS)
        price = generate_random_price()
        resp = create_ad(
            session, auth_token, AD_TITLE, AD_DESCRIPTION, category, condition, city, price
        )
        assert resp.status_code == 201
        data = resp.json()
        assert data["id"]
        assert data["name"] == AD_TITLE
        assert data["description"] == AD_DESCRIPTION
