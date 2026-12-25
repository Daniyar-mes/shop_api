import random
from django.contrib.auth import authenticate
from django.db import transaction
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import CustomUser, ConfirmCode
from .serializers import (
    UserRegistrSerializer,
    UserAuthSerializer,
    ConfirmUserSerializer,
    CustomTokenObtainPairSerializer,
)


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


class RegistrationAPIView(APIView):
    serializer_class = UserRegistrSerializer

    def post(self, request):
        serializer = UserRegistrSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        password = serializer.validated_data['password']
        phone_number = serializer.validated_data.get('phone_number')
        birthdate = serializer.validated_data.get('birthdate')

        with transaction.atomic():
            user = CustomUser.objects.create_user(
                email=email,
                password=password,
                phone_number=phone_number,
                birthdate=birthdate,
                is_active=False
            )
            code = str(random.randint(100000, 999999))
            ConfirmCode.objects.create(user=user, code=code)

        return Response(
            status=status.HTTP_201_CREATED,
            data={'user_id': user.id, 'email': user.email, 'code': code}
        )


class ConfirmUserAPIView(APIView):
    serializer_class = ConfirmUserSerializer

    def post(self, request):
        serializer = ConfirmUserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        code = serializer.validated_data['code']

        try:
            confirm_obj = ConfirmCode.objects.get(code=code)
        except ConfirmCode.DoesNotExist:
            return Response(
                status=status.HTTP_404_NOT_FOUND,
                data={'error': 'Invalid confirmation code!'}
            )

        with transaction.atomic():
            user = confirm_obj.user
            user.is_active = True
            user.save()
            confirm_obj.delete()

        return Response(
            status=status.HTTP_200_OK,
            data={'message': 'User successfully confirmed!'}
        )


class AuthorizationAPIView(APIView):
    serializer_class = UserAuthSerializer

    def post(self, request):
        serializer = UserAuthSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        password = serializer.validated_data['password']

        user = authenticate(username=email, password=password)

        if user is not None:
            token, _ = Token.objects.get_or_create(user=user)
            return Response(data={'key': token.key})

        return Response(
            status=status.HTTP_401_UNAUTHORIZED,
            data={'error': 'Invalid credentials or user is not active!'}
        )
