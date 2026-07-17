from django import forms
from .models import Course, Instructor, Student, Enrollment

BASE_WIDGET_CLASS = 'form-control'
SELECT_WIDGET_CLASS = 'form-select'


class BootstrapFormMixin:
    """Applies Bootstrap classes to all fields automatically."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            widget = field.widget
            if isinstance(widget, (forms.Select, forms.SelectMultiple)):
                widget.attrs.setdefault('class', SELECT_WIDGET_CLASS)
            elif isinstance(widget, forms.CheckboxInput):
                widget.attrs.setdefault('class', 'form-check-input')
            else:
                widget.attrs.setdefault('class', BASE_WIDGET_CLASS)


class CourseForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'code', 'description', 'instructor', 'level',
                  'duration_weeks', 'credits', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class InstructorForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Instructor
        fields = ['name', 'email', 'department', 'bio']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 3}),
        }


class StudentForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'roll_number']


class EnrollmentForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ['student', 'course', 'status', 'grade']
