from rest_framework import generics, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Blog, BlogComment
from .serializers import BlogSerializer, BlogCommentSerializer
from .pagination import BlogPagination, CommentPagination

class BlogList(generics.ListCreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    pagination_class = BlogPagination

class BlogDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer

class BlogCommentList(generics.ListCreateAPIView):
    queryset = BlogComment.objects.all()
    serializer_class = BlogCommentSerializer
    pagination_class = CommentPagination

class BlogCommentDetail(generics.RetrieveDestroyAPIView):
    queryset = BlogComment.objects.all()
    serializer_class = BlogCommentSerializer