from django.test import TestCase
from .models import User, Team, Activity, Leaderboard, Workout

class ModelTests(TestCase):
    def test_create_team(self):
        team = Team.objects.create(name='Test Team')
        self.assertEqual(team.name, 'Test Team')

    def test_create_user(self):
        team = Team.objects.create(name='Test Team')
        user = User.objects.create(name='Test User', email='test@example.com', team=team.name)
        self.assertEqual(user.email, 'test@example.com')

    def test_create_activity(self):
        user = User.objects.create(name='Test User', email='test@example.com', team='Test Team')
        activity = Activity.objects.create(user_email=user.email, activity_type='Running', duration=30)
        self.assertEqual(activity.activity_type, 'Running')

    def test_create_leaderboard(self):
        leaderboard = Leaderboard.objects.create(team='Test Team', points=100)
        self.assertEqual(leaderboard.points, 100)

    def test_create_workout(self):
        workout = Workout.objects.create(name='Test Workout', description='Test Desc')
        self.assertEqual(workout.name, 'Test Workout')
