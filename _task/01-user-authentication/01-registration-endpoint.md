# Task: Backend User Registration Endpoint

**Epic:** 01-user-authentication
**Task ID:** 01-01
**Status:** Not Started
**Priority:** High
**Estimated Effort:** 2-3 hours

---

## Title
Implement Django REST API endpoint for user registration with email/password

## Description
Create a registration endpoint that allows new users to create accounts using email and password. The endpoint must validate input, prevent duplicate emails, enforce password requirements, and integrate with the existing Custom User model and authentication system.

## Functional Requirements

### Registration Endpoint Specification

**Endpoint:** `POST /api/auth/register/`
**Authentication:** Not required (public endpoint)

**Request Body:**
```json
{
  "email": "newuser@example.com",
  "password": "securepass123",
  "password_confirm": "securepass123",
  "first_name": "John",
  "last_name": "Doe"
}
```

**Validation Rules:**
1. **Email:**
   - Required field
   - Must be valid email format
   - Must be unique (not already registered)
   - Case-insensitive (normalized to lowercase domain)

2. **Password:**
   - Required field
   - Minimum 8 characters
   - Must contain at least one letter
   - Must contain at least one number
   - password and password_confirm must match

3. **First Name / Last Name:**
   - Optional fields
   - Max 150 characters each

**Success Response (201 Created):**
```json
{
  "message": "Registration successful",
  "user": {
    "id": 5,
    "email": "newuser@example.com",
    "is_staff": false,
    "is_active": true
  }
}
```

**Error Responses:**

**400 Bad Request** - Validation errors:
```json
{
  "email": ["This email is already registered"],
  "password": ["Password must be at least 8 characters"],
  "password_confirm": ["Passwords do not match"]
}
```

**400 Bad Request** - Missing required fields:
```json
{
  "email": ["This field is required"],
  "password": ["This field is required"]
}
```

### Business Logic

1. **Email Normalization:**
   - Convert email domain to lowercase
   - Preserve local part case sensitivity
   - Use Django's BaseUserManager.normalize_email()

2. **Password Security:**
   - Hash password using Django's password hasher (PBKDF2)
   - Never store plain text passwords
   - Validate strength before hashing

3. **User Creation:**
   - Create user with is_active=True (active by default)
   - Set email as username field (existing User model behavior)
   - Set first_name and last_name if provided

4. **Automatic Login:**
   - Do NOT automatically log in after registration
   - User must explicitly login after registration
   - This allows email verification in future

## Acceptance Criteria

### API Implementation
- [ ] Registration endpoint created at POST /api/auth/register/
- [ ] Endpoint accessible without authentication
- [ ] Endpoint registered in config/urls.py

### Serializer
- [ ] RegistrationSerializer created in core/serializers.py
- [ ] Email validation (format, uniqueness)
- [ ] Password validation (length, strength)
- [ ] Password confirmation matching
- [ ] First name / last name optional fields
- [ ] Custom error messages for each validation

### View Logic
- [ ] RegistrationView (APIView) created in core/views.py
- [ ] POST method handles registration
- [ ] Email normalized before user creation
- [ ] Password hashed before storage
- [ ] Returns 201 Created on success
- [ ] Returns 400 Bad Request with errors on failure
- [ ] User data serialized with UserSerializer on success

### Data Integrity
- [ ] Cannot register with existing email (case-insensitive)
- [ ] Cannot register with weak password
- [ ] Cannot register without email
- [ ] Cannot register without password
- [ ] Passwords must match
- [ ] User created with correct attributes

### Security
- [ ] Passwords never returned in responses
- [ ] SQL injection prevented (using ORM)
- [ ] XSS prevented (using DRF serializers)
- [ ] Rate limiting considered (document for future)

## Dependencies

**Depends on:**
- Existing User model (core/models.py) - EXISTS
- Existing CustomUserManager (core/models.py) - EXISTS
- Existing UserSerializer (core/serializers.py) - EXISTS

**Enables:**
- All frontend authentication tasks (02-08)

## Existing Components Used

### Django & DRF
- `rest_framework.views.APIView` - Base view class
- `rest_framework.serializers.Serializer` - Registration serializer base
- `rest_framework.response.Response` - API responses
- `rest_framework import status` - HTTP status codes
- `django.contrib.auth.get_user_model()` - Get User model
- `django.contrib.auth.models.BaseUserManager` - Email normalization

### Existing Project Components
- Custom User model with email authentication
- CustomUserManager.create_user() method
- UserSerializer for user data output
- Existing test infrastructure (pytest-django)

## Authorization Rules

### Public Access
- **Registration endpoint is public** - no authentication required
- Anyone can create a new account
- No invitation system required (for now)

### Data Access
- Newly created user can only access their own data
- User isolation enforced from first login
- No admin approval required (self-registration)

### Rate Limiting (Future Enhancement)
- Consider rate limiting registration endpoint
- Prevent abuse / spam accounts
- Document for future implementation

## Tests

### Unit Tests (tbd_backend/core/tests/test_registration_endpoint.py)

**Test Registration Serializer:**
- `test_valid_registration_data`
  - Valid email, password, password_confirm
  - Assert serializer.is_valid() == True

- `test_invalid_email_format`
  - Email: "notanemail"
  - Assert validation error for email field

- `test_duplicate_email_rejected`
  - Create user with email
  - Attempt registration with same email
  - Assert validation error: "This email is already registered"

- `test_password_too_short`
  - Password: "short"
  - Assert validation error: minimum 8 characters

- `test_password_no_number`
  - Password: "onlyletters"
  - Assert validation error: must contain number

- `test_password_no_letter`
  - Password: "12345678"
  - Assert validation error: must contain letter

- `test_password_mismatch`
  - Password: "password123"
  - Password_confirm: "different123"
  - Assert validation error: passwords do not match

- `test_missing_email`
  - Omit email field
  - Assert validation error: required field

- `test_missing_password`
  - Omit password field
  - Assert validation error: required field

**Test Registration View:**
- `test_successful_registration`
  - POST valid registration data
  - Assert 201 Created
  - Assert user created in database
  - Assert response contains user data

- `test_registration_with_optional_fields`
  - POST with first_name and last_name
  - Assert user created with names

- `test_registration_normalizes_email`
  - POST email: "User@EXAMPLE.COM"
  - Assert stored as: "User@example.com"

- `test_registration_hashes_password`
  - POST password: "mypassword123"
  - Retrieve user from database
  - Assert password is hashed (starts with "pbkdf2_sha256$")
  - Assert can authenticate with original password

- `test_registration_does_not_auto_login`
  - POST registration data
  - Check request.user.is_authenticated
  - Assert False (no automatic login)

- `test_duplicate_email_returns_400`
  - Create existing user
  - POST registration with same email
  - Assert 400 Bad Request
  - Assert error message

- `test_weak_password_returns_400`
  - POST with weak password
  - Assert 400 Bad Request
  - Assert validation error

- `test_missing_fields_returns_400`
  - POST without email or password
  - Assert 400 Bad Request
  - Assert field errors

**Test Integration:**
- `test_register_then_login_flow`
  - POST registration
  - POST login with same credentials
  - Assert both succeed

- `test_cannot_register_twice_with_same_email`
  - POST registration (success)
  - POST registration again with same email
  - Assert second attempt fails with 400

### Test Data Setup
Use `model-bakery` for dynamic users:
```python
from model_bakery import baker
from core.models import User

def test_duplicate_email():
    # Create existing user
    baker.make(User, email="existing@example.com")

    # Attempt registration
    response = client.post('/api/auth/register/', {
        'email': 'existing@example.com',
        'password': 'testpass123',
        'password_confirm': 'testpass123'
    })

    assert response.status_code == 400
    assert 'email' in response.data
```

### Coverage Target
- 100% coverage of RegistrationSerializer
- 100% coverage of RegistrationView
- All validation paths tested
- All error conditions tested

---

## Implementation Notes

### Registration Serializer Structure
```python
class RegistrationSerializer(serializers.Serializer):
    email = serializers.EmailField(...)
    password = serializers.CharField(...)
    password_confirm = serializers.CharField(...)
    first_name = serializers.CharField(required=False, ...)
    last_name = serializers.CharField(required=False, ...)

    def validate_email(self, value):
        # Check uniqueness (case-insensitive)
        pass

    def validate_password(self, value):
        # Check strength requirements
        pass

    def validate(self, attrs):
        # Check password confirmation match
        pass
```

### Password Validation
Use Django's built-in validators:
```python
from django.contrib.auth.password_validation import validate_password

def validate_password_field(self, value):
    # Use Django's validators + custom rules
    validate_password(value)
    # Add custom: at least one number, one letter
```

### Email Uniqueness Check (Case-Insensitive)
```python
from django.contrib.auth import get_user_model

def validate_email(self, value):
    User = get_user_model()
    email_normalized = BaseUserManager.normalize_email(value)
    if User.objects.filter(email__iexact=email_normalized).exists():
        raise serializers.ValidationError("This email is already registered")
    return email_normalized
```

### User Creation in View
```python
def post(self, request):
    serializer = RegistrationSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=400)

    User = get_user_model()
    user = User.objects.create_user(
        email=serializer.validated_data['email'],
        password=serializer.validated_data['password'],
        first_name=serializer.validated_data.get('first_name', ''),
        last_name=serializer.validated_data.get('last_name', '')
    )

    return Response({
        'message': 'Registration successful',
        'user': UserSerializer(user).data
    }, status=201)
```

---

## Definition of Done
- [ ] RegistrationSerializer implemented with all validations
- [ ] RegistrationView implemented
- [ ] Endpoint registered in URLs
- [ ] All unit tests pass (15+ tests)
- [ ] Integration tests pass
- [ ] Test coverage ≥ 80%
- [ ] Can register via curl/Postman
- [ ] Cannot register duplicate email
- [ ] Cannot register weak password
- [ ] Passwords are hashed
- [ ] Documentation updated (docstrings)
