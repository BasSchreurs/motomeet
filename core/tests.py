from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class CoreViewTests(TestCase):
    def test_home_loads(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)

    def test_info_loads(self):
        response = self.client.get(reverse("info"))
        self.assertEqual(response.status_code, 200)

    def test_search_finds_user(self):
        user = User.objects.create_user(username="rider", password="test-pass-123")
        response = self.client.get(
            reverse("search_results"), {"q": "rid", "type": "users"}
        )
        self.assertIn(user, response.context["users"])

    def test_empty_search_returns_nothing(self):
        User.objects.create_user(username="rider", password="test-pass-123")
        response = self.client.get(reverse("search_results"))
        self.assertEqual(len(response.context["users"]), 0)