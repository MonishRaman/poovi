from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate


class AuthService:

    @staticmethod
    def register(db: Session, user: UserCreate):

        if UserRepository.get_by_email(db, user.email):
            raise ValueError("Email already exists")

        if UserRepository.get_by_username(db, user.username):
            raise ValueError("Username already exists")

        return UserRepository.create_user(db, user)