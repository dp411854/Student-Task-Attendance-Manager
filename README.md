# Student Task & Attendance Manager

A production-quality Django web application for students to manage daily
tasks and track attendance, with a full REST API (Django REST Framework)
and a responsive Bootstrap 5 dashboard.

## Features

- Register / Login / Logout (session auth, "remember me", password validation)
- Task CRUD with priority, status, search, filter (priority/status) and sort (newest/oldest/priority/deadline)
- Attendance CRUD with duplicate-date prevention and auto-calculated attendance percentage
- Dashboard with stat cards, attendance progress ring, task-completion doughnut chart (Chart.js), upcoming deadlines and recent activity
- Full REST API under `/api/` (register, login, logout, tasks, attendance, dashboard)
- User-scoped data — every student only ever sees their own tasks/attendance
- Django admin customized for managing students, tasks and attendance
- Dark mode toggle, toast notifications, pagination, mobile-responsive sidebar layout
- Profile page with avatar upload

## Tech Stack

Django 5 · Django REST Framework · MySQL (SQLite fallback for local dev) · Bootstrap 5 · Vanilla JS · Chart.js

## Project Structure

```
student_manager/
├── accounts/        # Auth, Profile model, register/login/logout, profile API
├── tasks/           # Task model, CRUD views, DRF ViewSet
├── attendance/       # Attendance model, CRUD views, DRF ViewSet
├── dashboard/        # Aggregated dashboard stats (HTML + API)
├── templates/         # All HTML templates (base layout, auth, dashboard, tasks, attendance)
├── static/            # CSS (style.css) and JS (main.js)
├── media/             # Uploaded avatars
├── requirements.txt
└── manage.py
```

## Setup

### 1. Create a virtual environment and install dependencies

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

> `mysqlclient` requires MySQL's development headers on your system
> (e.g. `sudo apt install default-libmysqlclient-dev build-essential pkg-config`
> on Ubuntu/Debian, or `brew install mysql-client pkg-config` on macOS).

### 2. Configure the database

**Option A — MySQL (default, as specified in the project brief):**

Create a database and set the following environment variables (a `.env`
file works if you use `python-dotenv`, or just export them in your shell):

```bash
export DB_NAME=student_manager_db
export DB_USER=root
export DB_PASSWORD=yourpassword
export DB_HOST=localhost
export DB_PORT=3306
```

Then create the database itself:

```sql
CREATE DATABASE student_manager_db CHARACTER SET utf8mb4;
```

**Option B — SQLite (zero setup, great for quickly trying the app):**

```bash
export USE_SQLITE=1
```

### 3. Run migrations and create a superuser

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### 4. Run the development server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` for the app and `http://127.0.0.1:8000/admin/`
for the Django admin panel.

## REST API Reference

All endpoints (except register/login) require an authenticated session
(log in via `/accounts/login/` in the browser, or `POST /api/login/`,
then reuse the session cookie / CSRF token for subsequent requests).

| Method | Endpoint                     | Description                  |
|--------|-------------------------------|-------------------------------|
| POST   | `/api/register/`              | Create a new student account |
| POST   | `/api/login/`                 | Log in                       |
| POST   | `/api/logout/`                | Log out                      |
| GET    | `/api/me/`                    | Current user + profile       |
| GET    | `/api/tasks/`                 | List tasks (search/filter/order) |
| POST   | `/api/tasks/`                 | Create a task                |
| GET    | `/api/tasks/{id}/`            | Retrieve a task              |
| PUT    | `/api/tasks/{id}/`            | Update a task                |
| DELETE | `/api/tasks/{id}/`            | Delete a task                |
| PATCH  | `/api/tasks/{id}/complete/`   | Mark task completed          |
| GET    | `/api/attendance/`            | List attendance records      |
| POST   | `/api/attendance/`            | Create an attendance record  |
| PUT    | `/api/attendance/{id}/`       | Update an attendance record  |
| DELETE | `/api/attendance/{id}/`       | Delete an attendance record  |
| GET    | `/api/dashboard/`             | Aggregated dashboard stats   |

`GET /api/tasks/` query params: `search=`, `priority=High|Medium|Low`,
`status=Pending|Completed`, `ordering=due_date|-due_date|created_at|priority`.

## Validation Rules

- Task title cannot be empty
- Due date cannot be in the past (on creation)
- Only one attendance record per student per date
- Email must be unique at registration
- Django's built-in password validators are enforced

## Notes on Bonus Features

This build focuses on a fully working core (auth, tasks, attendance,
dashboard, REST API, admin, responsive UI, dark mode, toasts, pagination,
avatar upload). The following bonus items from the original spec are
natural next steps and are not implemented out of the box, since they
require extra infrastructure (Celery/Redis, email backend, PDF/Excel
export libraries): email reminders, PDF/Excel export, calendar view,
password reset via email, task categories/tags, and AJAX-based updates.
The codebase is structured (serializers, ViewSets, service-style helper
functions like `dashboard/views.py:_stats_for`) to make adding these
straightforward.
