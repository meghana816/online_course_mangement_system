from django.core.management.base import BaseCommand
from courses.models import Instructor, Student, Course, Enrollment


class Command(BaseCommand):
    help = 'Populate the database with sample data for demonstration purposes.'

    def handle(self, *args, **options):
        Enrollment.objects.all().delete()
        Course.objects.all().delete()
        Student.objects.all().delete()
        Instructor.objects.all().delete()

        i1 = Instructor.objects.create(name='Dr. Anitha Rao', email='anitha.rao@ocms.edu',
                                        department='Computer Science',
                                        bio='Specializes in databases and web technologies.')
        i2 = Instructor.objects.create(name='Prof. Karthik Menon', email='karthik.menon@ocms.edu',
                                        department='Information Technology',
                                        bio='Teaches AI/ML and data structures.')

        c1 = Course.objects.create(title='Python Programming Fundamentals', code='CS101',
                                    description='Introduction to Python for beginners.',
                                    instructor=i1, level='BEG', duration_weeks=6, credits=3)
        c2 = Course.objects.create(title='Web Development with Django', code='CS201',
                                    description='Build full-stack web apps with Django and SQLite.',
                                    instructor=i1, level='INT', duration_weeks=8, credits=4)
        c3 = Course.objects.create(title='Machine Learning Basics', code='CS301',
                                    description='Foundations of ML algorithms and model building.',
                                    instructor=i2, level='ADV', duration_weeks=10, credits=4)

        s1 = Student.objects.create(name='Priya Sharma', email='priya.sharma@student.ocms.edu', roll_number='CSE001')
        s2 = Student.objects.create(name='Rahul Verma', email='rahul.verma@student.ocms.edu', roll_number='CSE002')
        s3 = Student.objects.create(name='Sneha Reddy', email='sneha.reddy@student.ocms.edu', roll_number='CSE003')

        Enrollment.objects.create(student=s1, course=c1, status='COMPLETED', grade='A')
        Enrollment.objects.create(student=s1, course=c2, status='ACTIVE')
        Enrollment.objects.create(student=s2, course=c1, status='ACTIVE')
        Enrollment.objects.create(student=s3, course=c3, status='ACTIVE')

        self.stdout.write(self.style.SUCCESS('Sample data created successfully.'))
