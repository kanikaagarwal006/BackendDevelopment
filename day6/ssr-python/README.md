# Day 6: Server-Side Rendering (SSR) with Python

A small **FastAPI** app that demonstrates server-side rendering using **Jinja2** templates. The server fills HTML templates with data and sends finished pages to the browser, with static files (CSS and images) served from a `static` folder.

## What This Demonstrates

- Rendering HTML templates with `Jinja2Templates`
- Passing data from routes into templates
- Printing values with `{{ }}`, and using `{% if %}` / `{% for %}` blocks
- Jinja2 filters such as `|length`
- Serving static files (CSS, images) with `StaticFiles`
- Passing a live Python `datetime` object into a page

## Tech Stack

- Python 3
- FastAPI
- Jinja2
- Uvicorn

## Project Structure

```
Day6-SSR-Python/
├── main.py                  # FastAPI app and routes
├── templates/
│   ├── home.html            # Greeting page with logo
│   ├── datetime.html        # Current date and time
│   └── students.html        # Student table (loops and conditionals)
└── static/
    ├── css/
    │   └── style.css        # Stylesheet used by home.html
    └── images/
        └── logo.png         # Logo shown on the home page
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
pip install fastapi uvicorn jinja2
```

### 3. Run the app

```bash
python main.py
```

or, equivalently:

```bash
uvicorn main:app --reload
```

Open **http://127.0.0.1:8000** in your browser. The server runs on port 8000 with auto-reload enabled.

## Routes

| Route        | Template        | Data passed       | Description                                  |
|--------------|-----------------|-------------------|----------------------------------------------|
| `/`          | `home.html`     | `name`            | Shows a logo and "Hello, Aarav!"             |
| `/datetime`  | `datetime.html` | `now`             | Shows the current server date and time       |
| `/static/*`  | (static files)  | –                 | Serves CSS and images                        |

### Students template

`students.html` expects a list called `students`, where each item has `id`, `name`, and `branch`. It shows:

- "No students found." when the list is empty
- Otherwise, the total count and a table of students

Example data:

| ID | Name  | Branch |
|----|-------|--------|
| 1  | Aarav | CSE    |
| 2  | Diya  | ECE    |
| 3  | Rohan | IT     |

To use it, add a route to `main.py`:

```python
@app.get("/students", response_class=HTMLResponse)
def students_page(request: Request):
    students = [
        {"id": 1, "name": "Aarav", "branch": "CSE"},
        {"id": 2, "name": "Diya", "branch": "ECE"},
        {"id": 3, "name": "Rohan", "branch": "IT"},
    ]
    return templates.TemplateResponse(request, "students.html", {
        "request": request,
        "students": students,
    })
```

## How It Works

1. The browser requests a URL such as `/datetime`.
2. FastAPI matches the route and calls `templates.TemplateResponse(request, "datetime.html", {...})`.
3. Jinja2 runs the template on the server and replaces the placeholders with real values.
4. The finished HTML is returned to the browser.

Key Jinja2 syntax used:

| Syntax                      | Purpose                    | Example                          |
|-----------------------------|----------------------------|----------------------------------|
| `{{ value }}`               | Output a value (auto-escaped) | `{{ name }}`                  |
| `{% if %} ... {% endif %}`  | Conditional content        | `{% if students\|length == 0 %}` |
| `{% for %} ... {% endfor %}`| Loop over a list           | `{% for student in students %}`  |
| `{{ list\|length }}`        | Filter: count of items     | `{{ students\|length }}`         |

## Notes

- `home.html` links `/static/css/style.css` and `/static/images/logo.png`, so both files must exist in the `static` folder. FastAPI raises an error at startup if the `static` directory itself is missing.
- The `students.html` template is not connected to a route in the current `main.py` (see the example above).
- `/datetime` shows the raw Python `datetime` value, including microseconds. To format it, use `now.strftime(...)` in the route or template.
- Data is hard-coded; there is no database.

## License

For educational use.