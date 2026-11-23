from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Student


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Extra", {"fields": ("full_name",)}),
    )
    list_display = ("username", "full_name", "email", "is_staff")


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("name", "age", "course", "emial", "phone_no")
    search_fields = ("name", "emial", "course")
