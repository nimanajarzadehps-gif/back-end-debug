from rest_framework import generics, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Course, CourseComment, Page, PageComment
from .serializers import CourseSerializer, CourseCommentSerializer, PageSerializer, PageCommentSerializer
from .pagination import CommentPagination, CoursePagination, PagePagination

class CourseList(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    pagination_class = CoursePagination
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['teacher', 'level', 'is_finished', 'price']
    search_fields = ['title', 'description', 'teacher']
    ordering_fields = ['price', 'created_at', 'updated_at']

class CourseDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class CourseCommentList(generics.ListCreateAPIView):
    queryset = CourseComment.objects.all()
    serializer_class = CourseCommentSerializer
    pagination_class = CommentPagination

class CourseCommentDetail(generics.RetrieveDestroyAPIView):
    queryset = CourseComment.objects.all()
    serializer_class = CourseCommentSerializer
#########
    

class PageList(generics.ListCreateAPIView):
    queryset = Page.objects.all()
    serializer_class = PageSerializer
    pagination_class = PagePagination

class PageDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Page.objects.all()
    serializer_class = PageSerializer

class PageCommentList(generics.ListCreateAPIView):
    queryset = PageComment.objects.all()
    serializer_class = PageCommentSerializer
    pagination_class = CommentPagination

class PageCommentDetail(generics.RetrieveDestroyAPIView):
    queryset = PageComment.objects.all()
    serializer_class = PageCommentSerializer
#########