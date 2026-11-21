import uuid


def test_auth_full_lifecycle(client):
    uid = str(uuid.uuid4())[:8]
    email = f"auth_life_{uid}@test.poovi.ai"
    username = f"user_life_{uid}"
    password = "InitialPassword123!"

    # 1. Register
    reg_res = client.post(
        "/api/v1/auth/register",
        json={
            "name": "Lifecycle User",
            "email": email,
            "username": username,
            "password": password,
        },
    )
    assert reg_res.status_code == 201, reg_res.text
    user_info = reg_res.json()
    assert user_info["email"] == email
    assert user_info["created_at"] is not None

    # 2. Duplicate registration rejected
    dup_res = client.post(
        "/api/v1/auth/register",
        json={
            "name": "Duplicate User",
            "email": email,
            "username": username,
            "password": password,
        },
    )
    assert dup_res.status_code == 400

    # 3. Login with correct password
    login_res = client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": password},
    )
    assert login_res.status_code == 200
    token = login_res.json()["access_token"]
    assert token

    # 4. Login with incorrect password
    bad_login = client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "WrongPassword!"},
    )
    assert bad_login.status_code == 401

    # 5. Forgot Password -> generate reset token
    forgot_res = client.post(
        "/api/v1/auth/forgot-password",
        json={"email": email},
    )
    assert forgot_res.status_code == 200
    reset_token = forgot_res.json()["reset_token"]
    assert reset_token is not None

    # 6. Reset Password
    new_password = "NewStrongPassword123!"
    reset_res = client.post(
        "/api/v1/auth/reset-password",
        json={"token": reset_token, "new_password": new_password},
    )
    assert reset_res.status_code == 200

    # 7. Old password fails
    old_login = client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": password},
    )
    assert old_login.status_code == 401

    # 8. New password succeeds
    new_login = client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": new_password},
    )
    assert new_login.status_code == 200

    # 9. Clean up account
    del_res = client.delete(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {new_login.json()['access_token']}"},
    )
    assert del_res.status_code == 200

