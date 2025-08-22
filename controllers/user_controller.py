from fastapi import APIRouter, Depends
from typing import List
from sqlalchemy.orm import Session
from database import get_db
from schemas import UserCreate, UserResponse
from services.user_service import UserService
from auth import get_current_user

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=UserResponse, status_code=201)
def create_user(user: UserCreate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    service = UserService(db)
    return service.create_user(user.username, user.email)

@router.get("/", response_model=List[UserResponse])
def list_users(db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    service = UserService(db)
    return service.list_users()

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    service = UserService(db)
    return service.get_user(user_id)

@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserCreate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    service = UserService(db)
    return service.update_user(user_id, user.username, user.email)

@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    service = UserService(db)
    service.delete_user(user_id)
