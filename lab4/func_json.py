import json

def use_json():
    # Перетворення словника у JSON-рядок
    data = {"lab": 4, "status": "ok"}
    print("5. json:", json.dumps(data))
