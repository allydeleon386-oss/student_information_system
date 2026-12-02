from django.contrib import admin

from .models import Student, Teacher


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("record_code", "first_name", "last_name", "course", "email")
    search_fields = ("record_code", "first_name", "last_name", "email", "course")
    list_filter = ("course",)


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("record_code", "first_name", "last_name", "subject", "email")
    search_fields = ("record_code", "first_name", "last_name", "email", "subject")
