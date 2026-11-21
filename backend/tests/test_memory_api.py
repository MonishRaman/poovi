def test_memory_lifecycle(client, user_a, user_b):
    # 1. Create Memory
    create_res = client.post(
        "/api/v1/memories",
        json={
            "content": "User prefers concise architectural diagrams and code examples.",
            "category": "preference",
            "importance_score": 4,
        },
        headers=user_a["headers"],
    )
    assert create_res.status_code == 200, create_res.text
    mem = create_res.json()
    mem_id = mem["id"]
    assert mem["content"] == "User prefers concise architectural diagrams and code examples."

    # 2. List Memories
    list_res = client.get("/api/v1/memories", headers=user_a["headers"])
    assert list_res.status_code == 200
    assert any(m["id"] == mem_id for m in list_res.json())

    # 3. Get Memory
    get_res = client.get(f"/api/v1/memories/{mem_id}", headers=user_a["headers"])
    assert get_res.status_code == 200

    # 4. Update Memory
    update_res = client.put(
        f"/api/v1/memories/{mem_id}",
        json={"importance_score": 5, "content": "Updated memory: strict concise code only."},
        headers=user_a["headers"],
    )
    assert update_res.status_code == 200
    assert update_res.json()["importance_score"] == 5

    # 5. Delete Memory
    del_res = client.delete(f"/api/v1/memories/{mem_id}", headers=user_a["headers"])
    assert del_res.status_code == 200

    # 6. Verify Deleted
    assert client.get(f"/api/v1/memories/{mem_id}", headers=user_a["headers"]).status_code == 404

