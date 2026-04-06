from fastapi import FastAPI
from database import engine, Base
import models
from routes import users, records, dashboard

app = FastAPI()
from fastapi import Header, HTTPException, Depends

# role data
users_db = [
    {"id": 1, "role": "admin", "is_active": True},
    {"id": 2, "role": "viewer", "is_active": True},
    {"id": 3, "role": "analyst", "is_active": True},
]

def get_current_user(user_id: int = Header(...)):
    for user in users_db:
        if user["id"] == user_id:
            if not user["is_active"]:
                raise HTTPException(status_code=403, detail="Inactive user")
            return user
    raise HTTPException(status_code=404, detail="User not found")


def require_role(roles):
    def checker(user=Depends(get_current_user)):
        if user["role"] not in roles:
            raise HTTPException(status_code=403, detail="Access denied")
        return user
    return checker

Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(records.router)
app.include_router(dashboard.router)

@app.get("/")
def read_root():
    return {"message": "Finance Backend Running"}