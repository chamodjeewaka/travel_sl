from datetime import date, timedelta
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Destination, Review, Wishlist

class TravelFeaturesTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="tester", password="StrongPass!2026")
        self.destination = Destination.objects.create(name="Ella", slug="ella", location="Uva", category="Nature",
            short_description="Green hills", description="A beautiful mountain destination.")
    def test_destination_search(self):
        response = self.client.get(reverse("destination_list"), {"q":"Ella"})
        self.assertContains(response, "Ella")
    def test_authenticated_review_and_wishlist(self):
        self.client.login(username="tester", password="StrongPass!2026")
        self.client.post(reverse("review_create", args=["ella"]), {"rating":"5","title":"Amazing","body":"Loved the views."})
        self.assertEqual(Review.objects.count(), 1)
        self.client.post(reverse("wishlist_toggle", args=["ella"]))
        self.assertEqual(Wishlist.objects.count(), 1)
    def test_review_delete_permission(self):
        other = User.objects.create_user(username="other", password="StrongPass!2026")
        review = Review.objects.create(destination=self.destination,user=other,rating=4,title="Nice",body="Good place")
        self.client.login(username="tester", password="StrongPass!2026")
        response = self.client.post(reverse("review_delete", args=[review.pk]))
        self.assertEqual(response.status_code, 404)
