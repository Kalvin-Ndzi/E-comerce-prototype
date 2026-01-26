from rest_framework import serializers
from users.models import User, UserRole, UserRole
from drf_spectacular.utils import extend_schema_serializer 
from .profiles import ProfileUpdateSerializer    

from drf_spectacular.utils import extend_schema_serializer, OpenApiExample

@extend_schema_serializer(
    examples=[
        OpenApiExample(
            name="User Response Example",
            value={
                "id": 1,
                "email": "user@example.com",
                "name": "Jane Doe",
                "role": "customer",
                "profile": {
                    "photo": None,
                    "bio": "Hello!"
                },
                "created_at": "2026-01-26T04:12:34Z"
            },
            response_only=True,
        )
    ]
)
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'email',
            'name',
            'role',
            'profile',
            'is_active',
            'created_at',
        ]
        read_only_fields = [
            'id',
            'role',
            'is_active',
            'created_at',
        ]
        
class AdminCreateUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        min_length=8,
        style={'input_type': 'password'}
    )
    photo = serializers.ImageField(write_only=True, required=False)
    role = serializers.ChoiceField(choices=[UserRole.ADMIN, UserRole.VENDOR])

    class Meta:
        model = User
        fields = ['email', 'name', 'password', 'role', 'photo']

    def validate_role(self, value):
        if value not in [UserRole.ADMIN, UserRole.VENDOR]:
            raise serializers.ValidationError("Only ADMIN or VENDOR roles allowed for admin creation.")
        return value

    def create(self, validated_data):
        photo = validated_data.pop('photo', None)
        password = validated_data.pop('password')
        role = validated_data.pop('role')

        user = User.objects.create_user(password=password, role=role, **validated_data)

        if photo:
            profile = user.profile  # auto-created by signals
            profile.photo = photo
            profile.save()

        return user
    
#User update serializer
class UserUpdateSerializer(serializers.ModelSerializer):
    profile = ProfileUpdateSerializer(required=False)

    class Meta:
        model = User
        fields = ['name', 'profile']
        extra_kwargs = {
            'name': {'required': False},
        }

    def update(self, instance, validated_data):
        # Update user fields
        instance.name = validated_data.get('name', instance.name)
        instance.save()

        # Update profile fields
        profile_data = validated_data.get('profile')
        if profile_data:
            profile = instance.profile
            for attr, value in profile_data.items():
                setattr(profile, attr, value)
            profile.save()

        return instance