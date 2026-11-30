import datetime


class Expense:
    def __init__(self, id, title, amount, category, date=None):
        self.id = id
        self.title = title
        self.amount = float(amount)
        self.category = category
        self.date = date or str(datetime.date.today())

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
        }

    def __str__(self):
        return f"[{self.id}] {self.title} - {self.amount} ({self.category}) on {self.date}"


if __name__ == "__main__":
    e = Expense(1, "Lunch", 150, "Food", "2026-11-30")
    print(e)
    print(e.to_dict())

    e2 = Expense(2, "Bus", 20, "Transport")  
    print(e2)