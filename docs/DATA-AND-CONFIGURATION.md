# Entered data and configuration

Normal setup installs dependencies and applies database migrations. It does not seed fixed users, subjects, courses, lessons or videos. The sign-in email and password fields start blank. On a fresh local installation, run `backend/.venv/Scripts/python.exe backend/manage.py create_local_account` to enter the account's email, name, role, institution and campus. Passwords are entered securely or generated randomly and hashed by Django. The command refuses to replace existing accounts and is disabled in production.

Existing course names, student records, video URLs, submissions and results are database records maintained through the authorized application workflows. The YouTube player validates a saved video URL and derives its embed URL; it does not select a subject-specific hardcoded video. No credential or provider API key is included in frontend code or the release archive.

Development reads DJANGO_SECRET_KEY from the process environment. If absent in debug development only, it generates a per-installation private backend/.local-secret-key, reused by later local processes. This file is excluded from Git, Docker context and the release ZIP. Production and non-debug installations must supply DJANGO_SECRET_KEY. Changing the signing key invalidates prior local sessions; user passwords and learning data remain unchanged.

Explicit seed_demo/seed_features commands and automated test fixtures still contain labelled sample data for deliberate developer testing. Normal setup does not call them. Roles, feature identifiers, URL validation rules and provider endpoint formats are application contracts; learning/business records come from entered data and configuration.
