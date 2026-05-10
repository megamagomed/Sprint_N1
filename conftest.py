import pytest

from api.client import create_session, register_user, authorized_user, create_ad, delete_user, get_token
from test_data.test_data import (
    AD_TITLE,
    AD_DESCRIPTION,
    CATEGORIES,
    CITIES,
    CONDITIONS,
)
from helpers import (
    generate_random_price,
    generate_random_user_credentials,
    pick_random_category,
    pick_random_city,
    pick_random_condition,
)




def register_new_user(session):
    user = generate_random_user_credentials()
    register_user(
        session,
        user["email"],
        user["password"],
        user["name"],
    )
    yield user
    login_resp = authorized_user(session, user["email"], user["password"])
    token = get_token(login_resp.json())
    delete_user(session, token)


@pytest.fixture
def registered_user(session):
    yield from register_new_user(session)


def get_user_token(session, user):
    resp = authorized_user(
        session,
        user["email"],
        user["password"],
    )
    return get_token(resp.json())


@pytest.fixture
def session():
    return create_session()

@pytest.fixture
def auth_token(session, registered_user):
    return get_user_token(session, registered_user)


@pytest.fixture
def created_ad_id(session, auth_token):
    category = pick_random_category(CATEGORIES)
    city = pick_random_city(CITIES)
    condition = pick_random_condition(CONDITIONS)
    price = generate_random_price()
    resp = create_ad(
        session, auth_token, AD_TITLE, AD_DESCRIPTION, category, condition, city, price
    )
    ad_id = resp.json().get("id")
    return ad_id


@pytest.fixture
def another_registered_user(session):
    yield from register_new_user(session)


@pytest.fixture
def another_user_token(session, another_registered_user):
    return get_user_token(session, another_registered_user)
