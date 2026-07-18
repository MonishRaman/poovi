from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate

from app.security.password import verify_password
from app.security.jwt import create_access_token
from app.schemas import user
from app.security import password


class AuthService:

    @staticmethod
    def register(db: Session, user: UserCreate):

        if UserRepository.get_by_email(db, user.email):
            raise ValueError("Email already exists")

        if UserRepository.get_by_username(db, user.username):
            raise ValueError("Username already exists")

        return UserRepository.create_user(db, user)
    
    @staticmethod
    def login(db: Session, email: str, password: str):
        
        user = UserRepository.get_by_email(db, email)

        if not user:
            raise ValueError("Invalid email or password")

        if not verify_password(password, user.password_hash):
            raise ValueError("Invalid email or password")

        token = create_access_token(
            {
                "sub": str(user.id),
                "email": user.email,
            }
        )

        return {
            "access_token": token,
            "token_type": "bearer",
        }