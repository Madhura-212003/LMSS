from datetime import timedelta
from django.contrib.auth.models import User
from django.test import TestCase
from django.utils import timezone
from .models import Profile,Course,Cohort,Enrolment,Quiz,Question,Attempt

class QuizAvailabilityTests(TestCase):
    def setUp(self):
        self.teacher=User.objects.create_user('capacity-teacher');Profile.objects.create(user=self.teacher,role='Teacher')
        self.learner=User.objects.create_user('capacity-learner');Profile.objects.create(user=self.learner,role='Learner')
        self.other=User.objects.create_user('capacity-other');Profile.objects.create(user=self.other,role='Learner')
        self.course=Course.objects.create(title='Capacity',owner=self.teacher,status='Published')
        cohort=Cohort.objects.create(course=self.course,teacher=self.teacher,name='Test',capacity=2,start_date=timezone.localdate(),end_date=timezone.localdate()+timedelta(days=30))
        Enrolment.objects.create(cohort=cohort,user=self.learner);Enrolment.objects.create(cohort=cohort,user=self.other)
        self.quiz=Quiz.objects.create(course=self.course,title='Capacity check',max_attempts=1)
        Question.objects.create(quiz=self.quiz,prompt='Choose',options=['A','B'],answer=0)
        self.client.force_login(self.learner)

    def rows(self):
        plain=self.client.get('/api/lms/quizzes');paged=self.client.get('/api/lms/quizzes?list_page=1')
        self.assertEqual(plain.status_code,200);self.assertEqual(paged.status_code,200)
        return [plain.json()[0],paged.json()['items'][0]]

    def test_attempt_limit_is_visible_without_disclosing_other_learners(self):
        Attempt.objects.create(quiz=self.quiz,user=self.other,status='Submitted',submitted_at=timezone.now(),answers={'private':'value'})
        for row in self.rows():
            self.assertEqual(row['attempts_used'],0);self.assertTrue(row['can_open_attempt']);self.assertNotIn('answers',row)
        Attempt.objects.create(quiz=self.quiz,user=self.learner,status='Submitted',submitted_at=timezone.now(),score=1)
        for row in self.rows():
            self.assertEqual(row['attempts_used'],1);self.assertFalse(row['can_open_attempt'])
        result=self.client.post('/api/lms/quizzes/'+str(self.quiz.pk)+'/attempts',{},content_type='application/json')
        self.assertEqual(result.status_code,400)

    def test_existing_attempt_can_resume_when_limit_is_reached(self):
        attempt=Attempt.objects.create(quiz=self.quiz,user=self.learner)
        for row in self.rows():self.assertTrue(row['can_open_attempt']);self.assertTrue(row['has_active_attempt'])
        result=self.client.post('/api/lms/quizzes/'+str(self.quiz.pk)+'/attempts',{},content_type='application/json')
        self.assertEqual(result.status_code,200);self.assertEqual(result.json()['id'],attempt.pk)
        self.assertEqual(Attempt.objects.filter(user=self.learner).count(),1)
