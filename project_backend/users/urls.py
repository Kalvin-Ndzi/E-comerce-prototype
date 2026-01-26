# users/urls.py
from django.urls import path
from .views import SignupView, LoginView
from .views import MeView
from .views import AdminCreateUserView

urlpatterns = [
    # Public auth
    path('auth/signup/', SignupView.as_view(), name='signup'), 
    path('auth/login/', LoginView.as_view(), name='login'),       

    # Authenticated user
    path('me/', MeView.as_view(), name='me'), 

    # Admin-only
    path('admin/create-user/', AdminCreateUserView.as_view(), name='admin-create-user'),
]
