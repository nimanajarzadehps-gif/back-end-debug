from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.core.validators import EmailValidator, MinLengthValidator, RegexValidator, FileExtensionValidator
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password

class CustomUserManager(BaseUserManager):
    def create_user(self, email, full_name, password=None, role='user', **extra_fields):
        if not email:
            raise ValueError("ایمیل الزامی است.")
        if not full_name:
            raise ValueError("نام کامل الزامی است.")
        email = self.normalize_email(email)
        user = self.model(email=email, full_name=full_name, role=role, **extra_fields)
        validate_password(password, user)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, full_name, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', 'admin')
        return self.create_user(email, full_name, password, **extra_fields)

class CustomUser(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = (
        ('admin', 'مدیر'),
        ('teacher', 'معلم'),
        ('user', 'کاربر عادی'),
    )

    email = models.EmailField(unique=True, max_length=255, validators=[EmailValidator()])
    full_name = models.CharField(max_length=100, validators=[MinLengthValidator(3), RegexValidator(r'^[آ-یA-Za-z\s]+$')])
    profile_image = models.ImageField(upload_to='profile_images/', blank=True, null=True, validators=[FileExtensionValidator(['jpg', 'jpeg', 'png'])])
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['full_name']

    def __str__(self):
        return self.email

    def clean(self):
        super().clean()
        if self.profile_image and self.profile_image.size > 2 * 1024 * 1024:
            raise ValidationError({'profile_image': "حجم تصویر نباید بیش از ۲ مگابایت باشد."})

    def set_password(self, raw_password):
        if raw_password:
            validate_password(raw_password, self)
        super().set_password(raw_password)
