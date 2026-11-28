# Day 10 – Django Student Management API: Authentication, Permissions and Testing

A Django project (`student_system`) with a `students` app that exposes simple JSON endpoints. It covers **URL routing**, **function-based views**, the **Django ORM model**, the **admin site**, **authentication and authorization** (login required, staff only, permission based), a helper for **calling an external API safely**, and **automated tests** (including mocking).

## Environment

| Item | Value |
|------|-------|
| Framework | Django 6.1.2 |
| Database | SQLite (`db.sqlite3`) |
| Extra package | `requests` (used in `utils.py` and tests) |

## Project Structure

```
student_system/                 # project root (contains manage.py)
├── manage.py
├── db.sqlite3
├── student_system/             # project configuration package
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── students/                   # app
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── utils.py
│   ├── tests.py
│   └── migrations/             # created by makemigrations
└── templates/
    └── registration/
        └── login.html          # login page used by /accounts/login/
```

> `settings.py`, `urls.py`, `wsgi.py` and `asgi.py` belong in the inner `student_system/` folder; `admin.py`, `models.py`, `views.py`, `utils.py` and `tests.py` belong in `students/`.

## Setup and Run

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install django requests

python manage.py makemigrations students
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The server runs at <http://127.0.0.1:8000/>.

Run the tests:

```bash
python manage.py test
```

---

## 1. Model (`students/models.py`)

```python
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name
```

| Field | Type | Notes |
|-------|------|-------|
| `name` | `CharField` | max 100 characters |
| `email` | `EmailField` | must be unique |
| `course` | `CharField` | max 100 characters |
| `age` | `IntegerField` | |

`__str__` makes each student show up by name in the admin site. The model is registered in `admin.py` with `admin.site.register(Student)`, so you can manage students at `/admin/`.

---

## 2. URL Routes (`student_system/urls.py`)

| URL | View | Access | Description |
|-----|------|--------|-------------|
| `/admin/` | Django admin | Staff | Admin site |
| `/accounts/` | `django.contrib.auth.urls` | Public | Login, logout, password views |
| `/` | `index` | Public | Welcome message, version and status |
| `/health/` | `health_check` | Public | `{"status": "ok"}` |
| `/students/<int:student_id>/` | `student_detail` | Public | Returns the ID from the URL |
| `/secure-data/` | `secure_data_view` | Logged in | Returns the username |
| `/staff-data/` | `staff_data_view` | Staff only | Staff access message |
| `/student-records/` | `student_records_view` | Needs `students.view_student` permission | Student record access message |

`<int:student_id>` is a **path converter**: it accepts only integers and passes the value to the view as an argument.

---

## 3. Views (`students/views.py`)

All views return `JsonResponse` objects.

### Public endpoints

```python
def index(request):
    return JsonResponse({"message": "Welcome to the Student Management API",
                         "version": "1.0", "status": "running"})
```

`health_check` returns `{"status": "ok"}`, which is commonly used by monitoring tools. `student_detail` returns `{"student_id": <id>}`.

### Protected endpoints – three levels of access control

| Decorator | Who can access | If not allowed |
|-----------|----------------|----------------|
| `@login_required` | Any authenticated user | Redirects to `LOGIN_URL` (`/accounts/login/`) |
| `@staff_member_required` | Users with `is_staff=True` | Redirects to the admin login page |
| `@permission_required('students.view_student', raise_exception=True)` | Users with that specific permission | Returns **403 Forbidden** |

`students.view_student` is a permission that Django creates automatically for the `Student` model (`<app>.<action>_<model>`). Grant it to a user in the admin site under **Users → User permissions**.

### Expected responses

| Request | Result |
|---------|--------|
| `GET /` | `{"message": "Welcome to the Student Management API", "version": "1.0", "status": "running"}` |
| `GET /health/` | `{"status": "ok"}` |
| `GET /students/42/` | `{"student_id": 42}` |
| `GET /secure-data/` (not logged in) | 302 redirect to `/accounts/login/?next=/secure-data/` |
| `GET /secure-data/` (logged in) | `{"message": "You are authenticated.", "username": "..."}` |
| `GET /staff-data/` (staff) | `{"message": "Staff access granted."}` |
| `GET /student-records/` (without permission) | 403 Forbidden |
| `GET /student-records/` (with permission) | `{"message": "Student record access granted."}` |

---

## 4. Authentication Settings (`settings.py`)

```python
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/student-records/'
LOGOUT_REDIRECT_URL = '/'
```

| Setting | Purpose |
|---------|---------|
| `LOGIN_URL` | Where unauthenticated users are sent |
| `LOGIN_REDIRECT_URL` | Where users go after logging in |
| `LOGOUT_REDIRECT_URL` | Where users go after logging out |

Other settings worth noting:

- `INSTALLED_APPS` includes the `students` app along with the built-in admin, auth, contenttypes, sessions, messages and staticfiles apps.
- `TEMPLATES['DIRS']` points to a `templates/` folder in the project root.
- `MIDDLEWARE` includes `SessionMiddleware`, `CsrfViewMiddleware` and `AuthenticationMiddleware`, which support login, sessions and CSRF protection.
- `DATABASES` uses SQLite (`db.sqlite3`).

### Login template

`django.contrib.auth.urls` provides the login view but **no template**, so the project adds `templates/registration/login.html`:

```html
<h2>Login</h2>
<form method="post">
  {% csrf_token %}
  {{ form.as_p }}
  <button type="submit">Login</button>
</form>
```

---

## 5. External Service Helper (`students/utils.py`)

```python
def get_external_data(user_id):
    try:
        response = requests.get(f"https://jsonplaceholder.typicode.com/users/{user_id}", timeout=5)
        response.raise_for_status()
        return {"data": response.json(), "error": None}
    except requests.Timeout:
        return {"data": None, "error": "External service timed out"}
    except requests.RequestException:
        return {"data": None, "error": "External service failed"}
```

Safe handling of a third-party API call:

| Situation | Returned value |
|-----------|----------------|
| Success | `{"data": <json>, "error": None}` |
| Timeout (over 5 seconds) | `{"data": None, "error": "External service timed out"}` |
| Any other request failure (HTTP error, connection error) | `{"data": None, "error": "External service failed"}` |

The function never raises an exception to the caller, and `timeout=5` prevents the request from hanging forever. `Timeout` is caught before `RequestException` because it is a more specific subclass.

---

## 6. Tests (`students/tests.py`)

Run with `python manage.py test`.

| Test class | Test | What it checks |
|------------|------|----------------|
| `StudentAPITest` | `test_health_endpoint` | `/health/` returns 200 and `status == "ok"` |
| `StudentRouteTest` | `test_student_detail_returns_id` | `/students/42/` returns 200 and `student_id == 42` |
| `ExternalServiceTest` | `test_timeout_returns_safe_error` | A `requests.Timeout` gives `data=None` and the timeout error message |
| `ExternalServiceTest` | `test_success_returns_data` | A successful call returns the data and `error=None` |

Techniques used:

- `TestCase` provides a test client (`self.client`) and a temporary test database; `SimpleTestCase` is used when no database is needed.
- `reverse("health-check")` builds URLs from route **names**, so tests don't break if the path changes.
- `@patch("students.utils.requests.get")` **mocks** the network call, making the tests fast and independent of the internet. The mock is patched where it is *used* (`students.utils`).
- `side_effect = requests.Timeout` makes the mock raise an exception to simulate a timeout.

---

## Output and Test Results (from the screenshots)

### Development server

```bash
python manage.py runserver
```

The development server prints a warning that it must not be used in production. This is expected.

### Endpoints in the browser

| URL | Result shown |
|-----|--------------|
| `/` (first version) | Plain text: "Welcome to the Student Management API (Django)" – the server log shows `"GET / HTTP/1.1" 200 46` |
| `/` (final version) | JSON: `message` "Welcome to the Student Management API", `version` "1.0", `status` "running" |
| `/health/` | `{"status": "ok"}` |
| `/accounts/login/` | Login page with Username and Password fields and a **Login** button (from `login.html`) |
| `/secure-data/` (logged in) | `"You are authenticated."` with the logged-in username |
| `/staff-data/` (staff user) | `{"message": "Staff access granted."}` |
| `/student-records/` (no permission) | **403 Forbidden** – the server log shows `django.core.exceptions.PermissionDenied` and `"GET /student-records/ HTTP/1.1" 403 135` |
| `/student-records/` (after permission granted) | `{"message": "Student record access granted."}` |

### Granting the permission

The server log shows how the 403 became a 200:

1. `GET /student-records/` → **403** (user lacks `students.view_student`)
2. Logged in to `/admin/` and opened the user's change page (`/admin/auth/user/2/change/`)
3. Saved the user with the permission added (`POST` → 302)
4. `GET /student-records/` → **200**

### Tests

Running a single test class, then all tests in the app, then the whole project:

```bash
python manage.py test students.tests.StudentAPITest
python manage.py test students.tests.StudentRouteTest
python manage.py test students -v 2        # verbose
python manage.py check                     # system check
python manage.py test                      # all tests
```

| Run | Result |
|-----|--------|
| `StudentAPITest` (first attempt) | **FAILED** – `AssertionError: 201 != 200` in `test_health_endpoint` |
| `StudentAPITest` (after fixing) | **OK** |
| `StudentRouteTest` | **OK** – 1 test |
| `test students -v 2` | **OK** – 2 tests (`test_health_endpoint`, `test_student_detail_returns_id`); the test database is created in memory and Django's built-in migrations are applied first |
| `manage.py check` | "System check identified no issues (0 silenced)" |
| `manage.py test` (all) | **OK** – 4 tests in 0.008s |

The first failure happened because the health view returned status `201` while the test expected `200`. Fixing the view so that it returns the default `200` made the test pass, which is a good example of a test catching a bug.

The `python -m pip show requests` command checks that `requests` is installed, because `utils.py` and its tests depend on it.

---

## Key Concepts

| Concept | Where |
|---------|-------|
| Project vs app | `student_system` (project) and `students` (app) |
| ORM model | `Student` |
| Admin site | `admin.site.register(Student)` |
| URL routing with converters | `path('students/<int:student_id>/', ...)` |
| Named URLs | `name='health-check'`, used with `reverse()` |
| JSON responses | `JsonResponse` |
| Authentication | `django.contrib.auth.urls`, `@login_required` |
| Authorization | `@staff_member_required`, `@permission_required` |
| Error handling for external APIs | `timeout`, `raise_for_status()`, `try/except` |
| Unit testing and mocking | `TestCase`, `SimpleTestCase`, `unittest.mock.patch` |

## Notes and Possible Improvements

- **Secret key is exposed:** `SECRET_KEY` is hard-coded and `DEBUG = True`. This is fine for development, but never commit a real key or run with debug on in production; load these from environment variables.
- **`ALLOWED_HOSTS` is empty:** this works only while `DEBUG = True`. Set it when deploying.
- **Redirect after login:** `LOGIN_REDIRECT_URL` points to `/student-records/`, which needs the `students.view_student` permission. A normal user without it will see a 403 right after logging in (as seen in the server log before the permission was granted).
- **`student_detail` doesn't use the database:** it only echoes the ID. A fuller version would use `get_object_or_404(Student, pk=student_id)`.
- **`MAILERS` in `settings.py`:** Django's usual setting for the console email backend is `EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'`. Check your Django version's documentation to confirm that `MAILERS` works as intended.
- **`requests` must be installed:** `utils.py` and the tests import it, and it is not part of Django.
- **Missing coverage:** tests for the protected routes (redirect when logged out, 403 without permission, success with permission) would complete the suite.
- **Duplicate `__init__.py` files:** both are empty and expected, one in each package folder.

## Learning Outcomes

- Structure a Django project and app.
- Define models and register them in the admin site.
- Create routes and JSON views.
- Restrict access using login, staff and permission checks.
- Handle failures from external services gracefully.
- Write automated tests and use mocks to isolate external dependencies.