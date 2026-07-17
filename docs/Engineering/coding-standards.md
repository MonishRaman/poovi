# Coding Standards

This document defines baseline engineering standards for the Poovi codebase.

## Branch Naming

Use clear, scoped branch names:

- `feature/auth`
- `feature/memory`
- `bugfix/login`

Recommended prefixes:

- `feature/` for new capabilities
- `bugfix/` for defect fixes
- `docs/` for documentation-only changes
- `chore/` for maintenance work

## Commit Format

Use Conventional Commit style with scope:

- `feat(auth): implement user registration`
- `fix(memory): resolve duplicate memory retrieval`
- `docs(api): update authentication endpoints`

Pattern:

```text
<type>(<scope>): <short summary>
```

Common commit types:

- `feat`
- `fix`
- `docs`
- `refactor`
- `test`
- `chore`

## API Conventions

Use versioned, resource-based endpoints:

- `/api/v1/auth`
- `/api/v1/users`
- `/api/v1/memories`

Guidelines:

- Keep endpoints lowercase.
- Use plural resource names where appropriate.
- Use nouns for resources and HTTP methods for actions.
- Keep response structures consistent across endpoints.

## Python Conventions

- Use `snake_case` for variables, functions, and module names.
- Use type hints in function signatures and important variables.
- Add docstrings for public functions and classes.
- Keep one clear responsibility per module.

Additional guidance:

- Prefer small, composable functions.
- Avoid business logic inside route handlers when a service layer exists.
- Keep schema, model, and service concerns separated.
