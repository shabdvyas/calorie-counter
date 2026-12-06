"""Calorie Counter — by Shabd Vyas."""
import json, os, sys
from datetime import date

FILE = "calories.json"
FOODS = {"rice": 200, "roti": 100, "dal": 150, "egg": 70, "milk": 120, "banana": 100, "apple": 80, "pizza": 300}

def load():
    return json.load(open(FILE)) if os.path.exists(FILE) else []

def save(data):
    json.dump(data, open(FILE, "w"), indent=2)

if __name__ == "__main__":
    data = load()
    today = str(date.today())
    if len(sys.argv) >= 3 and sys.argv[1] == "add":
        food = sys.argv[2].lower()
        qty = int(sys.argv[3]) if len(sys.argv) > 3 else 1
        cal = FOODS.get(food, 0) * qty
        data.append({"date": today, "food": food, "calories": cal})
        save(data); print(f"Added {food}: {cal} cal")
    else:
        total = sum(e["calories"] for e in data if e["date"] == today)
        print(f"Today's calories: {total}")
