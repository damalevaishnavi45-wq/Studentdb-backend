import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create the initial Render administrator from bootstrap environment variables."

    def handle(self, *args, **options):
        required_variables = (
            "BOOTSTRAP_ADMIN_USERNAME",
            "BOOTSTRAP_ADMIN_EMAIL",
            "BOOTSTRAP_ADMIN_PASSWORD",
        )
        values = {name: os.environ.get(name) for name in required_variables}
        missing_variables = [
            name for name, value in values.items() if not value
        ]
        if missing_variables:
            self.stdout.write(
                self.style.WARNING(
                    "Bootstrap skipped: one or more required environment "
                    "variables are missing."
                )
            )
            return

        username = values["BOOTSTRAP_ADMIN_USERNAME"]
        email = values["BOOTSTRAP_ADMIN_EMAIL"]
        password = values["BOOTSTRAP_ADMIN_PASSWORD"]
        user_model = get_user_model()

        if user_model.objects.filter(username=username).exists():
            self.stdout.write(
                self.style.WARNING(
                    "Bootstrap skipped: the administrator account already "
                    "exists; no changes were made."
                )
            )
            return

        user_model.objects.create_superuser(
            username=username,
            email=email,
            password=password,
        )
        self.stdout.write(
            self.style.SUCCESS(f"Superuser '{username}' created successfully.")
        )
