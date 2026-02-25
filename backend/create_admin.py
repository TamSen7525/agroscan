import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'agroscan.settings')
django.setup()

from users.models import User

email = 'admin@agroscan.ru'
password = 'admin'

if not User.objects.filter(email=email).exists():
    User.objects.create_superuser(email=email, password=password)
    print(f"Superuser created: {email} / {password}")
else:
    print(f"Superuser {email} already exists.")
