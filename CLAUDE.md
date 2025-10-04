# TBD Project

## Stack
Django 5.1 + DRF | Vue 3 + TypeScript + Vite | pytest, Vitest, Playwright

**Requirements:** Python 3.13+ | Node 22+ (`nvm use 22`)

## Quick Start

```bash
./run.sh              # Dev: Backend :8000, Frontend :5173
./run.sh build        # Prod: Django serves Vue at :8000
```

**Test users:** `python manage.py load_dev_users`
- `test@example.com` / `testpass123`
- `admin@example.com` / `adminpass123` (superuser)

**Testing:** `npm test -- --watch` (dev) | `/test-all` (full suite)

## Non-Obvious Architecture

**Dual Server Modes:**
- Dev: Separate servers, CORS enabled
- Prod: Django serves built Vue, SPA routing via catch-all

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
