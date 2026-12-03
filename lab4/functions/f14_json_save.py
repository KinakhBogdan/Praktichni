import json


def json_save(filename="data.json"):
    data = {"lab": 4, "students": ["Anna", "Ivan"]}
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return f"JSON збережено: {filename}"
