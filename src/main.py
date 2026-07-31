from fastapi import FastAPI, HTTPException, Query
from typing import List, Optional
from src.models import Expense, ExpenseCreate, TotalResponse
import src.database as db

app = FastAPI(
    title="Smart Expense Tracker API",
    description="API to manage personal expenses.",
    version="1.0.0"
)

@app.post("/expenses", response_model=Expense, status_code=201)
def create_expense(expense: ExpenseCreate):
    return db.add_expense(expense)

@app.get("/expenses", response_model=List[Expense])
def get_expenses(category: Optional[str] = Query(None, description="Filter expenses by category")):
    return db.filter_expenses(category)

@app.get("/expenses/total", response_model=TotalResponse)
def get_total_expenses(category: Optional[str] = Query(None, description="Calculate total by category")):
    total = db.calculate_total(category)
    return TotalResponse(total=total, category=category)

@app.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: str):
    success = db.delete_expense(expense_id)
    if not success:
        raise HTTPException(status_code=404, detail="Expense not found")
    return None
