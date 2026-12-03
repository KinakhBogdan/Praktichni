from functions.f01_numpy_stats import numpy_stats
from functions.f02_pandas_table import pandas_table
from functions.f03_matplotlib_plot import matplotlib_plot
from functions.f04_colorama_print import colorama_print
from functions.f05_pyfiglet_banner import pyfiglet_banner
from functions.f06_emoji_text import emoji_text
from functions.f07_faker_person import faker_person
from functions.f08_qrcode_make import qrcode_make
from functions.f09_tabulate_table import tabulate_table
from functions.f10_humanize_size import humanize_size
from functions.f11_random_pick import random_pick
from functions.f12_math_circle import math_circle
from functions.f13_datetime_now import datetime_now
from functions.f14_json_save import json_save
from functions.f15_os_listdir import os_listdir


def main():
    pyfiglet_banner("Lab 4")
    colorama_print("Старт програми")
    print(numpy_stats())
    print(pandas_table())
    print(matplotlib_plot())
    print(emoji_text())
    print(faker_person())
    print(qrcode_make())
    print(tabulate_table())
    print(humanize_size(123456789))
    print(random_pick())
    print(math_circle(5))
    print(datetime_now())
    print(json_save())
    print(os_listdir())


if __name__ == "__main__":
    main()
