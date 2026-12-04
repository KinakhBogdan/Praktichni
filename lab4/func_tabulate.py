from tabulate import tabulate

def use_tabulate():
    # Вивід простої таблиці
    table = [["Python", 4], ["Lab", "Done"]]
    print("14. tabulate:\n" + tabulate(table))
