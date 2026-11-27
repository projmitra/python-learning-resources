"""
Mini-Project 03: Expense Tracker
Records expenses, categorizes outlays, and aggregates totals.
"""
from dataclasses import dataclass, asdict
from typing import Optional

@dataclass
class Expense:
    id: str
    description: str
    category: str
    amount: float

class ExpenseTracker:
    def __init__(self):
        self.expenses: list[Expense] = []

    def add_expense(self, exp_id: str, desc: str, category: str, amount: float) -> Expense:
        if amount <= 0:
            raise ValueError("Expense amount must be positive.")
        expense = Expense(id=exp_id, description=desc, category=category.lower(), amount=amount)
        self.expenses.append(expense)
        return expense

    def get_total(self) -> float:
        return sum(e.amount for e in self.expenses)

    def get_by_category(self) -> dict[str, float]:
        summary: dict[str, float] = {}
        for e in self.expenses:
            summary[e.category] = round(summary.get(e.category, 0.0) + e.amount, 2)
        return summary

if __name__ == "__main__":
    tracker = ExpenseTracker()
    tracker.add_expense("e1", "Books and Reference Manuals", "Education", 1250.0)
    tracker.add_expense("e2", "Cafeteria Lunch", "Food", 220.0)
    tracker.add_expense("e3", "Metro Card Recharge", "Travel", 500.0)
    tracker.add_expense("e4", "Python Programming Guide", "Education", 750.0)
    print("Total Expenses: ₹", tracker.get_total())
    print("Category Breakdown:", tracker.get_by_category())
