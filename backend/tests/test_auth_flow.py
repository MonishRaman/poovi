import sys
import uuid
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_auth_sequence():
    print("--- 1. Testing Database Health ---")
    health_res = client.get("/api/v1/health")
    assert health_res.status_code == 200, f"Health check failed: {health_res.text}"
    print("[OK] Database/API connected:", health_res.json())

    uid = str(uuid.uuid4())[:8]
    test_email = f"authtest_{uid}@poovi.ai"
    test_username = f"user_{uid}"
    test_password = "SecurePassword123!"

    print("\n--- 2. Register New User ---")
    reg_payload = {
        "name": "Auth Test User",
        "email": test_email,
        "username": test_username,
        "password": test_password,
    }
    reg_res = client.post("/api/v1/auth/register", json=reg_payload)
    assert reg_res.status_code in (200, 201), f"Registration failed: {reg_res.text}"
    user_data = reg_res.json()
    print("[OK] Registered user:", user_data["email"], "ID:", user_data["id"])

    print("\n--- 3. Verify created_at is Non-Null ---")
    created_at = user_data.get("created_at")
    assert created_at is not None, "created_at is None!"
    print("[OK] created_at verified:", created_at)

    print("\n--- 4. Login Returns Access Token ---")
    login_payload = {
        "email": test_email,
        "password": test_password,
    }
    login_res = client.post("/api/v1/auth/login", json=login_payload)
    assert login_res.status_code == 200, f"Login failed: {login_res.text}"
    token_data = login_res.json()
    token = token_data.get("access_token")
    assert token is not None, "Missing access_token!"
    print("[OK] Access token received:", token[:25] + "...")

    print("\n--- 5. GET /api/v1/users/me with Bearer Token ---")
    me_res = client.get(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert me_res.status_code == 200, f"GET /me failed: {me_res.text}"
    me_data = me_res.json()
    assert me_data["email"] == test_email
    assert me_data["created_at"] is not None
    print("[OK] /api/v1/users/me returned HTTP 200:", me_data)

    print("\n>>> ALL 5 AUTHENTICATION TESTS PASSED SUCCESSFULLY! <<<")

if __name__ == "__main__":
    test_auth_sequence()
