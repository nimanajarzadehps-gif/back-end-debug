from rest_framework import serializers
from .models import Course, CourseComment, Page, PageComment

class CourseSerializer(serializers.ModelSerializer):
    students_count = serializers.IntegerField(source="students.counts", read_only=True)
    class Meta:
        model = Course
        fields = '__all__'
        extra_kwargs = {'id': {'read_only': True}}

class CourseCommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseComment
        fields = '__all__'
        extra_kwargs = {'id': {'read_only': True}}

class PageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Page
        fields = '__all__'
        extra_kwargs = {'id': {'read_only': True}}

class PageCommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PageComment
        fields = '__all__'
        extra_kwargs = {'id': {'read_only': True}}
