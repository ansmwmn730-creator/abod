import os
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model


class Command(BaseCommand):

    def handle(self, *args, **kwargs):

        User = get_user_model()

        username = "demo_user"
        email = os.environ.get("DEMO_EMAIL")
        password = os.environ.get("DEMO_PASSWORD")

        if not email or not password:
            raise ValueError("Demo credentials are missing")

        if not User.objects.filter(username=username).exists():

            User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            self.stdout.write(
                self.style.SUCCESS("Demo account created")
            )
        else:
            self.stdout.write("Demo account already exists")