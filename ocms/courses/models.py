from django.db import models
from django.urls import reverse


class Instructor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('instructor-detail', args=[self.pk])


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    roll_number = models.CharField(max_length=30, unique=True)
    date_joined = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.roll_number})"

    def get_absolute_url(self):
        return reverse('student-detail', args=[self.pk])


class Course(models.Model):
    LEVEL_CHOICES = [
        ('BEG', 'Beginner'),
        ('INT', 'Intermediate'),
        ('ADV', 'Advanced'),
    ]

    title = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    instructor = models.ForeignKey(
        Instructor, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='courses'
    )
    level = models.CharField(max_length=3, choices=LEVEL_CHOICES, default='BEG')
    duration_weeks = models.PositiveIntegerField(default=4)
    credits = models.PositiveIntegerField(default=3)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return f"{self.code} - {self.title}"

    def get_absolute_url(self):
        return reverse('course-detail', args=[self.pk])

    @property
    def enrolled_count(self):
        return self.enrollments.count()


class Enrollment(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('COMPLETED', 'Completed'),
        ('DROPPED', 'Dropped'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='ACTIVE')
    enrolled_on = models.DateField(auto_now_add=True)
    grade = models.CharField(max_length=5, blank=True)

    class Meta:
        unique_together = ('student', 'course')
        ordering = ['-enrolled_on']

    def __str__(self):
        return f"{self.student.name} -> {self.course.code}"

    def get_absolute_url(self):
        return reverse('enrollment-list')
