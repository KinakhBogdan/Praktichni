import pandas as pd


def pandas_table():
    df = pd.DataFrame({"name": ["Anna", "Ivan", "Oleh"], "age": [20, 22, 21]})
    return df.describe()
