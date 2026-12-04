from faker import Faker

def use_faker():
    # Генерація випадкового імені
    fake = Faker()
    print("13. faker: випадкове ім'я =", fake.name())
