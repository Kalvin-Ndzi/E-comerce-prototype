from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from users.models import User
from rest_framework_simplejwt.tokens import RefreshToken

class AbuseTests(APITestCase):

    def setUp(self):
        self.signup_url = reverse("signup")

        User.objects.create_user(
            email="duplicate@example.com",
            name="Duplicate",
            password="password123"
        )

    def test_duplicate_email_signup_fails(self):
        payload = {
            "email": "duplicate@example.com",
            "name": "Duplicate",
            "password": "password123"
        }

        response = self.client.post(self.signup_url, payload)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_invalid_login_fails(self):
        response = self.client.post(reverse("token-obtain"), {
            "email": "wrong@example.com",
            "password": "wrongpassword"
        })

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_non_image_profile_upload_fails(self):
        user = User.objects.create_user(
            email="filetest@example.com",
            name="File Test",
            password="password123"
        )

        token = str(RefreshToken.for_user(user).access_token)

        fake_file = SimpleUploadedFile(
            "test.txt",
            b"not an image",
            content_type="text/plain"
        )

        response = self.client.patch(
            reverse("profile-me"),
            {"profile_picture": fake_file},
            format="multipart",
            HTTP_AUTHORIZATION=f"Bearer {token}"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
