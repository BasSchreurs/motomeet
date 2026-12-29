from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from meetups.models import Meetup


class MeetupVisibilityTests(TestCase):
    def setUp(self):
        self.public = self.make_meetup("Rit openbaar", days=7)
        self.private = self.make_meetup("Rit prive", days=7, is_public=False)
        self.past = self.make_meetup("Rit verleden", days=-7)

    def make_meetup(self, title, days, is_public=True):
        return Meetup.objects.create(
            title=title,
            slug=title.lower().replace(" ", "-"),
            location="Rotterdam",
            start_date=timezone.now() + timedelta(days=days),
            is_public=is_public,
        )

    def test_home_shows_only_public_upcoming_meetups(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(list(response.context["meetups"]), [self.public])

    def test_search_shows_only_public_upcoming_meetups(self):
        response = self.client.get(
            reverse("search_results"), {"q": "Rit", "type": "meetups"}
        )
        self.assertEqual(list(response.context["meetups"]), [self.public])

    def test_stranger_cannot_open_private_meetup(self):
        url = reverse("meetup_detail", args=[self.private.slug])
        response = self.client.get(url)
        self.assertIn(response.status_code, [302, 403, 404])