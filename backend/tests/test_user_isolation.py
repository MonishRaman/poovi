def test_cross_user_isolation(client, user_a, user_b):
    # 1. User A creates a conversation
    conv_a = client.post(
        "/api/v1/conversations",
        json={"title": "User A Private Chat"},
        headers=user_a["headers"],
    ).json()
    conv_a_id = conv_a["conversation_id"]

    # 2. User B tries to read User A's conversation -> 404
    get_conv_b = client.get(
        f"/api/v1/conversations/{conv_a_id}",
        headers=user_b["headers"],
    )
    assert get_conv_b.status_code == 404

    # 3. User B tries to delete User A's conversation -> 404
    del_conv_b = client.delete(
        f"/api/v1/conversations/{conv_a_id}",
        headers=user_b["headers"],
    )
    assert del_conv_b.status_code == 404

    # 4. User A creates a memory
    mem_a = client.post(
        "/api/v1/memories",
        json={"content": "User A secret memory", "category": "personal", "importance": 5},
        headers=user_a["headers"],
    ).json()
    mem_a_id = mem_a["id"]

    # 5. User B tries to read User A's memory -> 404
    get_mem_b = client.get(
        f"/api/v1/memories/{mem_a_id}",
        headers=user_b["headers"],
    )
    assert get_mem_b.status_code == 404

    # 6. User B lists memories -> does NOT see User A's memory
    list_mem_b = client.get(
        "/api/v1/memories",
        headers=user_b["headers"],
    ).json()
    assert all(m["id"] != mem_a_id for m in list_mem_b)

    # 7. User A creates a goal
    goal_a = client.post(
        "/api/v1/goals",
        json={"title": "User A Secret Goal", "category": "Career", "priority": "high"},
        headers=user_a["headers"],
    ).json()
    goal_a_id = goal_a["id"]

    # 8. User B tries to read User A's goal -> 404
    get_goal_b = client.get(
        f"/api/v1/goals/{goal_a_id}",
        headers=user_b["headers"],
    )
    assert get_goal_b.status_code == 404

    # 9. User A exports data -> contains their records
    export_a = client.get(
        "/api/v1/users/me/export",
        headers=user_a["headers"],
    )
    assert export_a.status_code == 200
    export_json = export_a.json()
    assert export_json["user"]["email"] == user_a["user"].email
    assert any(c["id"] == conv_a_id for c in export_json["conversations"])
    assert any(m["id"] == mem_a_id for m in export_json["memories"])
    assert any(g["id"] == goal_a_id for g in export_json["goals"])

