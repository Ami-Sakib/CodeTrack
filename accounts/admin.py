
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = (
        'username',
        'email',
        'first_name',
        'last_name',
        'role',
        'instructor_approved',
        'is_staff',
    )

    list_filter = (
        'role',
        'instructor_approved',
        'is_staff',
        'is_active',
    )

    fieldsets = UserAdmin.fieldsets + (
        ('CodeTrack Information', {
            'fields': ('role', 'instructor_approved'),
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('CodeTrack Information', {
            'fields': ('role', 'instructor_approved'),
        }),
    )
