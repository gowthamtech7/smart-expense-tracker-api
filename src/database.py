import json
import os
import uuid
from typing import List, Optional
from src.models import Expense, ExpenseCreate

DATA_FILE = "data.json"

def get_all_expenses() -> List[Expense]:
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            return [Expense(**item) for item in data]
    except (json.JSONDecodeError, IOError):
        return []

def save_all_expenses(expenses: List[Expense]):
    with open(DATA_FILE, "w") as f:
        json.dump([expense.model_dump(mode='json') for expense in expenses], f, indent=4)

def add_expense(expense_create: ExpenseCreate) -> Expense:
    expenses = get_all_expenses()
    new_expense_id = str(uuid.uuid4())
    new_expense = Expense(id=new_expense_id, **expense_create.model_dump())
    expenses.append(new_expense)
    save_all_expenses(expenses)
    return new_expense

def filter_expenses(category: Optional[str] = None) -> List[Expense]:
    expenses = get_all_expenses()
    if category:
        expenses = [e for e in expenses if e.category.lower() == category.lower()]
    return expenses

def calculate_total(category: Optional[str] = None) -> float:
    expenses = filter_expenses(category)
    return sum(e.amount for e in expenses)

def delete_expense(expense_id: str) -> bool:
    expenses = get_all_expenses()
    initial_length = len(expenses)
    expenses = [e for e in expenses if e.id != expense_id]
    if len(expenses) < initial_length:
        save_all_expenses(expenses)
        return True
    return False
