"""Create an operator-specified local account; production uses institution SSO."""
import getpass
import secrets
from django.conf import settings
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.core.validators import validate_email
from django.db import transaction
from lms.models import Profile
from lms.permissions import ROLES


class Command(BaseCommand):
    help = 'Create a local account with an entered email, name, role, institution and campus. Never replaces an account.'

    def add_arguments(self, parser):
        for field in ('email', 'name', 'institution', 'campus'):
            parser.add_argument('--' + field)
        parser.add_argument('--role', choices=ROLES)

    def handle(self, *args, **options):
        if settings.PRODUCTION:
            raise CommandError('Local account creation is disabled in production. Use institution SSO.')
        values = {}
        for field in ('email', 'name', 'role', 'institution', 'campus'):
            value = (options.get(field) or input(field.capitalize() + ': ')).strip()
            if not value:
                raise CommandError(field.capitalize() + ' is required')
            values[field] = value
        email = values['email'].lower()
        try:
            validate_email(email)
        except ValidationError as error:
            raise CommandError('Enter a valid email address') from error
        if values['role'] not in ROLES:
            raise CommandError('Choose a supported role: ' + ', '.join(ROLES))
        limits = {'name': 150, 'institution': 80, 'campus': 80}
        if len(email) > 150 or any(len(values[key]) > maximum for key, maximum in limits.items()):
            raise CommandError('One or more account fields exceed their permitted length')
        if User.objects.filter(username=email).exists():
            raise CommandError('This account already exists. No password or data was changed.')
        password = getpass.getpass('Password (leave blank to generate one): ')
        generated = not password
        if generated:
            password = secrets.token_urlsafe(18)
        elif password != getpass.getpass('Confirm password: '):
            raise CommandError('Passwords do not match')
        candidate = User(username=email, email=email, first_name=values['name'])
        try:
            validate_password(password, candidate)
        except ValidationError as error:
            raise CommandError('; '.join(error.messages)) from error
        with transaction.atomic():
            user = User.objects.create_user(username=email, email=email, first_name=values['name'], password=password)
            Profile.objects.create(user=user, role=values['role'], roles=[values['role']], tenant=values['institution'], campus=values['campus'])
        self.stdout.write(self.style.SUCCESS('Created local account: ' + email + ' (' + values['role'] + ')'))
        if generated:
            self.stdout.write('Generated password (save securely): ' + password)
        self.stdout.write('No sample courses or learning data were added.')
