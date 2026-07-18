# Poovi

Poovi is a personal intelligence platform that helps people organize their goals, remember important context, and stay focused on progress.

## What this repo contains

- `backend/` - Python backend and API surface
- `frontend/web/` - React + TypeScript + Vite frontend
- `docs/` - product, architecture, roadmap, and design notes
- `scripts/` - project automation scripts

## Current product direction

Poovi is being shaped as an AI companion that remembers a user's journey and helps them achieve goals over time.

## Tech stack

- Frontend: React, TypeScript, Vite, React Router
- Backend: Python, FastAPI-style app structure
- Docs: Markdown-based product and engineering notes

## Running the app

Frontend:

```bash
cd frontend/web
npm install
npm run dev
```

Backend:

```bash
cd backend
python -m uvicorn app.main:app --reload
```

## Project layout

The frontend currently includes:

- `src/pages/` for route-level screens
- `src/components/` for shared UI pieces
- `src/router/` for application routes

The backend currently includes:

- `app/api/` for HTTP endpoints
- `app/models/` for data models
- `app/schemas/` for request and response contracts
- `app/services/` for business logic

Shared model fields like `id`, `created_at`, and `updated_at` are defined once in a base model and inherited by concrete entities such as `User`.

## Notes

This repository is still in active build-out. The docs folder is intended to capture product decisions, implementation notes, and future roadmap items as the app grows.