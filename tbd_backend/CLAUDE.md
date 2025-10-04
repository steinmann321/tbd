# Backend Tech Stack Overview

## Framework & Language
- **Django 4.2.23** - High-level Python web framework
- **Python 3.13.1** - Programming language

## Test-Driven Development (TDD) Stack

### Testing Framework
- **pytest 7.4.3** - Modern Python testing framework
- **pytest-django 4.11.1** - Django plugin for pytest
- **pytest-mock 3.15.1** - Thin-wrapper around mock for pytest

### Code Coverage
- **pytest-cov 4.1.0** - Coverage plugin for pytest
- **coverage[toml] 7.8.2** - Code coverage measurement tool
  - Configured to exclude: migrations, tests, manage.py, venv
  - Reports: terminal (missing lines), HTML, XML

### Test Data & Fixtures
- **factory-boy 3.3.3** - Test fixtures replacement using factory pattern
- **model-bakery 1.20.5** - Smart fixtures for Django models
- **faker 37.3.0** - Fake data generation for tests

## Testing Configuration

### pytest.ini
- Django settings module: `config.settings`
- Test discovery patterns: `tests.py`, `test_*.py`, `*_tests.py`
- Coverage reports: terminal, HTML, XML
- Custom markers: `slow`, `integration`, `unit`

### pyproject.toml
- Coverage source configuration
- Exclusion patterns for coverage
- Test path configuration

### conftest.py
- Database access for all tests (auto-use fixture)
- API client fixtures (authenticated & unauthenticated)
- Shared test utilities and fixtures

## TDD Workflow

### Running Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov

# Run specific test types
pytest -m unit          # Unit tests only
pytest -m integration   # Integration tests only
pytest -m "not slow"    # Exclude slow tests

# Run with different verbosity
pytest -v              # Verbose
pytest -vv             # Extra verbose
pytest -q              # Quiet
```

### Coverage Reports
```bash
# Generate HTML coverage report
pytest --cov --cov-report=html
open htmlcov/index.html

# Terminal report with missing lines
pytest --cov --cov-report=term-missing
```

### TDD Best Practices
1. **Red-Green-Refactor Cycle**
   - Write failing test first (Red)
   - Write minimal code to pass (Green)
   - Refactor while keeping tests green

2. **Test Organization**
   - Unit tests: Test individual functions/methods
   - Integration tests: Test component interactions
   - Mark slow tests appropriately

3. **Fixtures & Test Data**
   - Use `model-bakery` for simple model instances
   - Use `factory-boy` for complex test data with relationships
   - Use `faker` for realistic fake data

4. **API Testing**
   - Use `api_client` fixture for unauthenticated requests
   - Use `authenticated_client` for authenticated requests
   - Test all HTTP methods, status codes, and response data

## Database
- **SQLite** - Development database (db.sqlite3)

## Project Structure
```
tbd_backend/
├── config/          # Django settings and configuration
├── core/            # Core application
├── manage.py        # Django management script
├── pytest.ini       # Pytest configuration
├── pyproject.toml   # Coverage and tool configuration
├── conftest.py      # Shared test fixtures
└── venv/            # Virtual environment
```

## Development Commands
```bash
# Activate virtual environment
source venv/bin/activate

# Run development server
python manage.py runserver

# Run migrations
python manage.py migrate

# Create migrations
python manage.py makemigrations

# Run tests
pytest

# Run tests with coverage
pytest --cov

# Open coverage report
open htmlcov/index.html
```

## TDD Development Workflow Example
```bash
# 1. Write a failing test
# test_models.py
def test_user_full_name():
    user = baker.make(User, first_name="John", last_name="Doe")
    assert user.full_name == "John Doe"  # This will fail

# 2. Run test (should fail - RED)
pytest test_models.py::test_user_full_name

# 3. Implement minimal code
# models.py
class User(models.Model):
    # ... existing fields ...
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

# 4. Run test again (should pass - GREEN)
pytest test_models.py::test_user_full_name

# 5. Refactor if needed while keeping tests green
```
