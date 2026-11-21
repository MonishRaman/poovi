from fastapi.testclient import TestClient
from app.main import app
from app.database.session import SessionLocal
from app.repositories.user_repository import UserRepository
from app.security.jwt import create_access_token

client = TestClient(app)

db = SessionLocal()
try:
    user = UserRepository.get_by_email(db, "monish@gmail.com")
    assert user is not None, "User monish@gmail.com not found"
    token = create_access_token(data={"sub": str(user.id)})
finally:
    db.close()

headers = {"Authorization": f"Bearer {token}"}
payload = {
    "message": "What are the four necessary conditions for deadlock according to my notes?"
}

print("Testing POST /api/v1/chat ...")
response = client.post("/api/v1/chat", json=payload, headers=headers)
print("Status Code:", response.status_code)
data = response.json()
print("Conversation ID:", data.get("conversation_id"))
print("Sources count:", len(data.get("sources", [])))
for s in data.get("sources", []):
    print("  - Source:", s)
print("\nResponse preview:\n", data.get("response")[:300], "...")
