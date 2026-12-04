from func_math import use_math
from func_random import use_random
from func_datetime import use_datetime
from func_os import use_os
from func_json import use_json
from func_requests import use_requests
from func_numpy import use_numpy
from func_pandas import use_pandas
from func_colorama import use_colorama
from func_emoji import use_emoji
from func_pyfiglet import use_pyfiglet
from func_humanize import use_humanize
from func_faker import use_faker
from func_tabulate import use_tabulate
from func_cowsay import use_cowsay

def main():
    print("=== Вбудовані бібліотеки (5) ===")
    use_math()
    use_random()
    use_datetime()
    use_os()
    use_json()

    print("\n=== Зовнішні бібліотеки (10) ===")
    use_requests()
    use_numpy()
    use_pandas()
    use_colorama()
    use_emoji()
    use_pyfiglet()
    use_humanize()
    use_faker()
    use_tabulate()
    use_cowsay()

if __name__ == "__main__":
    main()
