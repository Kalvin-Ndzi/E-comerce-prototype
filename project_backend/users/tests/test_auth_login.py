# 2️⃣ Login tests

# File: test_auth_login.py

# ✅ Login with correct credentials

# ❌ Login with wrong password

# ❌ Login with non-existing email

# ✅ JWT token returned
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from users.models import User

class LoginTests(APITestCase):

    def setUp(self):
        self.login_url = reverse('login')

        self.user = User.objects.create_user(
            email="loginuser@example.com",
            name="Login User",
            password="strongpassword123"
        )

    def test_login_success(self):
        """User can login and receive JWT tokens"""
        payload = {
            "email": "loginuser@example.com",
            "password": "strongpassword123"
        }

        response = self.client.post(self.login_url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data["success"])

        self.assertIn("access", response.data["data"])
        self.assertIn("refresh", response.data["data"])

    def test_login_wrong_password_fails(self):
        """Wrong password should fail"""
        payload = {
            "email": "loginuser@example.com",
            "password": "wrongpassword"
        }

        response = self.client.post(self.login_url, payload)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_login_non_existing_user_fails(self):
        """Non-existing user should not login"""
        payload = {
            "email": "ghost@example.com",
            "password": "password123"
        }

        response = self.client.post(self.login_url, payload)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
