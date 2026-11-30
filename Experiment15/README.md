# Experiment 15: Django To-Do App with External API Integration and Testing

A Django to-do list application that lets you add, toggle, and delete tasks. It also includes an endpoint that fetches data from an external API with timeout and error handling, plus a unit test suite that covers the models, views, and the external call (using mocks).

## Features

- View all tasks, newest first
- Add a new task
- Toggle a task between complete and incomplete
- Delete a task
- Django admin integration for managing tasks
- External API endpoint (`/external/<post_id>/`) backed by JSONPlaceholder
  - 2-second request timeout
  - Graceful error handling (timeout, unavailable service, invalid JSON) returning HTTP 503
- Automated tests (9 tests) including mocked external API calls

## Tech Stack

- Python 3.12
- Django
- SQLite (default Django database)
- `requests` for the external API call

## Project Structure

```
Experiment15/
├── manage.py
├── db.sqlite3                 # created after running migrations
├── todo_project/              # project configuration
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── todo/                      # the app
    ├── __init__.py
    ├── admin.py               # registers Task in the admin site
    ├── apps.py
    ├── models.py              # Task model
    ├── urls.py                # app routes
    ├── utils.py               # external API helper
    ├── views.py               # task views + external data view
    ├── tests.py               # unit tests
    └── templates/todo/
        ├── task_list.html
        └── add_task.html
        └── base.html
        └── header.html
```

## Getting Started

### 1. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate        # macOS / Linux
# venv\Scripts\activate         # Windows
```

### 2. Install dependencies

```bash
pip install django requests
```

### 3. Apply migrations

```bash
python manage.py makemigrations todo
python manage.py migrate
```

### 4. (Optional) Create an admin user

```bash
python manage.py createsuperuser
```

### 5. Run the development server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

## URL Routes

| URL                      | View                 | Description                                  |
|--------------------------|----------------------|----------------------------------------------|
| `/`                      | `task_list`          | Show all tasks                               |
| `/add/`                  | `add_task`           | Show the add form (GET) / create task (POST) |
| `/toggle/<task_id>/`     | `toggle_task`        | Flip a task's completed status               |
| `/delete/<task_id>/`     | `delete_task`        | Delete a task                                |
| `/external/<post_id>/`   | `external_data_view` | Fetch a post from JSONPlaceholder as JSON    |
| `/admin/`                | Django admin         | Manage tasks                                 |

## Data Model

**Task**

| Field        | Type                 | Notes                  |
|--------------|----------------------|------------------------|
| `title`      | `CharField(200)`     | Task description       |
| `completed`  | `BooleanField`       | Defaults to `False`    |
| `created_at` | `DateTimeField`      | Set automatically      |

## External API Integration

`todo/utils.py` contains `get_external_data(post_id)`, which calls:

```
https://jsonplaceholder.typicode.com/posts/<post_id>
```

It always returns a dictionary of the form `{"data": ..., "error": ...}`:

| Situation               | `error` value                            |
|-------------------------|------------------------------------------|
| Success                 | `None`                                   |
| Request timed out (2s)  | `External service timed out`             |
| Network / HTTP error    | `External service is unavailable`        |
| Response is not JSON    | `External service returned invalid JSON` |

The view `external_data_view` returns the data as JSON on success, or `{"error": "..."}` with status **503** on failure.

Try it: <http://127.0.0.1:8000/external/1/>

Example response:

```json
{
  "userId": 1,
  "id": 1,
  "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit",
  "body": "quia et suscipit ..."
}
```

## Running the Tests

```bash
python manage.py test todo
```

Expected output:

```
Found 9 test(s).
...
Ran 9 tests
OK
```

### What is tested

| Test class          | Covers                                                                           |
|---------------------|----------------------------------------------------------------------------------|
| `TaskModelTest`     | Task creation, default `completed=False`, `__str__`                              |
| `TaskViewTest`      | List page (200), add (302 + saved), toggle, delete, toggle on missing task (404) |
| `ExternalDataTests` | Successful external call and timeout handling, using `unittest.mock.patch` so no real network request is made |

## Known Limitations / Possible Improvements

- `toggle_task` and `delete_task` change data via GET requests. Using POST (with CSRF protection) is safer.
- `delete_task` uses `Task.objects.get`, so a non-existent id raises a server error. `get_object_or_404` (as used in `toggle_task`) would return a clean 404.
- `settings.py` is configured for development only (`DEBUG = True`, empty `ALLOWED_HOSTS`, hard-coded `SECRET_KEY`). Change these before any deployment.
- The `MAILERS` block in `settings.py` is not a standard Django setting. To send emails to the console, use `EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'`.

## Author

Kanika Agarwal