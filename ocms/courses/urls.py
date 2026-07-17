from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    # Courses
    path('courses/', views.CourseListView.as_view(), name='course-list'),
    path('courses/add/', views.CourseCreateView.as_view(), name='course-add'),
    path('courses/<int:pk>/', views.CourseDetailView.as_view(), name='course-detail'),
    path('courses/<int:pk>/edit/', views.CourseUpdateView.as_view(), name='course-edit'),
    path('courses/<int:pk>/delete/', views.CourseDeleteView.as_view(), name='course-delete'),

    # Instructors
    path('instructors/', views.InstructorListView.as_view(), name='instructor-list'),
    path('instructors/add/', views.InstructorCreateView.as_view(), name='instructor-add'),
    path('instructors/<int:pk>/', views.InstructorDetailView.as_view(), name='instructor-detail'),
    path('instructors/<int:pk>/edit/', views.InstructorUpdateView.as_view(), name='instructor-edit'),
    path('instructors/<int:pk>/delete/', views.InstructorDeleteView.as_view(), name='instructor-delete'),

    # Students
    path('students/', views.StudentListView.as_view(), name='student-list'),
    path('students/add/', views.StudentCreateView.as_view(), name='student-add'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student-detail'),
    path('students/<int:pk>/edit/', views.StudentUpdateView.as_view(), name='student-edit'),
    path('students/<int:pk>/delete/', views.StudentDeleteView.as_view(), name='student-delete'),

    # Enrollments
    path('enrollments/', views.EnrollmentListView.as_view(), name='enrollment-list'),
    path('enrollments/add/', views.EnrollmentCreateView.as_view(), name='enrollment-add'),
    path('enrollments/<int:pk>/edit/', views.EnrollmentUpdateView.as_view(), name='enrollment-edit'),
    path('enrollments/<int:pk>/delete/', views.EnrollmentDeleteView.as_view(), name='enrollment-delete'),
]
