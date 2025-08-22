from sqlalchemy.orm import Session
from models import User

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, user: User):
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def get_all(self):
        return self.db.query(User).all()

    def get_by_id(self, user_id: int):
        return self.db.query(User).filter(User.id == user_id).first()

    def get_by_username(self, username: str):
        return self.db.query(User).filter(User.username == username).first()

    def update(self, db_user: User, username: str, email: str):
        db_user.username = username
        db_user.email = email
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    def delete(self, db_user: User):
        self.db.delete(db_user)
        self.db.commit()
