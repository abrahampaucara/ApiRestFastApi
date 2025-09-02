from repositories.user_repository import UserRepository
from models import User
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

class UserService:
    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def create_user(self, username: str, email: str, password: str):
        if self.repo.get_by_username(username):
            raise HTTPException(status_code=400, detail="Usuario ya existe")
        from passlib.context import CryptContext
        pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        hashed_password = pwd_context.hash(password)
        user = User(username=username, email=email, password=hashed_password)
        return self.repo.create(user)

    def list_users(self):
        return self.repo.get_all()

    def get_user(self, user_id: int):
        user = self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        return user

    def update_user(self, user_id: int, username: str, email: str):
        user = self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        return self.repo.update(user, username, email)

    def delete_user(self, user_id: int):
        user = self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        self.repo.delete(user)
