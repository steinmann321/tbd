# TBD Project - Quick Start Guide

## Project Structure

### tbd_backend (Django)
Django REST API backend with TDD setup. Serves the Vue frontend in production mode.

### tbd_frontend (Vue 3)
Vue 3 + TypeScript frontend with Vite and TDD setup.

## Starting the Project

### Prerequisites
- **Node.js 22+** (use nvm: `nvm use 22`)
- **Python 3.13+**

### Quick Start

**Development Mode (Separate Servers):**
```bash
./run.sh              # or ./run.sh dev
```
- Backend API: http://localhost:8000
- Frontend: http://localhost:5173 (hot reload enabled)

**Production Mode (Django serves Vue):**
```bash
./run.sh build        # Build Vue and start production server
# or
./run.sh prod         # Use existing build
```
- Full app: http://localhost:8000 (Django serves built Vue)

### Manual Start

**Development (Backend only):**
```bash
cd tbd_backend
source venv/bin/activate
python manage.py runserver
# API: http://localhost:8000/api/health/
```

**Development (Frontend only):**
```bash
cd tbd_frontend
nvm use 22
npm run dev
# Frontend: http://localhost:5173
```

## Running Tests

### Backend Tests
```bash
cd tbd_backend
source venv/bin/activate

# Run all tests
pytest

# Run with coverage
pytest --cov

# Run specific test types
pytest -m unit          # Unit tests only
pytest -m integration   # Integration tests only

# Test frontend integration
pytest core/tests/test_frontend_serving.py -v
pytest core/tests/test_static_config.py -v
```

### Frontend Tests
```bash
cd tbd_frontend
npm test                 # Run tests
npm run test:ui         # Open test UI
npm run test:coverage   # Generate coverage
```

## Architecture

### Development vs Production

**Development Mode:**
- Vue dev server on :5173 (hot reload)
- Django API on :8000
- CORS enabled for cross-origin requests

**Production Mode:**
- Django serves Vue's built static files
- Single server on :8000
- SPA routing handled by Django catch-all

### URL Structure

**Development:**
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000/api/
- Admin: http://localhost:8000/admin/

**Production:**
- Everything: http://localhost:8000
- API: http://localhost:8000/api/
- Admin: http://localhost:8000/admin/
- Vue routes: All other paths (/, /about, etc.)

## Testing Integration

The project includes comprehensive tests to verify Django correctly serves the Vue frontend:

**Configuration Tests** (`test_static_config.py`):
- Verify static file paths are correctly configured
- Check Vue build artifacts exist
- Validate CORS and template settings

**Integration Tests** (`test_frontend_serving.py`):
- Verify Django serves Vue's index.html
- Test SPA routing (all routes serve index.html)
- Ensure API routes are not caught by SPA fallback
- Confirm admin routes are preserved
