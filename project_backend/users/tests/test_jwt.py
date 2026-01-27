from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from users.models import User
from rest_framework_simplejwt.tokens import RefreshToken


class JWTTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email="jwtuser@example.com",
            name="JWT User",
            password="password123"
        )

        self.login_url = reverse("token-obtain")
        self.refresh_url = reverse("token-refresh")

    def test_user_can_obtain_token(self):
        payload = {
            "email": "jwtuser@example.com",
            "password": "password123"
        }

        response = self.client.post(self.login_url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)

    def test_user_can_refresh_token(self):
        refresh = RefreshToken.for_user(self.user)

        response = self.client.post(self.refresh_url, {
            "refresh": str(refresh)
        })

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)

    def test_invalid_token_is_rejected(self):
        response = self.client.get(
            reverse("profile-me"),
            HTTP_AUTHORIZATION="Bearer invalidtoken"
        )

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
