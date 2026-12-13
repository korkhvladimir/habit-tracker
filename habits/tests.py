from django.test import TestCase
from django.contrib.auth.models import User
from .models import Profile, Habit

class GamificationTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.profile = Profile.objects.create(user=self.user)
        self.habit = Habit.objects.create(user=self.user, name='Читать книгу', points_reward=50)

    def test_add_experience(self):
      
        self.profile.add_experience(50)
        self.assertEqual(self.profile.experience_points, 50)
        self.assertEqual(self.profile.level, 1)
        
      
        self.profile.add_experience(60)
        self.assertEqual(self.profile.experience_points, 110)
        self.assertEqual(self.profile.level, 2)