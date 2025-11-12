Guardian Angel v3 - Complete package
-----------------------------------
This package is simplified and should run locally (SQLite). It uses whitenoise for static files.

Quick start (local):
1) python -m venv venv
2) source venv/bin/activate
3) pip install -r requirements.txt
4) export SECRET_KEY='your-secret'; export DEBUG='True'; export ALLOWED_HOSTS='localhost,127.0.0.1'
5) python manage.py migrate
6) python manage.py loaddata core/fixtures/fake_lawyers.json
7) python manage.py createsuperuser
8) python manage.py collectstatic --noinput
9) python manage.py runserver

Render production:
- Start command: gunicorn guardian_angel.wsgi:application --bind 0.0.0.0:$PORT
- Set env vars: SECRET_KEY, DEBUG=False, ALLOWED_HOSTS, EMAIL_HOST, EMAIL_PORT, EMAIL_HOST_USER, EMAIL_HOST_PASSWORD, EMAIL_USE_TLS, DEFAULT_FROM_EMAIL

Notes:
- Registration forms use Django's UserCreationForm (password + confirmation once).
- Home shows real lawyers if present, otherwise shows fake fixture lawyers and built-in fallbacks.
- Replace static/core/logo.png with your logo file.
