from rest_framework import serializers
from django.contrib.auth import get_user_model, authenticate
from django.contrib.auth.password_validation import validate_password
from .role import Role

CustomUser = get_user_model()


# ----------------------------------------
# Basic user profile serializer
# ----------------------------------------
class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = [
            'id', 'role', 'email', 'username', 'first_name', 'last_name',
            'gender', 'birthdate', 'profile_image', 'bio', 'phone', 
            'address_line', 'city', 'state', 'country', 'created_at'
        ]


# ----------------------------------------
# User registration serializer
# ----------------------------------------
class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = [
            'id', 'email', 'password', 'username', 'first_name', 'last_name',
            'gender', 'birthdate', 'profile_image', 'bio', 'phone', 
            'address_line', 'city', 'state', 'country', 'created_at'
        ]
        extra_kwargs = {
            'username': {'required': False},
            'birthdate': {'required': False},
            'profile_image': {'required': False, 'allow_null': True},
            'bio': {'required': False},
            'address_line': {'required': False},
            'city': {'required': False},
            'state': {'required': False},
            'country': {'required': False},
            'created_at': {'required': False}
        }

    def validate_email(self, value):
        value = value.lower()
        if CustomUser.objects.filter(email=value).exists():
            raise serializers.ValidationError("A user with this email already exists.")
        return value

    def validate_password(self, value):
        validate_password(value)
        return value

    def create(self, validated_data):
        username = validated_data.get('username') or validated_data['email'].split('@')[0]
        user = CustomUser.objects.create_user(
            username=username,
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            gender=validated_data.get('gender'),
            birthdate=validated_data.get('birthdate'),
            profile_image=validated_data.get('profile_image'),
            bio=validated_data.get('bio', ''),
            phone=validated_data.get('phone', ''),
            address_line=validated_data.get('address_line', ''),
            city=validated_data.get('city', ''),
            state=validated_data.get('state', ''),
            country=validated_data.get('country', '')
        )
        return user


# ----------------------------------------
# Login serializer
# ----------------------------------------
class LoginUserSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')
        user = authenticate(email=email, password=password)
        if not user:
            raise serializers.ValidationError("Invalid email or password.")
        attrs['user'] = user
        return attrs


# ----------------------------------------
# Update user profile serializer
# ----------------------------------------
class UpdateUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = [
            'id', 'username', 'first_name', 'last_name',
            'gender', 'birthdate', 'profile_image', 'bio', 'phone', 
            'address_line', 'city', 'state', 'country', 'created_at'
        ]
        extra_kwargs = {
            'username': {'required': False},
            'birthdate': {'required': False},
            'profile_image': {'required': False, 'allow_null': True},
            'bio': {'required': False},
            'address_line': {'required': False},
            'city': {'required': False},
            'state': {'required': False},
            'country': {'required': False},
            'created_at': {'required': False}
        }


# ----------------------------------------
# Update user role serializer
# ----------------------------------------
class UpdateUserRoleSerializer(serializers.Serializer):
    role = serializers.ChoiceField(choices=Role.choices)
