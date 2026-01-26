from drf_spectacular.utils import extend_schema_serializer, OpenApiExample
from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework.exceptions import AuthenticationFailed
from users.models import User, UserRole, UserRole 
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}
    )

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')

        user = authenticate(
            request=self.context.get('request'),
            username=email,
            password=password,
        )

        if not user:
            raise AuthenticationFailed('Invalid email or password')

        if not user.is_active:
            raise AuthenticationFailed('User account is disabled')

        attrs['user'] = user
        return attrs

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    username_field = 'email'

    def validate(self, attrs):
        data = super().validate(attrs)

        data['user'] = {
            'id': self.user.id,
            'email': self.user.email,
            'name': self.user.name,
            'role': self.user.role,
        }

        return data
    
# Signup Serializer
@extend_schema_serializer(
    examples=[
        OpenApiExample(
            name="Signup Request Example",
            value={
                "email": "newuser@example.com",
                "name": "New User",
                "password": "strongpassword123"
            },
            request_only=True,
        )
    ]
)
class SignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        min_length=8,
        style={'input_type': 'password'}
    )

    photo = serializers.ImageField(write_only=True, required=False)
    role = serializers.ChoiceField(
        choices=UserRole.choices,
        default=UserRole.CUSTOMER,
        required=False
    )

    class Meta:
        model = User
        fields = ['email', 'name', 'password', 'photo', 'role']

    def validate_role(self, value):
        """
        Prevent normal users from assigning themselves as admin or vendor.
        Only allow CUSTOMER during public signup.
        """
        if value != UserRole.CUSTOMER:
            raise serializers.ValidationError(
                "You can only register as a CUSTOMER. Admins must be created by other admins."
            )
        return value

    def create(self, validated_data):
        photo = validated_data.pop('photo', None)
        password = validated_data.pop('password')
        role = validated_data.pop('role', UserRole.CUSTOMER)

        user = User.objects.create_user(password=password, role=role, **validated_data)

        # Update profile photo if provided
        if photo:
            profile = user.profile  # auto-created via signals
            profile.photo = photo
            profile.save()

        return user