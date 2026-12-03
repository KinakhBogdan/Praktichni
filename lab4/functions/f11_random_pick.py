import random


def random_pick():
    items = ["яблуко", "груша", "слива", "вишня"]
    return {"вибір": random.choice(items), "число": random.randint(1, 100)}
