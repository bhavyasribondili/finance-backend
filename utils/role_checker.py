from fastapi import Header, HTTPException

def require_admin(user_id: int = Header(...)):
    if user_id != 1:
        raise HTTPException(status_code=403, detail="Admin access required")
    return user_id


def require_viewer_or_admin(user_id: int = Header(...)):
    if user_id not in [1, 2, 3]:
        raise HTTPException(status_code=403, detail="Access denied")
    return user_id