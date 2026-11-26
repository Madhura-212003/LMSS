from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from django.contrib.auth.models import User
from django.core.management import call_command, CommandError
from django.test import TestCase, SimpleTestCase, override_settings
from .models import Profile, Course
from config.development_secret import get_development_secret


@override_settings(PASSWORD_HASHERS=['django.contrib.auth.hashers.MD5PasswordHasher'])
class LocalAccountConfigurationTests(TestCase):
    def options(self):
        return dict(email='operator@example.test', name='Entered Name', role='Teacher', institution='entered-institution', campus='entered-campus', stdout=StringIO())

    @patch('lms.management.commands.create_local_account.getpass.getpass', side_effect=['Entered-test-password', 'Entered-test-password'])
    def test_account_uses_entered_values_without_creating_sample_content(self, prompt):
        call_command('create_local_account', **self.options())
        user=User.objects.get(username='operator@example.test')
        self.assertTrue(user.check_password('Entered-test-password'))
        self.assertEqual(user.first_name,'Entered Name')
        self.assertEqual(user.profile.tenant,'entered-institution')
        self.assertEqual(user.profile.campus,'entered-campus')
        self.assertEqual(user.profile.roles,['Teacher'])
        self.assertEqual(User.objects.count(),1)
        self.assertEqual(Course.objects.count(),0)

    @patch('lms.management.commands.create_local_account.getpass.getpass')
    def test_existing_account_is_never_reset_by_setup(self, prompt):
        user=User.objects.create_user('operator@example.test',password='existing-password')
        with self.assertRaises(CommandError):call_command('create_local_account', **self.options())
        user.refresh_from_db();self.assertTrue(user.check_password('existing-password'))
        prompt.assert_not_called()

    @override_settings(PRODUCTION=True)
    @patch('lms.management.commands.create_local_account.getpass.getpass')
    def test_production_requires_institution_identity(self, prompt):
        with self.assertRaises(CommandError):call_command('create_local_account', **self.options())
        prompt.assert_not_called();self.assertEqual(User.objects.count(),0)


class DevelopmentSecretTests(SimpleTestCase):
    def test_local_secret_persists_per_installation_and_is_not_shared(self):
        with TemporaryDirectory() as folder:
            first=Path(folder)/'first';second=Path(folder)/'second'
            secret=get_development_secret(first)
            self.assertGreaterEqual(len(secret),50)
            self.assertEqual(get_development_secret(first),secret)
            self.assertNotEqual(get_development_secret(second),secret)

    def test_invalid_secret_is_not_silently_overwritten(self):
        with TemporaryDirectory() as folder:
            path=Path(folder)/'secret';path.write_text('invalid')
            with self.assertRaises(RuntimeError):get_development_secret(path)
            self.assertEqual(path.read_text(),'invalid')
