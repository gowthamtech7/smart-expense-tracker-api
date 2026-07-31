from pydantic import BaseModel, Field
from datetime import date
from typing import Optional

class ExpenseBase(BaseModel):
    title: str = Field(...)
    amount: float = Field(..., gt=0)
    category: str = Field(...)
    date: date

class ExpenseCreate(ExpenseBase):
    pass

class Expense(ExpenseBase):
    id: str

class TotalResponse(BaseModel):
    total: float
    category: Optional[str] = None
