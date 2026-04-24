import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_project.settings')
django.setup()

from django.contrib.auth.models import User

username = 'admin'
password = 'password123'

user, created = User.objects.get_or_create(username=username)
user.set_password(password)
user.is_staff = True
user.is_superuser = True
user.save()

if created:
    print(f"Created new superuser: {username}")
else:
    print(f"Updated password for existing user: {username}")
