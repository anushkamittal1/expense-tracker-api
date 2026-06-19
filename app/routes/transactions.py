from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas
from typing import Optional, List
from datetime import date
from app.routes.oauth2 import get_current_user

from app.utils.limiter_helper import limit_all_routes


# Every logged-in user can access only their own transactions
router = APIRouter(
    tags=["transactions"],
    prefix="/transactions",
    dependencies=[Depends(get_current_user)]
)


# Create a transaction for current user
@router.post("/")
def create_transaction(
    request: Request,
    transaction: schemas.Transaction,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    new_transaction = models.Transaction(
        amount=transaction.amount,
        type=transaction.type,
        category=transaction.category,
        description=transaction.description,
        transaction_date=transaction.transaction_date,
        user_id=current_user.id
    )

    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)

    return new_transaction


# Get all transactions of current user
@router.get("/")
def all(
    request: Request,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    transactions = db.query(models.Transaction).filter(
        models.Transaction.user_id == current_user.id
    ).all()

    return transactions


# Daily summary
@router.get("/daily-summary")
def get_daily_summary(
    request: Request,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    transactions = db.query(models.Transaction).filter(
        models.Transaction.user_id == current_user.id
    ).all()

    summary = {}

    for txn in transactions:
        day = txn.transaction_date.isoformat()

        if day not in summary:
            summary[day] = {
                "income": 0.0,
                "expense": 0.0
            }

        if txn.type == "income":
            summary[day]["income"] += txn.amount

        elif txn.type == "expense":
            summary[day]["expense"] += txn.amount

    return summary


# Monthly summary
@router.get("/monthly-summary")
def get_month_summary(
    request: Request,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    transactions = db.query(models.Transaction).filter(
        models.Transaction.user_id == current_user.id
    ).all()

    summary = {}

    for txn in transactions:

        if not txn.transaction_date:
            continue

        month = txn.transaction_date.strftime("%B %Y")

        if month not in summary:
            summary[month] = {
                "income": 0.0,
                "expense": 0.0
            }

        if txn.type == "income":
            summary[month]["income"] += txn.amount

        elif txn.type == "expense":
            summary[month]["expense"] += txn.amount

    return summary


# Search transaction
@router.get("/search/")
def search_transactions(
    request: Request,
    keyword: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return db.query(models.Transaction).filter(
        models.Transaction.user_id == current_user.id,
        (
            models.Transaction.description.ilike(f"%{keyword}%")
            |
            models.Transaction.category.ilike(f"%{keyword}%")
        )
    ).all()


# Get transaction by ID
@router.get("/{transaction_id}")
def get_transaction_by_id(
    request: Request,
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    transaction = db.query(models.Transaction).filter(
        models.Transaction.id == transaction_id,
        models.Transaction.user_id == current_user.id
    ).first()

    if not transaction:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    return transaction


# Filter by type
@router.get("/filter/type", response_model=List[schemas.Transaction])
def filter_by_type(
    request: Request,
    type: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return db.query(models.Transaction).filter(
        models.Transaction.type == type,
        models.Transaction.user_id == current_user.id
    ).all()


# Overall summary
@router.get("/summary/")
def get_transaction_summary(
    request: Request,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    transactions = db.query(models.Transaction).filter(
        models.Transaction.user_id == current_user.id
    ).all()

    total_income = 0.0
    total_expense = 0.0

    for txn in transactions:

        if txn.type == "income":
            total_income += txn.amount

        elif txn.type == "expense":
            total_expense += txn.amount

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "net_balance": total_income - total_expense
    }


# Filter summary by date/month/year
@router.get("/summary/filter/")
def filter_transaction_summary(
    request: Request,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    month: Optional[int] = Query(None, ge=1, le=12),
    year: Optional[int] = Query(None)
):

    transactions = db.query(models.Transaction).filter(
        models.Transaction.user_id == current_user.id
    ).all()

    filtered = []

    for txn in transactions:

        txn_date = txn.transaction_date

        if start_date and txn_date < start_date:
            continue

        if end_date and txn_date > end_date:
            continue

        if month and txn_date.month != month:
            continue

        if year and txn_date.year != year:
            continue

        filtered.append(txn)

    total_income = sum(
        txn.amount for txn in filtered
        if txn.type == "income"
    )

    total_expense = sum(
        txn.amount for txn in filtered
        if txn.type == "expense"
    )

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "net_balance": total_income - total_expense,
        "filtered_count": len(filtered)
    }


# Delete transaction
@router.delete("/{transaction_id}")
def delete_transaction(
    request: Request,
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    transaction = db.query(models.Transaction).filter(
        models.Transaction.id == transaction_id,
        models.Transaction.user_id == current_user.id
    ).first()

    if transaction is None:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    db.delete(transaction)
    db.commit()

    return {
        "message": f"Transaction with id {transaction_id} has been deleted."
    }


# Update transaction
@router.put("/{transaction_id}", response_model=schemas.TransactionUpdate)
def update_transaction(
    request: Request,
    transaction_id: int,
    updated_data: schemas.TransactionUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    transaction = db.query(models.Transaction).filter(
        models.Transaction.id == transaction_id,
        models.Transaction.user_id == current_user.id
    ).first()

    if transaction is None:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    if updated_data.amount is not None:
        transaction.amount = updated_data.amount

    if updated_data.type is not None:
        transaction.type = updated_data.type

    if updated_data.category is not None:
        transaction.category = updated_data.category

    if updated_data.description is not None:
        transaction.description = updated_data.description

    if updated_data.transaction_date is not None:
        transaction.transaction_date = updated_data.transaction_date

    db.commit()
    db.refresh(transaction)

    return transaction


# Apply rate limit to all routes
limit_all_routes(router, "5/minute")