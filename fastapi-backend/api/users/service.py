from fastapi import HTTPException
from sqlalchemy.orm import Session

from auth.service import get_password_hash, verify_password
from entities.User import User

def get_user_by_id(db: Session, user_id: str):
  user = db.query(User).filter(User.id == user_id).first()
  if not user:
    raise HTTPException(status_code=404, detail="User not found")
  return {
    "id": user.id,
    "email": user.email,
    "firstname": user.firstname,
    "lastname": user.lastname,
    "username": user.username,
    "role": user.role
  }

def change_user_password(db: Session, user_id: str, new_password: str, current_password: str):
  user = db.query(User).filter(User.id == user_id).first()
  if not user:
    raise HTTPException(status_code=404, detail="User not found")
  
  authenticated = verify_password(current_password, user.hashed_password)
  if not authenticated:
    raise HTTPException(status_code=400, detail="Current password is incorrect")
  
  user.hashed_password = get_password_hash(new_password)
  try:
    db.add(user)
    db.commit()
    return {"message": "Password updated successfully"}
  except Exception as e:
    db.rollback()
    raise HTTPException(status_code=500, detail="Could not update password")
    