from datetime import timedelta
from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate
from app.security.password import verify_password, hash_password
from app.security.jwt import create_access_token, verify_access_token


class AuthService:

    @staticmethod
    def register(db: Session, user_data: UserCreate):
        if UserRepository.get_by_email(db, user_data.email):
            raise ValueError("Email already exists")

        if UserRepository.get_by_username(db, user_data.username):
            raise ValueError("Username already exists")

        return UserRepository.create_user(db, user_data)

    @staticmethod
    def login(db: Session, email: str, password: str):
        user = UserRepository.get_by_email(db, email)

        if not user:
            raise ValueError("Invalid email or password")

        if not verify_password(password, user.password_hash):
            raise ValueError("Invalid email or password")

        if not user.is_active:
            raise ValueError("Your account is inactive")

        token = create_access_token({
            "sub": str(user.id),
            "email": user.email,
        })

        return {
            "access_token": token,
            "token_type": "bearer",
        }

    @staticmethod
    def request_password_reset(db: Session, email: str) -> dict:
        user = UserRepository.get_by_email(db, email)
        if not user:
            # Prevent email enumeration: return generic success message
            return {
                "message": "If this email is registered, password reset instructions have been issued.",
                "reset_token": None,
            }

        reset_token = create_access_token(
            data={"sub": str(user.id), "email": user.email, "purpose": "password_reset"},
            expires_delta=timedelta(minutes=15),
        )

        return {
            "message": "Password reset token generated successfully (valid for 15 minutes).",
            "reset_token": reset_token,
        }

    @staticmethod
    def reset_password(db: Session, token: str, new_password: str) -> dict:
        payload = verify_access_token(token)
        if not payload or payload.get("purpose") != "password_reset":
            raise ValueError("Invalid or expired password reset token")

        email = payload.get("email")
        user = UserRepository.get_by_email(db, email) if email else None
        if not user:
            raise ValueError("User associated with token not found")

        user.password_hash = hash_password(new_password)
        db.commit()
        db.refresh(user)

        return {"message": "Password has been successfully updated. You may now log in."}
