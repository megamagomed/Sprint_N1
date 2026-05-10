import random
import string
from test_data import test_data
from faker import Faker


def generate_random_user_credentials():
    faker = Faker()
    email = str(faker.unique.email())
    password = str(faker.password())
    name = str(faker.name())
    return {"email": email, "password": password, "name": name}


def pick_random_category(categories):
    return random.choice(categories)


def pick_random_city(cities):
    return random.choice(cities)


def pick_random_condition(conditions):
    return random.choice(conditions)


def generate_random_price():
    return random.randint(100, 100000)
