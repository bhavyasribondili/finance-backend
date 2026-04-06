from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date
from database import get_db
import models
import schemas
from utils.role_checker import require_admin, require_viewer_or_admin

router = APIRouter(
    prefix="/records",
    tags=["Records"]
)

# CREATE RECORD (ADMIN ONLY)
@router.post("/", response_model=schemas.RecordResponse)
def create_record(
    record: schemas.RecordCreate,
    db: Session = Depends(get_db),
    user = Depends(require_admin)
):
    new_record = models.Record(
        amount=record.amount,
        type=record.type,
        category=record.category,
        date=record.date,
        note=record.note,
        user_id=record.user_id
    )
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    return new_record


# GET RECORDS (VIEWER + ANALYST + ADMIN)
@router.get("/", response_model=list[schemas.RecordResponse])
def get_records(
    db: Session = Depends(get_db),
    user = Depends(require_viewer_or_admin),
    type: Optional[str] = None,
    category: Optional[str] = None,
    search: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    sort_by: Optional[str] = None,
    order: Optional[str] = "asc",
    page: int = 1,
    limit: int = 5
):
    query = db.query(models.Record)

    # FILTERS
    if type:
        query = query.filter(models.Record.type == type)
    if category:
        query = query.filter(models.Record.category == category)
    if start_date:
        query = query.filter(models.Record.date >= start_date)
    if end_date:
        query = query.filter(models.Record.date <= end_date)
    if search:
        query = query.filter(models.Record.note.contains(search))

    # SORTING
    if sort_by == "amount":
        query = query.order_by(models.Record.amount.desc() if order == "desc" else models.Record.amount.asc())
    elif sort_by == "date":
        query = query.order_by(models.Record.date.desc() if order == "desc" else models.Record.date.asc())

    # PAGINATION
    skip = (page - 1) * limit
    query = query.offset(skip).limit(limit)

    return query.all()


# UPDATE RECORD (ADMIN ONLY)
@router.put("/{record_id}", response_model=schemas.RecordResponse)
def update_record(
    record_id: int,
    record: schemas.RecordCreate,
    db: Session = Depends(get_db),
    user = Depends(require_admin)
):
    db_record = db.query(models.Record).filter(models.Record.id == record_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="Record not found")

    db_record.amount = record.amount
    db_record.type = record.type
    db_record.category = record.category
    db_record.date = record.date
    db_record.note = record.note
    db_record.user_id = record.user_id

    db.commit()
    db.refresh(db_record)
    return db_record


# DELETE RECORD (ADMIN ONLY)
@router.delete("/{record_id}")
def delete_record(
    record_id: int,
    db: Session = Depends(get_db),
    user = Depends(require_admin)
):
    db_record = db.query(models.Record).filter(models.Record.id == record_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="Record not found")

    db.delete(db_record)
    db.commit()
    return {"message": "Record deleted successfully"}