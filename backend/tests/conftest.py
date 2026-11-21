import uuid
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database.session import SessionLocal
from app.models.user import User
from app.security.password import hash_password
from app.security.jwt import create_access_token


@pytest.fixture(scope="session")
def client():
    return TestClient(app)


@pytest.fixture(scope="function")
def db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(scope="function")
def user_a(db_session):
    uid = str(uuid.uuid4())[:8]
    user = User(
        name=f"User A {uid}",
        email=f"user_a_{uid}@test.poovi.ai",
        username=f"user_a_{uid}",
        password_hash=hash_password("PasswordA123!"),
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    token = create_access_token({"sub": str(user.id), "email": user.email})
    headers = {"Authorization": f"Bearer {token}"}

    yield {"user": user, "token": token, "headers": headers}

    # Teardown
    try:
        db_session.delete(user)
        db_session.commit()
    except Exception:
        db_session.rollback()


@pytest.fixture(scope="function")
def user_b(db_session):
    uid = str(uuid.uuid4())[:8]
    user = User(
        name=f"User B {uid}",
        email=f"user_b_{uid}@test.poovi.ai",
        username=f"user_b_{uid}",
        password_hash=hash_password("PasswordB123!"),
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    token = create_access_token({"sub": str(user.id), "email": user.email})
    headers = {"Authorization": f"Bearer {token}"}

    yield {"user": user, "token": token, "headers": headers}

    # Teardown
    try:
        db_session.delete(user)
        db_session.commit()
    except Exception:
        db_session.rollback()

