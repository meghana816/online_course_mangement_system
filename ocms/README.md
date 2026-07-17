# Online Course Management System (OCMS)

A Django-based mini project implementing full CRUD (Create, Read, Update, Delete)
operations for an Online Course Management System.

## Features
- **Courses**: create, list (with search + pagination), view detail, edit, delete
- **Instructors**: full CRUD, view courses they teach
- **Students**: full CRUD, view their enrollments
- **Enrollments**: link students to courses with status (Active/Completed/Dropped) and grade
- Dashboard with summary statistics
- Bootstrap 5 UI, responsive layout
- Django Admin panel for backend management
- SQLite database (no extra setup needed)

## Tech Stack
- Python 3 / Django 6
- SQLite
- Bootstrap 5 (via CDN)

## Project Structure
```
ocms/
├── manage.py
├── requirements.txt
├── ocms_project/        # project settings, root urls
└── courses/              # main app: models, views, forms, templates
    ├── models.py         # Course, Instructor, Student, Enrollment
    ├── views.py           # class-based CRUD views
    ├── forms.py
    ├── urls.py
    ├── admin.py
    ├── templates/courses/
    ├── static/courses/
    └── management/commands/seed_data.py   # sample data loader
```

## Setup Instructions

1. **Create and activate a virtual environment** (recommended)
   ```
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```
   pip install -r requirements.txt
   ```

3. **Apply migrations**
   ```
   python manage.py migrate
   ```

4. **(Optional) Load sample data**
   ```
   python manage.py seed_data
   ```

5. **(Optional) Create an admin user**
   ```
   python manage.py createsuperuser
   ```
   A default admin account is already included in the provided database:
   - Username: `admin`
   - Password: `admin123`

   Change this password before any real deployment.

6. **Run the development server**
   ```
   python manage.py runserver
   ```

7. Open your browser at `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## CRUD URL Map
| Entity      | List              | Add                   | Detail              | Edit                       | Delete                       |
|-------------|-------------------|-----------------------|---------------------|-----------------------------|-------------------------------|
| Course      | /courses/         | /courses/add/         | /courses/<id>/      | /courses/<id>/edit/         | /courses/<id>/delete/         |
| Instructor  | /instructors/     | /instructors/add/     | /instructors/<id>/  | /instructors/<id>/edit/     | /instructors/<id>/delete/     |
| Student     | /students/        | /students/add/        | /students/<id>/     | /students/<id>/edit/        | /students/<id>/delete/        |
| Enrollment  | /enrollments/     | /enrollments/add/     | —                   | /enrollments/<id>/edit/     | /enrollments/<id>/delete/     |

## Notes for Submission
- This follows standard JNTU-H mini-project conventions (Django + SQLite + Bootstrap).
- The database included already has sample data seeded; delete `db.sqlite3` and
  re-run `migrate` + `seed_data` for a fresh start.
