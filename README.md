# Student Exam System

A Django web application for students to login and fill exam forms with a white and green UI theme.

## Features

- Student login system (using Django admin credentials)
- Dashboard with welcome information
- Exam form submission with fields:
  - Full Name
  - Course
  - Year
  - Address
  - Phone Number
- White and green color scheme throughout the application
- Form submissions saved to database
- Admin panel to view submissions

## Setup Instructions

### Prerequisites
- Python 3.8+
- Django 5.2+

### Installation & Running

1. **Install dependencies** (if not already installed):
   ```bash
   pip install django
   ```

2. **Run migrations**:
   ```bash
   python manage.py migrate
   python manage.py makemigrations students
   python manage.py migrate
   ```

3. **Create a superuser** (already created):
   - Username: `admin`
   - Password: `admin123`

4. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

5. **Access the application**:
   - Application: `http://localhost:8000/`
   - Admin Panel: `http://localhost:8000/admin/`

## Login Credentials

- **Username**: sanket18
- **Password**: sanket@18

## Project Structure

```
exam_system/
├── students/          # Students app
│   ├── migrations/    # Database migrations
│   ├── templates/     # HTML templates
│   │   └── students/
│   │       ├── login.html
│   │       ├── dashboard.html
│   │       ├── exam_form.html
│   │       └── success.html
│   ├── models.py      # ExamSubmission model
│   ├── views.py       # Views for login, dashboard, exam form
│   ├── forms.py       # Form for exam submission
│   ├── urls.py        # URL routing
│   └── admin.py       # Admin configuration
├── exam_system/       # Main project
│   ├── settings.py    # Project settings
│   ├── urls.py        # Main URL routing
│   └── other files
└── manage.py         # Django management script
```

## Color Scheme

- **Primary Green**: #22c55e
- **Dark Green**: #16a34a
- **White**: #ffffff
- **Light Gray Background**: #f9fafb

## Workflow

1. User visits the application at `http://localhost:8000/`
2. Login page appears with green and white styling
3. User enters credentials (admin/admin123)
4. Dashboard displays welcome message, logout button, and exam form button
5. User clicks "Fill Exam Form" button
6. Form page opens with fields for student information
7. User fills and submits the form
8. Success page appears confirming submission
9. User can return to dashboard or logout

## API Endpoints

- `/` - Login page
- `/dashboard/` - Dashboard (requires login)
- `/exam-form/` - Exam form (requires login)
- `/logout/` - Logout

## Admin Panel

Access the admin panel at `/admin/` with credentials:
- Username: admin
- Password: admin123

View all submitted exam forms in the admin panel with search and filter capabilities.
