import math

MAX_ING_SLOTS = 25
MAX_ING_STACK = 25

MAX_POTION_SLOTS = 10
MAX_POTION_STACK = 10


def get_used_slots(inventory, stack_limit):
    """Рахує, скільки слотів займають предмети з урахуванням ліміту стаку."""
    try:
        total_slots = 0
        for count in inventory.values():
            # math.ceil округлює вгору (наприклад, 26 шт при стаку 25 = 2 слоти)
            total_slots += math.ceil(count / stack_limit)
        return total_slots
    except Exception as e:
        print(f"Помилка підрахунку слотів: {e}")
        return 0


def add_item(inventory, item_name, amount, max_slots, max_stack):
    """Додає предмет в інвентар, якщо вистачає слотів."""
    try:
        current_amount = inventory.get(item_name, 0)
        new_amount = current_amount + amount

        # Створюємо тимчасову копію інвентарю, щоб перевірити, чи влізе
        temp_inv = inventory.copy()
        temp_inv[item_name] = new_amount

        if get_used_slots(temp_inv, max_stack) <= max_slots:
            inventory[item_name] = new_amount
            return True
        else:
            return False
    except Exception as e:
        print(f"Помилка додавання предмета: {e}")
        return False


def remove_item(inventory, item_name, amount=1):
    """Забирає предмет з інвентарю."""
    try:
        if inventory.get(item_name, 0) < amount:
            raise ValueError("Недостатньо предметів для списання!")
        
        inventory[item_name] -= amount
        if inventory[item_name] == 0:
            del inventory[item_name]
        return True
    except Exception as e:
        print(f"Помилка списання: {e}")
        return False


def show_inventory(ing_inv, pot_inv, gold, day):
    """Виводить стан інвентарю на екран."""
    try:
        ing_slots = get_used_slots(ing_inv, MAX_ING_STACK)
        pot_slots = get_used_slots(pot_inv, MAX_POTION_STACK)

        print(f"\n=== ДЕНЬ {day} | ЗОЛОТО: {gold}/500 ===")
        print(f"Інгредієнти (Слоти: {ing_slots}/{MAX_ING_SLOTS}):")
        if not ing_inv:
            print("  [Порожньо]")
        for name, count in ing_inv.items():
            print(f"  - {name}: {count} шт.")

        print(f"\nЗілля (Слоти: {pot_slots}/{MAX_POTION_SLOTS}):")
        if not pot_inv:
            print("  [Порожньо]")
        for name, count in pot_inv.items():
            print(f"  - {name}: {count} шт.")
        print("=" * 30)
    except Exception as e:
        print(f"Помилка відображення інвентарю: {e}")
