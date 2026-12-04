from inventory import show_inventory
from actions import (
    give_daily_ingredients,
    brew_potion,
    show_recipes,
    end_day_and_sell
)


def main():
    try:
        ing_inventory = {}     # Інвентар інгредієнтів
        potion_inventory = {}  # Інвентар зілль
        gold = 50              # Стартовий капітал
        day = 1
        max_days = 15
        target_gold = 500

        print("=== СИМУЛЯТОР АЛХІМІКА ===")
        print(f"Мета: заробити {target_gold} золота за {max_days} днів, щоб викупити лавку!")

        # Видаємо перші 5 інгредієнтів у 1-й день
        give_daily_ingredients(ing_inventory)

        while day <= max_days:
            # Перевірка на перемогу
            if gold >= target_gold:
                print(f"\n[ПЕРЕМОГА!] Ви зібрали {gold} золота на {day}-й день і викупили лавку!")
                break

            show_inventory(ing_inventory, potion_inventory, gold, day)
            print("1. Зварити зілля")
            print("2. Переглянути підходящі рецепти")
            print("3. Завершити день та продати всі зілля")
            print("4. Викинути зайвий інгредієнт (звільнити слот)")
            print("0. Вийти з гри")

            try:
                action = input("Ваш вибір: ").strip()

                if action == "1":
                    brew_potion(ing_inventory, potion_inventory)

                elif action == "2":
                    show_recipes(ing_inventory)

                elif action == "3":
                    gold = end_day_and_sell(potion_inventory, gold)
                    day += 1
                    if day <= max_days and gold < target_gold:
                        give_daily_ingredients(ing_inventory)

                elif action == "4":
                    item_to_drop = input("Введіть точну назву інгредієнта для видалення: ").strip()
                    if item_to_drop in ing_inventory:
                        del ing_inventory[item_to_drop]
                        print(f"Видалено всі одиниці '{item_to_drop}'.")
                    else:
                        print("Такого інгредієнта немає в інвентарі.")

                elif action == "0":
                    print("Гру завершено достроково.")
                    break
                else:
                    raise ValueError("Невідома команда меню!")

            except ValueError as ve:
                print(f"[Увага] {ve} Оберіть цифру від 0 до 4.")
            except Exception as inner_e:
                print(f"[Помилка дії] {inner_e}")

        # Перевірка на програш після виходу з циклу днів
        if day > max_days and gold < target_gold:
            print(f"\n[ПРОГРАШ] Минуло {max_days} днів. Ви зібрали лише {gold}/{target_gold} золота.")
            print("Гільдія забрала вашу алхімічну лавку за борги.")

    except KeyboardInterrupt:
        print("\nГру примусово зупинено користувачем.")
    except Exception as critical_e:
        print(f"\n[Критична помилка програми] {critical_e}")


if __name__ == "__main__":
    main()
