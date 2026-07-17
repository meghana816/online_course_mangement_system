from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q

from .models import Course, Instructor, Student, Enrollment
from .forms import CourseForm, InstructorForm, StudentForm, EnrollmentForm


def dashboard(request):
    context = {
        'course_count': Course.objects.count(),
        'instructor_count': Instructor.objects.count(),
        'student_count': Student.objects.count(),
        'enrollment_count': Enrollment.objects.count(),
        'recent_courses': Course.objects.order_by('-created_at')[:5],
    }
    return render(request, 'courses/dashboard.html', context)


# ---------- Course CRUD ----------
class CourseListView(ListView):
    model = Course
    template_name = 'courses/course_list.html'
    context_object_name = 'courses'
    paginate_by = 8

    def get_queryset(self):
        qs = super().get_queryset().select_related('instructor')
        q = self.request.GET.get('q')
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(code__icontains=q))
        return qs


class CourseDetailView(DetailView):
    model = Course
    template_name = 'courses/course_detail.html'
    context_object_name = 'course'


class CourseCreateView(SuccessMessageMixin, CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'courses/course_form.html'
    success_message = "Course '%(title)s' created successfully."


class CourseUpdateView(SuccessMessageMixin, UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'courses/course_form.html'
    success_message = "Course '%(title)s' updated successfully."


class CourseDeleteView(DeleteView):
    model = Course
    template_name = 'courses/course_confirm_delete.html'
    success_url = reverse_lazy('course-list')


# ---------- Instructor CRUD ----------
class InstructorListView(ListView):
    model = Instructor
    template_name = 'courses/instructor_list.html'
    context_object_name = 'instructors'


class InstructorDetailView(DetailView):
    model = Instructor
    template_name = 'courses/instructor_detail.html'
    context_object_name = 'instructor'


class InstructorCreateView(SuccessMessageMixin, CreateView):
    model = Instructor
    form_class = InstructorForm
    template_name = 'courses/instructor_form.html'
    success_url = reverse_lazy('instructor-list')
    success_message = "Instructor '%(name)s' added."


class InstructorUpdateView(SuccessMessageMixin, UpdateView):
    model = Instructor
    form_class = InstructorForm
    template_name = 'courses/instructor_form.html'
    success_url = reverse_lazy('instructor-list')
    success_message = "Instructor '%(name)s' updated."


class InstructorDeleteView(DeleteView):
    model = Instructor
    template_name = 'courses/instructor_confirm_delete.html'
    success_url = reverse_lazy('instructor-list')


# ---------- Student CRUD ----------
class StudentListView(ListView):
    model = Student
    template_name = 'courses/student_list.html'
    context_object_name = 'students'
    paginate_by = 10


class StudentDetailView(DetailView):
    model = Student
    template_name = 'courses/student_detail.html'
    context_object_name = 'student'


class StudentCreateView(SuccessMessageMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'courses/student_form.html'
    success_url = reverse_lazy('student-list')
    success_message = "Student '%(name)s' added."


class StudentUpdateView(SuccessMessageMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'courses/student_form.html'
    success_url = reverse_lazy('student-list')
    success_message = "Student '%(name)s' updated."


class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'courses/student_confirm_delete.html'
    success_url = reverse_lazy('student-list')


# ---------- Enrollment CRUD ----------
class EnrollmentListView(ListView):
    model = Enrollment
    template_name = 'courses/enrollment_list.html'
    context_object_name = 'enrollments'

    def get_queryset(self):
        return super().get_queryset().select_related('student', 'course')


class EnrollmentCreateView(SuccessMessageMixin, CreateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'courses/enrollment_form.html'
    success_url = reverse_lazy('enrollment-list')
    success_message = "Enrollment created."


class EnrollmentUpdateView(SuccessMessageMixin, UpdateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'courses/enrollment_form.html'
    success_url = reverse_lazy('enrollment-list')
    success_message = "Enrollment updated."


class EnrollmentDeleteView(DeleteView):
    model = Enrollment
    template_name = 'courses/enrollment_confirm_delete.html'
    success_url = reverse_lazy('enrollment-list')
