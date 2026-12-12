from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Profile

class AccountFlowTests(TestCase):
    def test_register_creates_user_and_profile(self):
        response = self.client.post(reverse("register"), {
            "full_name":"Test Traveller","username":"traveller","country":"Sri Lanka",
            "email":"traveller@example.com","password":"StrongPass!2026",
            "confirm_password":"StrongPass!2026","terms":"on"
        })
        self.assertRedirects(response, reverse("login"))
        user = User.objects.get(username="traveller")
        self.assertTrue(Profile.objects.filter(user=user).exists())

    def test_login_authenticates_user(self):
        User.objects.create_user(username="traveller", password="StrongPass!2026")
        response = self.client.post(reverse("login"), {"username":"traveller","password":"StrongPass!2026","remember":"on"})
        self.assertRedirects(response, reverse("home"))
