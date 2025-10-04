# Testing Quick Reference

## Two-Step Workflow

### Step 1: During Development
**Fast, focused, continuous feedback**

```bash
cd tbd_frontend
npm test -- --watch
```

- Auto-runs tests when you save files
- Instant feedback (< 1 second)
- Only tests what changed
- Keep this running while coding

**Alternative (Backend):**
```bash
cd tbd_backend
source venv/bin/activate
pytest authentication/tests/test_views.py  # Specific file
pytest -k "login"                          # By keyword
```

### Step 2: Complete Validation (On Demand)
**Run when YOU decide - typically before commits/PRs**

```bash
/test-all
```

This runs EVERYTHING:
- ✅ All backend tests (pytest)
- ✅ All frontend unit tests (Vitest)
- ✅ All E2E tests (Playwright)

**You decide when to run this.** Not automatic, not on every change.

## Test Suite Overview

| Test Type | Tool | Count | Speed |
|-----------|------|-------|-------|
| **Backend** | pytest | 91 | ~5s |
| **Frontend** | Vitest | 29 | ~3s |
| **E2E** | Playwright | 2 files | ~30s |
| **TOTAL** | `/test-all` | 120+ | ~60s |

## The Philosophy

**Step 1 (Watch Mode):**
- Runs constantly while you code
- Tests only what you're working on
- Catches bugs in seconds

**Step 2 (/test-all):**
- Runs on YOUR command only
- Tests the entire system
- Final validation before shipping

## Manual Test Control

If you need to run specific test suites:

```bash
# Backend only
cd tbd_backend && source venv/bin/activate && pytest

# Frontend only
cd tbd_frontend && npm test

# E2E only
cd tbd_frontend && npm run test:e2e:ui
```

## Common Commands

```bash
# Step 1: While coding
npm test -- --watch

# Step 2: When ready to validate
/test-all

# Specific file
npm test -- LoginView.spec.ts
pytest authentication/tests/test_views.py

# By keyword
pytest -k "login"
```
