import json
import os

def save_to_json(data):
    os.makedirs("data", exist_ok=True)

    with open("data/essays.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)