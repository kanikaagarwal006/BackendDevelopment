# Day 9 – Backend Development: Data Validation & ORMs

Practice with **request validation in FastAPI (Pydantic)**, **schema definition and validation in Mongoose (MongoDB)**, and **ORM-based CRUD in SQLAlchemy (SQLite)**. The FastAPI endpoint was tested with the Swagger UI, a browser `fetch` call and Postman.

## Files

| File | Description |
|------|-------------|
| `fastapi_model.py` | FastAPI app with Pydantic models and a `POST /students` endpoint |
| `fetch_test.html` | Browser page that sends a `fetch` POST request to the API |
| `main.py` | Entry file (currently empty) |
| `mongoose_demo.js` | Connects to MongoDB and defines a `Student` schema and model |
| `mongoose_validation.js` | Mongoose schema with validation rules and custom error messages |
| `sqlalchemy_demo.py` | SQLAlchemy models (4 tables, relationships) and CRUD operations |
| `students.db` | SQLite database created by `sqlalchemy_demo.py` |
| `image_05edfb.png` | Postman test of the validation error (422) |
| `image_copy_923ff7.png` | Swagger UI and browser console test of the fetch request |

---

## Part 1 – FastAPI + Pydantic Validation

### Models (`fastapi_model.py`)

**`StudentCreate`** – the request body:

| Field | Type | Rules |
|-------|------|-------|
| `name` | `str` | required, 1–100 characters |
| `email` | `EmailStr` | required, must be a valid email |
| `branch` | `str` | required, must match `^(CSE\|ECE\|IT\|ME\|CE)$` |
| `enrollment_date` | `date` | optional (defaults to today's date) |

**`StudentResponse`** – the response: `id`, `name`, `email`, `branch`, `enrollment_date`.

**`Student`** – a plain Python class that assigns an auto-incrementing `id` using a class variable (`Student._id`) and sets `enrollment_date` to `date.today()` if none is given. It stands in for a database model; data is not persisted.

### Endpoint

```python
@app.post("/students", response_model=StudentResponse, status_code=201)
def create_student(student: StudentCreate):
    student_data = student.model_dump()
    db_student = Student(**student_data)
    return db_student
```

- `response_model` filters the output to the fields in `StudentResponse`.
- `status_code=201` returns "Created" on success.

### Run

```bash
pip install fastapi uvicorn "pydantic[email]"
uvicorn fastapi_model:app --reload
```

Interactive docs: <http://127.0.0.1:8000/docs>

> `EmailStr` requires the `email-validator` package, which is installed by `pydantic[email]`.

### Testing

**1. Swagger UI (`/docs`)** – the `POST /students` route shows the request schema and the documented `201 Successful Response`.

**2. Browser `fetch`** – `fetch_test.html` (and the same code pasted in the DevTools console) sends:

```json
{
  "name": "Rahul",
  "email": "rahul@example.com",
  "branch": "CSE",
  "enrollment_date": "2026-09-29"
}
```

Console output:

```js
{id: 1, name: 'Rahul', email: 'rahul@example.com', branch: 'CSE', enrollment_date: '2026-09-29'}
```

**3. Postman – invalid input** – sending this body:

```json
{
  "name": "",
  "email": "invalid-email",
  "branch": "BCA",
  "enrollment_date": "invalid-date"
}
```

returns **`422 Unprocessable Entity`** with a `detail` list describing each failure, for example:

| Field | Error type | Message |
|-------|-----------|---------|
| `name` | `string_too_short` | String should have at least 1 character |
| `email` | `value_error` | Not a valid email address |
| `branch` | pattern mismatch | Does not match the allowed branches |
| `enrollment_date` | date parsing error | Input is not a valid date |

In Postman, the test script was updated from `status(200)` to `status(422)` so that the validation-error case passes.

### Notes

- FastAPI returns 422 automatically when Pydantic validation fails; no extra code is needed.
- A page opened from a `file://` path or another origin calling this API may be blocked by the browser's CORS policy. Running the fetch from the same origin (as in the `/docs` console test) works. For other origins, add `CORSMiddleware` to the app.

---

## Part 2 – Mongoose (MongoDB)

### Schema and model (`mongoose_demo.js`)

```js
mongoose.connect("mongodb://127.0.0.1:27017/student_management");

const studentSchema = new mongoose.Schema({
    name: { type: String, required: true },
    email: { type: String, required: true, unique: true },
    branch: String,
    enrollment_date: Date
});

const Student = mongoose.model("Student", studentSchema);
```

- `mongoose.connect()` returns a promise; `.then` / `.catch` log success or failure.
- `mongoose.model("Student", ...)` creates a model, which maps to the `students` collection.

### Validation (`mongoose_validation.js`)

| Field | Rules | Custom message |
|-------|-------|----------------|
| `name` | required, min length 1, max length 100 | "Name is required", "Name cannot be empty", "Name cannot exceed 100 characters" |
| `email` | required, unique, regex `^\S+@\S+\.\S+$` | "Email is required", "Invalid email format" |
| `age` | min 17, max 30 | "Minimum age is 17", "Maximum age is 30" |

Each rule takes the form `[value, "error message"]`, so the message is returned when validation fails.

### Run

```bash
npm install mongoose
node mongoose_demo.js
```

### Notes

- `unique: true` creates a **unique index**; it is not a validator, so duplicate emails raise a MongoDB error (code 11000) rather than a validation error.
- `mongoose_validation.js` defines the schema only. To see the rules in action, create a model from it and save a document (e.g. `new Student({...}).save()`) after connecting.

---

## Part 3 – SQLAlchemy (SQLite ORM)

### Models (`sqlalchemy_demo.py`)

| Model | Table | Key columns | Relationships |
|-------|-------|-------------|---------------|
| `Department` | `departments` | `id` (PK), `name` (unique) | has many students, has many courses |
| `Student` | `students` | `id` (PK), `name`, `email` (unique), `branch`, `enrollment_date`, `department_id` (FK) | belongs to a department, has many enrollments |
| `Course` | `courses` | `id` (PK, string), `title`, `credits`, `department_id` (FK) | belongs to a department, has many enrollments |
| `Enrollment` | `enrollments` | composite PK (`student_id`, `course_id`), `semester`, `grade` | links a student to a course |

`Enrollment` is the **association (junction) table** that turns the many-to-many relationship between students and courses into two one-to-many relationships. `relationship()` with `back_populates` lets you navigate in both directions (e.g. `student.department`, `department.students`).

### CRUD demo

| Operation | Code | Effect |
|-----------|------|--------|
| **Create** | `session.add(new_student)`; `session.commit()` | Adds Aarav (CSE, `department_id=1`) |
| **Read** | `session.query(Student).filter(...).all()` / `.filter_by(id=1).first()` | Gets all CSE students and the student with ID 1 |
| **Update** | `student.branch = "ECE"`; `session.commit()` | Changes the branch to ECE |
| **Delete** | `session.delete(obj)`; `session.commit()` | Removes Aarav |

### Run

```bash
pip install sqlalchemy
python sqlalchemy_demo.py
```

Running the script creates `students.db` (via `Base.metadata.create_all(engine)`) and prints the output of each step.

### Notes

- Every change must be saved with `session.commit()`.
- The script inserts `department_id=1`, but no department row is created. SQLite does not enforce foreign keys by default, so this succeeds; with PostgreSQL it would fail. Insert a `Department` first.
- Running the script twice raises an error on the second run if the student still exists, because `email` is unique. The delete step at the end prevents this when the script completes.
- `declarative_base` is imported from `sqlalchemy.orm` (the current style for SQLAlchemy 1.4+/2.0).

---

## Key Concepts

| Concept | Where it appears |
|---------|------------------|
| Request validation | Pydantic `Field`, `EmailStr`, regex pattern |
| Response model | `response_model=StudentResponse` |
| HTTP status codes | `201` Created, `422` Unprocessable Entity |
| API testing | Swagger UI, browser `fetch`, Postman |
| ODM schema and validators | Mongoose `required`, `minlength`, `match`, `min` / `max` |
| ORM mapping | SQLAlchemy models, `relationship`, foreign keys |
| Association table | `Enrollment` (composite primary key) |
| Unit of work | `session.add`, `session.commit`, `session.delete` |

## Takeaways

- Validate input at the edge of the application: Pydantic in FastAPI, schema validators in Mongoose.
- Clear validation errors (422 with a detailed `detail` list) make APIs easier to debug and test.
- ORMs let you work with classes and objects instead of raw SQL or raw documents.
- Test both the success path and the failure path of an endpoint.