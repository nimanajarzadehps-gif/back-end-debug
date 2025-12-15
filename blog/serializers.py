from rest_framework import serializers
from .models import Blog, BlogComment

class BlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = '__all__'
        extra_kwargs = {'id': {'read_only': True}}

class BlogCommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogComment
        fields = '__all__'
        extra_kwargs = {'id': {'read_only': True}}