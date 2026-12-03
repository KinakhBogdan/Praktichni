from tabulate import tabulate


def tabulate_table():
    data = [["Anna", 20], ["Ivan", 22], ["Oleh", 21]]
    return tabulate(data, headers=["Ім'я", "Вік"], tablefmt="grid")
