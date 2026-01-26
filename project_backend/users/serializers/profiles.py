from rest_framework import serializers
from users.models import User, Profile
from drf_spectacular.utils import extend_schema_serializer

# Profile Serializer
@extend_schema_serializer(
    examples=[
        {
            "photo": None,
            "bio": "Hello, I am a new user"
        }
    ]
)
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['photo', 'bio']
        read_only_fields = ['photo', 'bio']

class ProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['photo', 'bio']
        extra_kwargs = {
            'photo': {'required': False},
            'bio': {'required': False},
        }
