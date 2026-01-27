# 1️ Signup tests

# File: test_auth_signup.py

# Signup without photo

# Signup with photo

# Signup with existing email

# Signup with admin role (should fail)

# Profile auto-created via signal
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from users.models import User, Profile

class SignupTests(APITestCase):

    def setUp(self):
        self.signup_url = reverse('signup')

    def test_signup_without_photo_success(self):
        """User can sign up without profile photo"""
        payload = {
            "email": "user1@example.com",
            "name": "User One",
            "password": "strongpassword123"
        }

        response = self.client.post(self.signup_url, payload)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(response.data["success"])

        user = User.objects.get(email="user1@example.com")
        self.assertEqual(user.name, "User One")

        # profile created via signal
        self.assertTrue(Profile.objects.filter(user=user).exists())

    def test_signup_duplicate_email_fails(self):
        """Duplicate email should not be allowed"""
        User.objects.create_user(
            email="user2@example.com",
            name="User Two",
            password="password123"
        )

        payload = {
            "email": "user2@example.com",
            "name": "Another User",
            "password": "password123"
        }

        response = self.client.post(self.signup_url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_signup_admin_role_rejected(self):
        """Public signup cannot create admin"""
        payload = {
            "email": "adminwannabe@example.com",
            "name": "Hacker",
            "password": "password123",
            "role": "admin"
        }

        response = self.client.post(self.signup_url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
