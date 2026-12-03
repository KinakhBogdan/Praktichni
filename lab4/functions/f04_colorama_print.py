from colorama import Fore, Style, init


def colorama_print(text):
    init()
    print(Fore.GREEN + text + Style.RESET_ALL)
