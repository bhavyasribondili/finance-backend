from pydantic import BaseModel
from typing import Optional
from datetime import date


# --------------------
# User Schemas
# --------------------

class UserCreate(BaseModel):
    name: str
    email: str
    role: Optional[str] = "viewer"


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str
    is_active: bool

    class Config:
        from_attributes = True


# --------------------
# Record Schemas
# --------------------

class RecordCreate(BaseModel):
    amount: float
    type: str
    category: str
    date: date
    note: Optional[str] = None
    user_id: int


class RecordResponse(BaseModel):
    id: int
    amount: float
    type: str
    category: str
    date: date
    note: Optional[str]
    user_id: int

    class Config:
        from_attributes = True