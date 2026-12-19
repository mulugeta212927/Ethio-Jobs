
from rest_framework import serializers
from django.contrib.auth import authenticate

from .models import User


# 1. USER REGISTRATION SERIALIZER
class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User

        fields = [
            'id',
            'username',
            'email',
            'password',
            'role',
            'phone'
        ]

    def create(self, validated_data):

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            role=validated_data.get('role', 'job_seeker'),
            phone=validated_data.get('phone', '')
        )

        return user


# 2. USER LOGIN SERIALIZER
class LoginSerializer(serializers.Serializer):

    username = serializers.CharField()
    password = serializers.CharField(
        write_only=True
    )

    def validate(self, data):

        username = data.get('username')
        password = data.get('password')

        user = authenticate(
            username=username,
            password=password
        )

        if user is None:
            raise serializers.ValidationError(
                'Invalid username or password'
            )

        if not user.is_active:
            raise serializers.ValidationError(
                'This account is inactive'
            )

        data['user'] = user

        return data


# 3. JOB SEEKER PROFILE SERIALIZER
class JobSeekerProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = User

        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'phone',
        ]

        read_only_fields = [
            'id',
            'username'
        ]
