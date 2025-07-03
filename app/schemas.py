from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date

class Transaction(BaseModel):
    amount: float
    type: str
    category: str
    description: str
    transaction_date: date

class TransactionUpdate(BaseModel):
    amount: Optional[float] = None
    type: Optional[str] = None
    category: Optional[str]= None
    description: Optional[str]= None
    transaction_date: Optional[date]= None

class MonthlySummary(BaseModel):
    month: str
    income: float
    expense: float

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str

class Token(BaseModel):
    access_token: str
    token_type: str
class UserOut(BaseModel):
    id: int
    email: EmailStr
    username: str
    role: str








