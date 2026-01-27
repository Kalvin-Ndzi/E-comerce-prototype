from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    LoginView,
    SignupView,
    MeView,
    AdminCreateUserView,
)

urlpatterns = [
    path("auth/login/", LoginView.as_view(), name="token-obtain"),
    path("auth/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("auth/signup/", SignupView.as_view(), name="signup"),

    path("me/", MeView.as_view(), name="profile-me"),

    path("admin/users/", AdminCreateUserView.as_view(), name="user-list"),
]
