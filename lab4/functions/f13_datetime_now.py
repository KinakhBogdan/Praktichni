from datetime import datetime


def datetime_now():
    return datetime.now().strftime("%d.%m.%Y %H:%M:%S")
