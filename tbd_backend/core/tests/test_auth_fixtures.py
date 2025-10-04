"""
TDD Tests for User Fixtures

Test Coverage:
- Loading user fixtures from JSON file
- Fixture users can authenticate
- Fixture data integrity
"""
import pytest
from django.contrib.auth import get_user_model, authenticate
from django.core.management import call_command

User = get_user_model()


class TestUserFixtures:
    """Tests for user fixtures loading and usage."""

    def test_load_user_fixtures(self, db):
        """Test loading user fixtures from JSON file."""
        # Load fixtures
        call_command('loaddata', 'users.json')

        # Verify users were created
        assert User.objects.count() >= 3

    def test_fixture_user_can_authenticate(self, db):
        """Test fixture users can authenticate with their passwords."""
        # Load fixtures
        call_command('loaddata', 'users.json')

        # Test authenticating with fixture user
        # Note: Passwords in fixtures must be hashed
        user = authenticate(username='alice@example.com', password='alicepass123')
        assert user is not None
        assert user.email == 'alice@example.com'

    def test_fixture_users_have_correct_emails(self, db):
        """Test fixture users have expected email addresses."""
        call_command('loaddata', 'users.json')

        alice = User.objects.get(email='alice@example.com')
        bob = User.objects.get(email='bob@example.com')
        charlie = User.objects.get(email='charlie@example.com')

        assert alice.email == 'alice@example.com'
        assert bob.email == 'bob@example.com'
        assert charlie.email == 'charlie@example.com'

    def test_fixture_users_are_active(self, db):
        """Test fixture users are active by default."""
        call_command('loaddata', 'users.json')

        users = User.objects.all()
        for user in users:
            assert user.is_active is True

    def test_fixture_regular_users_not_staff(self, db):
        """Test fixture regular users are not staff or superuser."""
        call_command('loaddata', 'users.json')

        alice = User.objects.get(email='alice@example.com')
        bob = User.objects.get(email='bob@example.com')

        assert alice.is_staff is False
        assert alice.is_superuser is False
        assert bob.is_staff is False
        assert bob.is_superuser is False

    def test_fixture_admin_user_is_staff(self, db):
        """Test fixture admin user has staff and superuser privileges."""
        call_command('loaddata', 'users.json')

        admin = User.objects.get(email='admin@example.com')

        assert admin.is_staff is True
        assert admin.is_superuser is True
