# TBD Project

## Stack
Django 5.1 + DRF | Vue 3 + TypeScript + Vite | pytest, Vitest, Playwright

**Requirements:** Python 3.13+ | Node 22+ (`nvm use 22`)

## Quick Start

**Development Mode** (separate servers):
```bash
# Terminal 1: Django backend
cd tbd_backend
source venv/bin/activate
python manage.py runserver

# Terminal 2: Vue frontend
cd tbd_frontend
nvm use 22  # IMPORTANT: Use Node 22+ before running Vite
npm run dev
```

**Production Mode** (Django serves built Vue):
```bash
# Build frontend
cd tbd_frontend
nvm use 22  # IMPORTANT: Use Node 22+ before building
npm run build

# Serve with Django
cd ../tbd_backend
source venv/bin/activate
python manage.py runserver
```

**⚠️ Node.js Version:** Vite 7 requires Node.js 20.19+ or 22.12+. Always run `nvm use 22` before building to avoid build errors. Each new shell session resets to the default Node version.

**Test users:** `python manage.py load_dev_users`
- `test@example.com` / `testpass123`
- `admin@example.com` / `adminpass123` (superuser)

**Testing:** `npm test -- --watch` (dev) | `/test-all` (full suite)

## How to Run the Application

**Development Mode** (recommended for development):
- Run two separate servers: Django backend on :8000, Vite dev server on :5173
- Frontend uses CORS to communicate with backend API
- Hot module replacement (HMR) for instant Vue updates
- Commands shown in Quick Start section above

**Production Mode** (for testing production builds):
- Build Vue frontend with `npm run build` (outputs to `tbd_frontend/dist`)
- Django serves the built static files at :8000
- Single server, no CORS needed
- Commands shown in Quick Start section above

## Non-Obvious Architecture

**Dual Server Modes:**
- Dev: Separate servers, CORS enabled, HMR active
- Prod: Django serves built Vue from `dist/`, SPA routing via catch-all

**Route Handling:**
- `/api/*` → Django API (bypasses catch-all)
- `/admin/*` → Django admin (bypasses catch-all)
- `/*` → Vue SPA (Django catch-all serves index.html)

**Test Setup:**
- Backend: pytest markers `-m unit` / `-m integration`
- E2E: Requires Django serving built Vue at :8000
- E2E tests auto-generate unique users (no conflicts)

**Static Files:**
- Vue builds to `tbd_frontend/dist`
- Django serves from `STATIC_ROOT` in prod
- Config validated in `test_static_config.py`

# important-instruction-reminders
Do what has been asked; nothing more, nothing less.
NEVER create files unless absolutely necessary.
ALWAYS prefer editing existing files over creating new ones.
NEVER proactively create documentation files (*.md) unless explicitly requested.
