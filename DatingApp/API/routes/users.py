from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from Data.database  import SessionLocal
from models.models import AppUser

router = APIRouter()

# Dependency Injection (DB cpnnection)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
#get all users
@router.get("/users")
def get_users(db: Session = Depends(get_db)):
    users = db.query(AppUser).all()
    return users

#get user by id
@router.get("/users/{user_id}")
def get_user(id: str, db: Session = Depends(get_db)):
    user = db.query(AppUser).filter(AppUser.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user