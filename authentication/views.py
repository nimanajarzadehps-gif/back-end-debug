from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.contrib.sites.shortcuts import get_current_site
from django.views.decorators.csrf import ensure_csrf_cookie
from django.http import JsonResponse
from .models import CustomUser
from .serializers import SignUpSerializer, LoginSerializer, ResetPasswordSerializer, SetNewPasswordSerializer
from config.settings import DEBUG

# CSRF token
@ensure_csrf_cookie
def get_csrf(request):
    return JsonResponse({"detail": "CSRF cookie set"})

# Signup
class SignUpView(generics.GenericAPIView):
    serializer_class = SignUpSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        token = default_token_generator.make_token(user)
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        current_site = get_current_site(request).domain
        link = f"http://{current_site}/auth/activate/{uid}/{token}/"
        send_mail(
            'فعالسازی اکانت',
            f"برای فعالسازی روی لینک زیر کلیک کنید:\n{link}",
            settings.DEFAULT_FROM_EMAIL,
            [user.email]
        )
        return Response({"detail": "کاربر ایجاد شد. لطفا ایمیل خود را تایید کنید."}, status=status.HTTP_201_CREATED)

# Activate account
class ActivateAccountView(generics.GenericAPIView):
    def get(self, request, uidb64, token):
        try:
            uid = force_str(urlsafe_base64_decode(uidb64))
            user = CustomUser.objects.get(pk=uid)
        except:
            return Response({"detail": "لینک نامعتبر است."}, status=status.HTTP_400_BAD_REQUEST)

        if default_token_generator.check_token(user, token):
            user.is_active = True
            user.save()
            return Response({"detail": "اکانت فعال شد."})
        return Response({"detail": "لینک منقضی شده یا نامعتبر است."}, status=status.HTTP_400_BAD_REQUEST)

# Login
class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        response = Response({"detail": "ورود موفق"}, status=status.HTTP_200_OK)
        response.set_cookie(
            key='access_token',
            value=str(refresh.access_token),
            httponly=True,
            secure=(not DEBUG),
            samesite='Strict',
        )
        response.set_cookie(
            key='refresh_token',
            value=str(refresh),
            httponly=True,
            secure=(not DEBUG),
            samesite='Strict',
        )
        return response

# Logout
class LogoutView(generics.GenericAPIView):
    def post(self, request):
        refresh_token = request.COOKIES.get('refresh_token')
        if refresh_token:
            try:
                token = RefreshToken(refresh_token)
                token.blacklist()
            except:
                pass
        response = Response({"detail": "خروج موفق"}, status=status.HTTP_205_RESET_CONTENT)
        response.delete_cookie('access_token')
        response.delete_cookie('refresh_token')
        return response

# Refresh token
class RefreshTokenView(generics.GenericAPIView):
    def post(self, request):
        refresh_token = request.COOKIES.get('refresh_token')
        if not refresh_token:
            return Response({"detail": "Refresh token یافت نشد."}, status=status.HTTP_401_UNAUTHORIZED)
        try:
            token = RefreshToken(refresh_token)
            new_access = token.access_token
            response = Response({"detail": "توکن تازه شد"}, status=status.HTTP_200_OK)
            response.set_cookie(
                key='access_token',
                value=str(new_access),
                httponly=True,
                secure=True,
                samesite='Strict',
            )
            return response
        except:
            return Response({"detail": "توکن نامعتبر"}, status=status.HTTP_401_UNAUTHORIZED)

# Reset password
class ResetPasswordView(generics.GenericAPIView):
    serializer_class = ResetPasswordSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data['email']
        try:
            user = CustomUser.objects.get(email=email)
            token = default_token_generator.make_token(user)
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            current_site = get_current_site(request).domain
            link = f"http://{current_site}/auth/password-reset-confirm/{uid}/{token}/"
            send_mail(
                'بازیابی رمز عبور',
                f"روی لینک زیر کلیک کنید:\n{link}",
                settings.DEFAULT_FROM_EMAIL,
                [user.email]
            )
        except CustomUser.DoesNotExist:
            pass
        return Response({"detail": "در صورت وجود اکانت، ایمیل بازیابی ارسال شد."})

# Set new password
class SetNewPasswordView(generics.GenericAPIView):
    serializer_class = SetNewPasswordSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        uid = serializer.validated_data['uidb64']
        token = serializer.validated_data['token']
        password = serializer.validated_data['password']

        try:
            uid = force_str(urlsafe_base64_decode(uid))
            user = CustomUser.objects.get(pk=uid)
        except:
            return Response({"detail": "لینک نامعتبر"}, status=status.HTTP_400_BAD_REQUEST)

        if default_token_generator.check_token(user, token):
            user.set_password(password)
            user.save()
            return Response({"detail": "رمز عبور تغییر یافت."})
        return Response({"detail": "لینک منقضی شده یا نامعتبر است."}, status=status.HTTP_400_BAD_REQUEST)
