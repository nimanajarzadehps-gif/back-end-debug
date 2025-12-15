from django.urls import path
from .views import *

urlpatterns = [
    path('list/', BlogList.as_view()),
    path('detail/<int:pk>/', BlogDetail.as_view()),
    path('comments/list/', BlogCommentList.as_view()),
    path('comments/detail/<int:pk>/', BlogCommentDetail.as_view()),
]

