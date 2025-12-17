from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes, parser_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework_simplejwt.tokens import RefreshToken
from drf_yasg.utils import swagger_auto_schema

from .serializer import (
    CustomUserSerializer,
    UserRegistrationSerializer,
    LoginUserSerializer,
    UpdateUserSerializer,
    UpdateUserRoleSerializer
)
from .role import Role
from .permissions import IsAdminOrSuperAdmin

CustomUser = get_user_model()


# -------------------------------
# Register a new user
# -------------------------------
@swagger_auto_schema(
    method='post',
    request_body=UserRegistrationSerializer,
    responses={201: CustomUserSerializer}
)
@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    serializer = UserRegistrationSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
    refresh = RefreshToken.for_user(user)
    return Response({
        'user': CustomUserSerializer(user).data,
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }, status=status.HTTP_201_CREATED)


# -------------------------------
# Login user
# -------------------------------
@swagger_auto_schema(
    method='post',
    request_body=LoginUserSerializer,
    responses={200: CustomUserSerializer}
)
@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    serializer = LoginUserSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.validated_data['user']
    refresh = RefreshToken.for_user(user)
    return Response({
        'status': 'User logged in successfully',
        'refresh': str(refresh),
        'access': str(refresh.access_token)
    }, status=status.HTTP_200_OK)


# -------------------------------
# Get current logged-in user
# -------------------------------
@swagger_auto_schema(
    method='get',
    responses={200: CustomUserSerializer}
)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_current_user(request):
    user = request.user
    serializer = CustomUserSerializer(user)
    return Response({
        'message': 'User retrieved successfully',
        'data': serializer.data
    }, status=status.HTTP_200_OK)


# -------------------------------
# Update user profile
# -------------------------------
@swagger_auto_schema(
    method='patch',
    request_body=UpdateUserSerializer,
    responses={200: CustomUserSerializer}
)
@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
@parser_classes([MultiPartParser, FormParser])
def update_user(request):
    user = request.user
    serializer = UpdateUserSerializer(user, data=request.data, partial=True)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response({
        'message': 'Profile updated successfully',
        'data': serializer.data
    }, status=status.HTTP_200_OK)


# -------------------------------
# Update user role (admin-only)
# -------------------------------
@swagger_auto_schema(
    method='patch',
    request_body=UpdateUserRoleSerializer,
    responses={200: 'Role updated successfully'}
)
@api_view(['PATCH'])
@permission_classes([IsAuthenticated, IsAdminOrSuperAdmin])
def update_user_role(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    serializer = UpdateUserRoleSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    if serializer.validated_data['role'] == Role.SUPER_ADMIN:
        return Response(
            {'error': 'Cannot assign super admin role'},
            status=status.HTTP_403_FORBIDDEN
        )

    user.role = serializer.validated_data['role']
    user.save()

    return Response({
        'message': 'User role updated successfully',
        'user_id': user.id,
        'new_role': user.role
    }, status=status.HTTP_200_OK)
