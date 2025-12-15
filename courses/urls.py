from django.urls import path
from .views import *

urlpatterns = [
    path('list/', CourseList.as_view()),
    path('detail/<int:pk>/', CourseDetail.as_view()),
    path('comments/list/', CourseCommentList.as_view()),
    path('comments/detail/<int:pk>/', CourseCommentDetail.as_view()),
    path('page/list/', PageList.as_view()),
    path('page/detail/<int:pk>/', PageDetail.as_view()),
    path('page/comments/list/', PageCommentList.as_view()),
    path('page/comments/detail/<int:pk>/', PageCommentDetail.as_view()),
]

