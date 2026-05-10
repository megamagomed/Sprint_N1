import allure
import requests
from requests_toolbelt.multipart.encoder import MultipartEncoder

from test_data.test_data import (
    AD_CITY,
    AD_CONDITION,
    AD_DESCRIPTION,
    AD_PRICE,
    AD_TITLE,
)
from test_data.endpoints import (
    CREATE_ADS,
    DELETE_ADS,
    DELETE_USER,
    SIGN_IN,
    SIGN_UP,
    UPDATE_ADS,
)


@allure.step("Регистрация пользователя")
def register_user(session, email, password, name):
    url = SIGN_UP
    payload = {"email": email, "password": password, "name": name}
    return session.post(url, json=payload, timeout=15)


@allure.step("Авторизация пользователя")
def authorized_user(session, email, password):
    url = SIGN_IN
    payload = {"email": email, "password": password}
    return session.post(url, json=payload, timeout=15)


@allure.step("Создание объявления")
def create_ad(
    session, token, title, description, category, condition=None, city=None, price=None
):
    url = CREATE_ADS
    condition = condition or AD_CONDITION
    city = city or AD_CITY
    payload = {
        "name": title,
        "description": description,
        "category": category,
        "condition": condition,
        "city": city,
        "price": price if price is not None else AD_PRICE,
    }
    payload_str = {k: str(v) for k, v in payload.items()}
    m = MultipartEncoder(fields=payload_str)
    headers = {"Authorization": f"Bearer {token}", "Content-Type": m.content_type}

    return session.post(url, data=m, headers=headers, timeout=180)


@allure.step("Обновление объявления")
def update_ad(
    session,
    token,
    ad_id,
    title=None,
    description=None,
    category=None,
    condition=None,
    city=None,
    price=None,
):
    url = UPDATE_ADS + f"/{ad_id}"
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "name": title or AD_TITLE,
        "description": description or AD_DESCRIPTION,
        "category": category or "Авто",
        "condition": condition or AD_CONDITION,
        "city": city or AD_CITY,
        "price": price if price is not None else AD_PRICE,
    }
    return session.patch(url, json=payload, headers=headers, timeout=30)


@allure.step("Удаление объявления")
def delete_ad(session, token, ad_id):
    url = DELETE_ADS + f"/{ad_id}"
    headers = {"Authorization": f"Bearer {token}"}
    return session.delete(url, headers=headers, timeout=30)


@allure.step("Получение токена")
def get_token(data):
    return data["token"]["access_token"]


@allure.step("Создать HTTP-сессию")
def create_session():
    session = requests.Session()
    session.verify = False
    session.headers["Content-Type"] = "application/json"
    return session


@allure.step("Удаление пользователя")
def delete_user(session, token):
    url = DELETE_USER
    headers = {"Authorization": f"Bearer {token}"}
    return session.delete(url, headers=headers, timeout=15)
