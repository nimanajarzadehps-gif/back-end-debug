from django.urls import path
from .views import (
    SignUpView, ActivateAccountView, LoginView, LogoutView, RefreshTokenView,
    ResetPasswordView, SetNewPasswordView, get_csrf
)

urlpatterns = [
    path("csrf/", get_csrf, name="get-csrf"),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('activate/<uidb64>/<token>/', ActivateAccountView.as_view(), name='activate'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('refresh-token/', RefreshTokenView.as_view(), name='refresh-token'),
    path('password-reset/', ResetPasswordView.as_view(), name='password-reset'),
    path('password-reset-confirm/', SetNewPasswordView.as_view(), name='password-reset-confirm'),
]
