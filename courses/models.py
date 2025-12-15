from django.db import models
from django.core.validators import FileExtensionValidator
from authentication.models import CustomUser

class Course(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    title = models.CharField(max_length=100)
    teacher = models.ForeignKey(on_delete=models.CASCADE, to=CustomUser, related_name='courses')
    price = models.IntegerField(default=0)
    description = models.TextField()
    profile = models.ImageField(upload_to='site_images/', validators=[FileExtensionValidator(['jpg', 'jpeg', 'png'])])
    level = models.CharField(max_length=30)
    is_finished = models.BooleanField(default=False)
    about = models.JSONField()
    FAQ = models.JSONField()
    students = models.ManyToManyField(CustomUser, related_name='corses')
    def __str__(self):
        return self.title
    
class CourseComment(models.Model):
    user = models.ForeignKey(CustomUser, models.CASCADE)
    RATE_CHOICES = [
        (1, '1'),
        (2, '2'),
        (3, '3'),
        (4, '4'),
        (5, '5')
    ]
    rate = models.IntegerField(choices=RATE_CHOICES)
    body = models.TextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='comments')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['course', 'user'], name='unique_user_comment_per_post_course')
        ]
        
    
class Page(models.Model):
    content = models.JSONField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='pages')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class PageComment(models.Model):
    user = models.ForeignKey(CustomUser, models.CASCADE)
    RATE_CHOICES = [
        (1, '1'),
        (2, '2'),
        (3, '3'),
        (4, '4'),
        (5, '5')
    ]
    rate = models.IntegerField(choices=RATE_CHOICES)
    body = models.TextField()
    page = models.ForeignKey(Page, on_delete=models.CASCADE, related_name='comments')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['page', 'user'], name='unique_user_comment_per_post_course_page')
        ]

    