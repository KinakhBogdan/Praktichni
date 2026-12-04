import random
from data import INGREDIENTS_POOL, RECIPES
from inventory import (
    MAX_ING_SLOTS, MAX_ING_STACK,
    MAX_POTION_SLOTS, MAX_POTION_STACK,
    add_item, remove_item
)


def give_daily_ingredients(ing_inv):
    """Видає 5 випадкових інгредієнтів на початку дня."""
    try:
        print("\n[+] Ранкова поставка інгредієнтів:")
        daily_items = random.choices(INGREDIENTS_POOL, k=5)
        for item in daily_items:
            added = add_item(ing_inv, item, 1, MAX_ING_SLOTS, MAX_ING_STACK)
            if added:
                print(f"  Отримано: {item}")
            else:
                print(f"  Немає місця в інвентарі для: {item} (викинуто)")
    except Exception as e:
        print(f"Помилка при отриманні інгредієнтів: {e}")


def brew_potion(ing_inv, pot_inv):
    """Показує доступні рецепти та варить обране зілля."""
    try:
        # Шукаємо, які зілля зараз можна зварити з наявних інгредієнтів
        available_recipes = []
        for potion_name, info in RECIPES.items():
            ing1, ing2 = info["ingredients"]
            if ing_inv.get(ing1, 0) >= 1 and ing_inv.get(ing2, 0) >= 1:
                available_recipes.append(potion_name)

        if not available_recipes:
            print("\n[!] У вас недостатньо інгредієнтів для жодного з 50 рецептів.")
            print("Підказка: перегляньте книгу рецептів (пункт 2).")
            return

        print("\n--- Доступні для варіння зілля ---")
        for idx, name in enumerate(available_recipes, 1):
            ings = RECIPES[name]["ingredients"]
            price = RECIPES[name]["price"]
            print(f"{idx}. {name} (Потрібно: {ings[0]} + {ings[1]}) | Ціна: {price} зол.")

        choice = int(input("Введіть номер зілля (0 для скасування): "))
        if choice == 0:
            return
        if choice < 1 or choice > len(available_recipes):
            raise IndexError("Невірний номер рецепту!")

        selected_potion = available_recipes[choice - 1]
        ing1, ing2 = RECIPES[selected_potion]["ingredients"]

        # Перевіряємо, чи влізе зілля в інвентар зілль (10 слотів по 10 шт)
        if not add_item(pot_inv, selected_potion, 1, MAX_POTION_SLOTS, MAX_POTION_STACK):
            print("[!] Інвентар для зілль переповнений! Продайте зілля в кінці дня.")
            return

        # Забираємо витрачені інгредієнти
        remove_item(ing_inv, ing1, 1)
        remove_item(ing_inv, ing2, 1)
        print(f"[*] Успішно зварено: {selected_potion}!")

    except ValueError:
        print("[Помилка] Потрібно ввести ціле число!")
    except IndexError as e:
        print(f"[Помилка] {e}")
    except Exception as e:
        print(f"[Невідома помилка варіння] {e}")


def show_recipes(ing_inv):
    """Виводить список рецептів, для яких є хоча б 1 інгредієнт."""
    try:
        print("\n--- Книга рецептів (збіги з вашим інвентарем) ---")
        found = 0
        for name, info in RECIPES.items():
            ing1, ing2 = info["ingredients"]
            if ing1 in ing_inv or ing2 in ing_inv:
                print(f"- {name}: {ing1} + {ing2} (Ціна: {info['price']})")
                found += 1
        if found == 0:
            print("Немає збігів. Зберіть більше інгредієнтів.")
    except Exception as e:
        print(f"Помилка читання книги рецептів: {e}")


def end_day_and_sell(pot_inv, gold):
    """Завершує день і продає всі зварені зілля."""
    try:
        if not pot_inv:
            print("\nВи лягли спати. Зілль на продаж не було.")
            return gold

        earned = 0
        print("\n--- Вечірній продаж зілль ---")
        for potion_name, count in list(pot_inv.items()):
            price = RECIPES[potion_name]["price"]
            total_price = price * count
            earned += total_price
            print(f"Продано {potion_name} ({count} шт.) за {total_price} золота.")
        
        pot_inv.clear()  # Очищаємо інвентар зілль після продажу
        print(f"Загальний виторг за день: +{earned} золота!")
        return gold + earned
    except Exception as e:
        print(f"Помилка під час продажу: {e}")
        return gold
