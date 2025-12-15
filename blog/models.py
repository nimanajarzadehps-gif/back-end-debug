from django.db import models
from django.core.validators import FileExtensionValidator
from authentication.models import CustomUser

class Blog(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    title = models.CharField(max_length=60)
    description = models.TextField()
    profile = models.ImageField(upload_to='site_images/', validators=[FileExtensionValidator(['jpg', 'jpeg', 'png'])])
    content = models.JSONField()
    writer = models.ForeignKey(on_delete=models.CASCADE, to=CustomUser, related_name='blogs')

class BlogComment(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    user = models.ForeignKey(CustomUser, models.CASCADE, related_name='comments')
    RATE_CHOICES = [
        (1, '1'),
        (2, '2'),
        (3, '3'),
        (4, '4'),
        (5, '5')
    ]
    rate = models.IntegerField(choices=RATE_CHOICES)
    body = models.TextField()
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='comments')

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['blog', 'user'], name='unique_user_comment_per_post')
        ]
