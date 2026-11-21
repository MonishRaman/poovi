from fastapi.testclient import TestClient
from app.main import app
from app.database.session import SessionLocal
from app.repositories.user_repository import UserRepository
from app.security.jwt import create_access_token

client = TestClient(app)

db = SessionLocal()
try:
    user = UserRepository.get_by_email(db, "monish@gmail.com")
    assert user is not None
    token = create_access_token(data={"sub": str(user.id), "email": user.email})
finally:
    db.close()

headers = {"Authorization": f"Bearer {token}"}
payload = {
    "message": "Explain deadlock briefly in 2 bullet points according to my notes."
}

print("Testing POST /api/v1/chat/stream ...")
with client.stream("POST", "/api/v1/chat/stream", json=payload, headers=headers) as resp:
    print("Stream Status Code:", resp.status_code)
    assert resp.status_code == 200
    chunk_count = 0
    events = []
    for line in resp.iter_lines():
        if line.startswith("data:"):
            chunk_count += 1
            events.append(line[:60])
            if chunk_count <= 5 or "done" in line:
                print(f"  Event [{chunk_count}]: {line}")

print(f"\n[OK] Stream test completed successfully! Total events received: {chunk_count}")

