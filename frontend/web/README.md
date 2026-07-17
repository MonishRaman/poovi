# Poovi Web

This is the frontend for Poovi, built with React, TypeScript, Vite, and React Router.

## Purpose

The web app presents Poovi's landing page and route structure for the main product experience.

## Scripts

```bash
npm run dev
npm run build
npm run preview
npm run lint
```

## Structure

- `src/pages/` - route-level pages like landing, dashboard, login, and not found
- `src/router/` - app routing
- `src/components/` - shared UI, layout, and common building blocks

## Notes

The app currently renders the landing page at `/` and navigates to `/dashboard` from the main call to action.
