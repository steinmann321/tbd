"""
Management command to load development test users.
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()


class Command(BaseCommand):
    help = 'Load test users for development'

    def handle(self, *args, **options):
        """Create development test users."""

        test_users = [
            {
                'email': 'test@example.com',
                'password': 'testpass123',
                'first_name': 'Test',
                'last_name': 'User',
            },
            {
                'email': 'admin@example.com',
                'password': 'adminpass123',
                'first_name': 'Admin',
                'last_name': 'User',
                'is_staff': True,
                'is_superuser': True,
            },
            {
                'email': 'demo@example.com',
                'password': 'demopass123',
                'first_name': 'Demo',
                'last_name': 'User',
            },
        ]

        created_count = 0
        skipped_count = 0

        for user_data in test_users:
            email = user_data.pop('email')
            password = user_data.pop('password')
            is_superuser = user_data.pop('is_superuser', False)

            if User.objects.filter(email=email).exists():
                self.stdout.write(
                    self.style.WARNING(f'User {email} already exists, skipping')
                )
                skipped_count += 1
                continue

            if is_superuser:
                user = User.objects.create_superuser(email=email, password=password, **user_data)
                self.stdout.write(
                    self.style.SUCCESS(f'Created superuser: {email}')
                )
            else:
                user = User.objects.create_user(email=email, password=password, **user_data)
                self.stdout.write(
                    self.style.SUCCESS(f'Created user: {email}')
                )

            created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'\nSummary: {created_count} users created, {skipped_count} skipped'
            )
        )

        if created_count > 0:
            self.stdout.write('\nTest user credentials:')
            self.stdout.write('  test@example.com / testpass123')
            self.stdout.write('  admin@example.com / adminpass123 (superuser)')
            self.stdout.write('  demo@example.com / demopass123')
