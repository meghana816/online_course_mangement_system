from django.contrib import admin
from .models import Course, Instructor, Student, Enrollment


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'title', 'instructor', 'level', 'credits', 'is_active')
    list_filter = ('level', 'is_active')
    search_fields = ('title', 'code')


@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'department')
    search_fields = ('name', 'email')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll_number', 'email', 'date_joined')
    search_fields = ('name', 'roll_number', 'email')


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'status', 'enrolled_on', 'grade')
    list_filter = ('status',)
