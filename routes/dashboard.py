from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
import models

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)

# SUMMARY
@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):
    records = db.query(models.Record).all()

    total_income = sum(r.amount for r in records if r.type == "income")
    total_expense = sum(r.amount for r in records if r.type == "expense")

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "net_balance": total_income - total_expense
    }


# CATEGORY SUMMARY (FIXED)
@router.get("/category")
def category_summary(db: Session = Depends(get_db)):
    records = db.query(models.Record).all()
    summary = {}

    for record in records:
        if record.type not in ["income", "expense"]:
            continue   # skip invalid types

        category = record.category

        if category not in summary:
            summary[category] = {"income": 0, "expense": 0}

        summary[category][record.type] += record.amount

    return summary


# RECENT
@router.get("/recent")
def recent_transactions(limit: int = 5, db: Session = Depends(get_db)):
    records = (
        db.query(models.Record)
        .order_by(models.Record.date.desc())
        .limit(limit)
        .all()
    )
    return records


# MONTHLY SUMMARY (FIXED)
@router.get("/monthly")
def monthly_summary(db: Session = Depends(get_db)):
    records = db.query(models.Record).all()
    summary = {}

    for record in records:
        if record.type not in ["income", "expense"]:
            continue  # skip invalid

        month = record.date.strftime("%Y-%m")

        if month not in summary:
            summary[month] = {"income": 0, "expense": 0}

        summary[month][record.type] += record.amount

    return summary


# TOP CATEGORIES
@router.get("/top-categories")
def top_categories(db: Session = Depends(get_db)):
    records = db.query(models.Record).all()
    category_totals = {}

    for record in records:
        if record.type != "expense":
            continue

        category_totals[record.category] = (
            category_totals.get(record.category, 0) + record.amount
        )

    sorted_categories = dict(
        sorted(category_totals.items(), key=lambda x: x[1], reverse=True)
    )

    return sorted_categories