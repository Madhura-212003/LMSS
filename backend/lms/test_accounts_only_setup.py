from io import StringIO
from django.test import TestCase
from django.core.management import call_command
from django.contrib.auth.models import User
from .models import Course, Lesson, Quiz

class AccountsOnlySetupTests(TestCase):
    def test_setup_creates_accounts_without_learning_data_and_preserves_passwords(self):
        call_command('seed_demo', accounts_only=True, stdout=StringIO())
        self.assertEqual(User.objects.count(), 7)
        self.assertEqual(Course.objects.count(), 0)
        self.assertEqual(Lesson.objects.count(), 0)
        self.assertEqual(Quiz.objects.count(), 0)
        passwords=list(User.objects.order_by('id').values_list('password', flat=True))
        call_command('seed_demo', accounts_only=True, stdout=StringIO())
        self.assertEqual(list(User.objects.order_by('id').values_list('password', flat=True)), passwords)
