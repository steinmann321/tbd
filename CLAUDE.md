# TBD Project - Quick Start Guide

## Project Structure

### tbd_backend (Django)
Django REST API backend with TDD setup.

### tbd_frontend (Vue 3)
Vue 3 + TypeScript frontend with Vite and TDD setup.

## Starting the Project
### Prerequisites
- **Node.js 22+** (use nvm: `nvm use 22`)
- **Python 3.13+**

### Quick Start

**Option 1: Using run.sh**
```bash
./run.sh
```

**Option 2: Manual Start**

**Backend:**
```bash
cd tbd_backend
source venv/bin/activate
python manage.py runserver
# Runs on http://localhost:8000
```

**Frontend:**
```bash
cd tbd_frontend
nvm use 22
npm run dev
# Runs on http://localhost:5173
```

## Running Tests

### Backend
```bash
cd tbd_backend
source venv/bin/activate
pytest                    # Run all tests
pytest --cov             # With coverage
pytest --cov-report=html # HTML coverage report
```

### Frontend
```bash
cd tbd_frontend
npm test                 # Run tests
npm run test:ui         # Open test UI
npm run test:coverage   # Generate coverage
```

## URLs
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- Vue DevTools: http://localhost:5173/__devtools__/
