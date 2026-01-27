# 5️⃣ Permission tests

# File: test_permissions.py

# ❌ Vendor cannot access admin endpoint

# ❌ Customer cannot access admin endpoint

# ✅ Admin can access admin endpoint

from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from users.models import User
from rest_framework_simplejwt.tokens import RefreshToken


class PermissionTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email="user@example.com",
            name="Normal User",
            password="password123"
        )

        self.admin = User.objects.create_superuser(
            email="admin@example.com",
            name="Admin User",
            password="adminpassword123"
        )

        self.user_token = str(RefreshToken.for_user(self.user).access_token)
        self.admin_token = str(RefreshToken.for_user(self.admin).access_token)

        self.users_list_url = reverse("user-list")  # admin-only

    def authenticate(self, token):
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {token}"
        )

    def test_unauthenticated_user_cannot_access_admin_endpoint(self):
        response = self.client.get(self.users_list_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_normal_user_cannot_access_admin_endpoint(self):
        self.authenticate(self.user_token)

        response = self.client.get(self.users_list_url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_admin_can_access_admin_endpoint(self):
        self.authenticate(self.admin_token)

        response = self.client.get(self.users_list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data["success"])
