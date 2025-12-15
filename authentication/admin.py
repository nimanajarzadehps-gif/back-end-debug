from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.html import format_html
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ('email', 'full_name', 'role', 'is_staff', 'is_active', 'date_joined', 'profile_preview')
    list_filter = ('role', 'is_staff', 'is_active', 'date_joined')
    ordering = ('-date_joined',)
    search_fields = ('email', 'full_name')
    readonly_fields = ('date_joined',)

    fieldsets = (
        ('اطلاعات ورود', {'fields': ('email', 'password')}),
        ('اطلاعات شخصی', {'fields': ('full_name', 'profile_image', 'role')}),
        ('سطح دسترسی', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('تاریخ‌ها', {'fields': ('last_login', 'date_joined')}),
    )

    add_fieldsets = (
        ('افزودن کاربر جدید', {
            'classes': ('wide',),
            'fields': ('email', 'full_name', 'role', 'profile_image', 'password1', 'password2', 'is_active', 'is_staff'),
        }),
    )

    def profile_preview(self, obj):
        if obj.profile_image:
            return format_html('<img src="{}" width="40" height="40" style="border-radius:50%;" />', obj.profile_image.url)
        return "—"
    profile_preview.short_description = "عکس پروفایل"
