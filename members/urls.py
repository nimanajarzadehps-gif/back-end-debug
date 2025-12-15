from django.urls import path
from .views import (
    CustomUserListView, CustomUserDetailView,
    TeacherListView, AdminListView
)

urlpatterns = [
    path('all/', CustomUserListView.as_view(), name='user-list'),
    path('detail/<int:id>/', CustomUserDetailView.as_view(), name='user-detail'),
    path('teachers/', TeacherListView.as_view(), name='teacher-list'),
    path('admins/', AdminListView.as_view(), name='admin-list'),
]
