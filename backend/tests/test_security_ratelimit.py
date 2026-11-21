def test_rate_limiting_enforcement(client):
    # Route limit for login is 10 requests per 60 seconds
    responses = []
    for _ in range(12):
        res = client.post(
            "/api/v1/auth/login",
            json={"email": "ratelimit_probe@test.com", "password": "DummyPassword123!"},
        )
        responses.append(res.status_code)

    # At least one of the 11th or 12th requests must be throttled with 429
    assert 429 in responses, f"Expected 429 in responses, got: {responses}"

