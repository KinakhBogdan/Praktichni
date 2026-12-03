from faker import Faker


def faker_person():
    fake = Faker("uk_UA")
    return {"name": fake.name(), "address": fake.address(), "email": fake.email()}
