# users/views/auth.py
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.tokens import RefreshToken
from drf_spectacular.utils import extend_schema_view
from project_backend.users.permissions import IsAdminUserRole, IsVendorUserRole
from project_backend.users.permissions import IsAdminUserRole
from project_backend.users.serializers.users import AdminCreateUserSerializer
from users.serializers.auth import LoginSerializer, SignupSerializer 
from serializers.users import UserSerializer, UserUpdateSerializer
from rest_framework import generics, status
from rest_framework.permissions import AllowAny
from users.utils import api_response
from drf_spectacular.utils import extend_schema
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated

from users.utils import api_response
from rest_framework import status 

class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        password = serializer.validated_data['password']

        user = authenticate(
            request=request,
            username=email,
            password=password,
        )

        if not user:
            raise AuthenticationFailed('Invalid email or password')

        if not user.is_active:
            raise AuthenticationFailed('User account is disabled')

        refresh = RefreshToken.for_user(user)

        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
            'user': UserSerializer(user).data
        })
    
# Signup View
@extend_schema(
    request=SignupSerializer,
    responses={201: UserSerializer},
    description="Register a new customer. Optional profile photo allowed."
)
class SignupView(generics.CreateAPIView):
    serializer_class = SignupSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        # Return the newly created user in standard response
        data = UserSerializer(user).data
        return api_response(
            data=data,
            message="User registered successfully",
            success=True,
            status=status.HTTP_201_CREATED
        )

#/Me
@extend_schema(
    responses={200: UserSerializer},
    description="Retrieve or update current user profile (supports photo upload)."
)
class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Fetch current user info with profile"""
        serializer = UserSerializer(request.user)
        return api_response(
            data=serializer.data,
            message="User profile retrieved successfully",
            success=True,
            status=status.HTTP_200_OK
        )

    def patch(self, request):
        """Update current user info and profile (supports photo upload)"""
        serializer = UserUpdateSerializer(
            request.user,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return api_response(
            data=UserSerializer(request.user).data,
            message="User profile updated successfully",
            success=True,
            status=status.HTTP_200_OK
        )

class AdminDashboardView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUserRole]

    def get(self, request):
        return api_response(
            data={"stats": "Some admin stats here"},
            message="Admin dashboard accessed",
            success=True,
            status=status.HTTP_200_OK
        )
    
class VendorDashboardView(APIView):
    permission_classes = [IsAuthenticated, IsVendorUserRole]

    def get(self, request):
        return api_response(
            data={"orders": "List of vendor orders here"},
            message="Vendor dashboard accessed",
            success=True,
            status=status.HTTP_200_OK
        )

@extend_schema(
    request=AdminCreateUserSerializer,
    responses={201: UserSerializer},
    description="Admin-only endpoint to create new admins or vendors."
)   
class AdminCreateUserView(APIView):
    """
    Admin-only endpoint to create other admins or vendors
    """
    permission_classes = [IsAuthenticated, IsAdminUserRole]

    def post(self, request):
        serializer = AdminCreateUserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        return api_response(
            data=UserSerializer(user).data,
            message=f"{user.role.capitalize()} created successfully",
            success=True,
            status=status.HTTP_201_CREATED
        )

# add endpoint for all users GET