import json
import os
from models import Expense

FILE_NAME = "data.json"

def save_expenses(expenses):
    data = [e.to_dict() for e in expenses]
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        return []

    return [Expense(**item) for item in data]


if __name__ == "__main__":
    items = [
        Expense(1, "Lunch", 150, "Food"),
        Expense(2, "Bus", 20, "Transport"),
    ]
    save_expenses(items)

    loaded = load_expenses()
    for e in loaded:
        print(e)    