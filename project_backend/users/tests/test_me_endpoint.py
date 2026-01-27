# 3️⃣ /me endpoint tests

# File: test_me_endpoint.py

# ❌ Unauthorized access (401)

# ✅ GET profile when authenticated

# ✅ PATCH name only

# ✅ PATCH profile bio

# ✅ PATCH profile photo

# ❌ PATCH another user (impossible by design)

from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from users.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from django.core.files.uploadedfile import SimpleUploadedFile


class ProfileMeTests(APITestCase):

    def setUp(self):
        self.me_url = reverse('profile-me')

        self.user = User.objects.create_user(
            email="meuser@example.com",
            name="Me User",
            password="strongpassword123"
        )

        refresh = RefreshToken.for_user(self.user)
        self.access_token = str(refresh.access_token)

    def authenticate(self):
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.access_token}"
        )

    def test_get_me_unauthenticated_fails(self):
        response = self.client.get(self.me_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_me_authenticated_success(self):
        self.authenticate()

        response = self.client.get(self.me_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data["success"])
        self.assertEqual(response.data["data"]["email"], self.user.email)

    def test_patch_me_update_name(self):
        self.authenticate()

        payload = {"name": "Updated Name"}

        response = self.client.patch(self.me_url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.user.refresh_from_db()
        self.assertEqual(self.user.name, "Updated Name")

    def test_patch_me_partial_update(self):
        self.authenticate()

        payload = {}

        response = self.client.patch(self.me_url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_patch_me_profile_picture(self):
        self.authenticate()

        image = SimpleUploadedFile(
            name="avatar.jpg",
            content=b"fake-image-content",
            content_type="image/jpeg"
        )

        payload = {"profile_picture": image}

        response = self.client.patch(
            self.me_url,
            payload,
            format="multipart"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.user.refresh_from_db()
        self.assertTrue(bool(self.user.profile_picture))
