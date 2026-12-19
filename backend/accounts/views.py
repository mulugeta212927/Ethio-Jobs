
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework import status

from .serializers import (
    RegisterSerializer,
    LoginSerializer,
    JobSeekerProfileSerializer
)


# 1. USER REGISTRATION
@api_view(['POST'])
def register_user(request):

    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():

        user = serializer.save()

        return Response(
            {
                'message': 'User registered successfully',
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'role': user.role
                }
            },
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# 2. USER LOGIN
@api_view(['POST'])
def login_user(request):

    serializer = LoginSerializer(data=request.data)

    if serializer.is_valid():

        user = serializer.validated_data['user']

        token, created = Token.objects.get_or_create(
            user=user
        )

        return Response(
            {
                'message': 'Login successful',
                'token': token.key,
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'role': user.role
                }
            },
            status=status.HTTP_200_OK
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# 3. USER PROFILE
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_profile(request):

    user = request.user

    return Response(
        {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'role': user.role,
            'phone': user.phone
        },
        status=status.HTTP_200_OK
    )


# 4. USER LOGOUT
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request):

    request.user.auth_token.delete()

    return Response(
        {
            'message': 'Logout successful'
        },
        status=status.HTTP_200_OK
    )


# 5. JOB SEEKER PROFILE MANAGEMENT
@api_view(['GET', 'PUT', 'PATCH'])
@permission_classes([IsAuthenticated])
def job_seeker_profile(request):

    # CHECK USER ROLE
    if request.user.role != 'job_seeker':

        return Response(
            {
                'error': 'Only job seekers can access this profile'
            },
            status=status.HTTP_403_FORBIDDEN
        )

    # GET CURRENT USER
    user = request.user

    # RETRIEVE PROFILE
    if request.method == 'GET':

        serializer = JobSeekerProfileSerializer(user)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # UPDATE PROFILE
    elif request.method in ['PUT', 'PATCH']:

        serializer = JobSeekerProfileSerializer(
            user,
            data=request.data,
            partial=(request.method == 'PATCH')
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    'message': 'Profile updated successfully',
                    'profile': serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
