from unittest.mock import patch
from django.contrib.auth.models import User
from django.core.cache import cache
from django.test import TestCase, Client
from ninja.errors import HttpError
from .models import Profile, AuditLog


class GeneralAssistantTests(TestCase):
    def setUp(self):
        cache.clear()
        self.user = User.objects.create_user('general-learner')
        Profile.objects.create(user=self.user, role='Learner')
        self.client.force_login(self.user)

    def ask(self, question):
        return self.client.post('/api/lms/ai/chat', {'question': question}, content_type='application/json')

    @patch('lms.ai_service.generate', return_value='The sky appears blue because of scattering.')
    def test_general_question_needs_no_enrolment_and_receives_no_lesson(self, generate):
        result = self.ask('Why is the sky blue?')
        self.assertEqual(result.status_code, 200)
        generate.assert_called_once_with('Why is the sky blue?', None)
        self.assertIn('scattering', result.json()['text'])
        self.assertFalse(AuditLog.objects.filter(details__icontains='Why is the sky blue').exists())

    @patch('lms.ai_service.generate')
    def test_anonymous_and_blank_questions_do_not_call_provider(self, generate):
        self.assertEqual(self.ask('   ').status_code, 400)
        self.client.logout()
        self.assertEqual(self.ask('Hello').status_code, 401)
        generate.assert_not_called()

    @patch('lms.ai_service.generate', side_effect=HttpError(503, 'AI configuration is missing.'))
    def test_missing_provider_is_an_explicit_error_not_a_fake_answer(self, generate):
        result = self.ask('Explain gravity')
        self.assertEqual(result.status_code, 503)
        self.assertIn('configuration', result.json()['detail'])

    @patch('lms.ai_service.generate', return_value='Answer')
    def test_general_mode_keeps_request_quota(self, generate):
        for _ in range(20):
            self.assertEqual(self.ask('Explain gravity').status_code, 200)
        self.assertEqual(self.ask('Explain gravity').status_code, 429)
        self.assertEqual(generate.call_count, 20)
