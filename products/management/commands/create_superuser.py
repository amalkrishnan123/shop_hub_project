from django.core.management.base import BaseCommand
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = 'Create a superuser with predefined credentials'

    def handle(self, *args, **kwargs):
        username = 'admin'
        email = 'admin@shophub.com'
        password = 'admin123'
        
        if not User.objects.filter(username=username).exists():
            User.objects.create_superuser(username=username, email=email, password=password)
            self.stdout.write(self.style.SUCCESS(f'Superuser created successfully!'))
            self.stdout.write(f'Username: {username}')
            self.stdout.write(f'Password: {password}')
        else:
            self.stdout.write(self.style.WARNING('Superuser already exists!'))
