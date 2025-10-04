# TBD Project - Quick Reference

## Stack
- **Backend:** Django 5.1 + DRF (Python 3.13+)
- **Frontend:** Vue 3 + TypeScript + Vite (Node 22+)
- **Testing:** pytest, Vitest, Playwright

## Quick Start

```bash
./run.sh              # Dev mode: Backend :8000, Frontend :5173
./run.sh build        # Prod mode: Django serves Vue at :8000
```

**Important:** Use `nvm use 22` before frontend work

## Development Test Users

Load test users into your development database:
```bash
cd tbd_backend
source venv/bin/activate
python manage.py load_dev_users
```

**Credentials:**
| Email | Password | Role |
|-------|----------|------|
| `test@example.com` | `testpass123` | Regular user |
| `admin@example.com` | `adminpass123` | Superuser (admin access) |
| `demo@example.com` | `demopass123` | Regular user |

**Notes:**
- Command is idempotent (safe to run multiple times)
- Users only exist in development database
- Test fixtures use `testuser@example.com` / `testpass123`

## Testing Workflow

**During Development:**
```bash
cd tbd_frontend && npm test -- --watch
```

**Complete Validation:**
```bash
/test-all  # Runs backend + frontend + E2E
```

See `TESTING.md` for details.

## Architecture Notes

### Non-Obvious Behaviors

1. **Two Server Modes:**
   - Dev: Separate servers (CORS enabled, hot reload)
   - Prod: Django serves built Vue (single port, SPA routing)

2. **Route Handling:**
   - Django catch-all serves Vue's index.html for SPA routes
   - API routes (`/api/*`) bypass the catch-all
   - Admin routes (`/admin/*`) are preserved

3. **Test Organization:**
   - Backend uses pytest markers: `-m unit` or `-m integration`
   - Frontend E2E tests expect Django serving built Vue at :8000
   - E2E tests generate unique users to avoid conflicts

4. **Static Files:**
   - Vue builds to `tbd_frontend/dist`
   - Django serves from `STATIC_ROOT` in production
   - Configuration tested in `test_static_config.py`

## Common Tasks

```bash
# Manual server start
cd tbd_backend && source venv/bin/activate && python manage.py runserver
cd tbd_frontend && npm run dev

# Run specific tests
pytest -k "login"
npm test -- LoginView.spec.ts

# E2E testing (requires prod server)
npm run test:e2e:ui
```

# important-instruction-reminders
Do what has been asked; nothing more, nothing less.
NEVER create files unless they're absolutely necessary for achieving your goal.
ALWAYS prefer editing an existing file to creating a new one.
NEVER proactively create documentation files (*.md) or README files. Only create documentation files if explicitly requested by the User.
