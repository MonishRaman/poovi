def test_goals_and_planner_flow(client, user_a, user_b):
    # 1. Create Goal
    create_res = client.post(
        "/api/v1/goals",
        json={
            "title": "Master Cloud Distributed Systems",
            "description": "Learn Kubernetes, Raft, and CAP theorem",
            "category": "Career",
            "priority": "high",
            "progress": 10,
        },
        headers=user_a["headers"],
    )
    assert create_res.status_code == 201, create_res.text
    goal = create_res.json()
    goal_id = goal["id"]
    assert goal["title"] == "Master Cloud Distributed Systems"

    # 2. Get Goal
    get_res = client.get(
        f"/api/v1/goals/{goal_id}",
        headers=user_a["headers"],
    )
    assert get_res.status_code == 200
    assert get_res.json()["priority"] == "high"

    # 3. Update Goal Progress
    patch_res = client.patch(
        f"/api/v1/goals/{goal_id}",
        json={"progress": 25, "status": "In Progress"},
        headers=user_a["headers"],
    )
    assert patch_res.status_code == 200
    assert patch_res.json()["progress"] == 25

    # 4. Generate AI Plan
    plan_res = client.post(
        f"/api/v1/planner/{goal_id}",
        headers=user_a["headers"],
    )
    assert plan_res.status_code == 200, plan_res.text
    plan_data = plan_res.json()
    assert plan_data["goal_id"] == goal_id
    assert "milestones" in plan_data

    # 5. List Plans
    plans_list = client.get(
        "/api/v1/planner",
        headers=user_a["headers"],
    ).json()
    assert len(plans_list) > 0

    # 6. If milestones and tasks exist, test toggling task
    if plan_data["milestones"] and plan_data["milestones"][0].get("tasks"):
        task_id = plan_data["milestones"][0]["tasks"][0]["id"]

        # User B cannot update User A's task -> 403 Forbidden
        bad_task_update = client.patch(
            f"/api/v1/planner/tasks/{task_id}",
            json={"completed": True},
            headers=user_b["headers"],
        )
        assert bad_task_update.status_code == 403

        # User A updates their task
        task_update = client.patch(
            f"/api/v1/planner/tasks/{task_id}",
            json={"completed": True},
            headers=user_a["headers"],
        )
        assert task_update.status_code == 200
        assert task_update.json()["completed"] is True

    # 7. Delete Goal
    del_res = client.delete(
        f"/api/v1/goals/{goal_id}",
        headers=user_a["headers"],
    )
    assert del_res.status_code == 200

    # 8. Verify Goal is deleted
    assert client.get(f"/api/v1/goals/{goal_id}", headers=user_a["headers"]).status_code == 404

