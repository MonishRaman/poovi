# API v1

This document defines the initial frontend-to-backend contract for Poovi.

These endpoints are planned contracts only. They are not fully implemented yet.

## Base Path

```text
/api/v1
```

## Authentication

### Register User

```http
POST /api/v1/auth/register
```

Request

```json
{
  "name": "",
  "email": "",
  "password": ""
}
```

Response

```json
{
  "message": "User created",
  "user_id": "..."
}
```

## Memories

### Create Memory

```http
POST /api/v1/memories
```

Request

```json
{
  "title": "",
  "content": "",
  "category": ""
}
```

Response

```json
{
  "memory_id": "...",
  "status": "saved"
}
```

## Contract Notes

- The frontend should treat these as the source of truth for request and response shape.
- The backend can evolve implementation details later as long as the contract remains stable.
- Additional endpoints for goals, tasks, and session context can be added in future versions.