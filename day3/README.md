# day 3-Student Management API – FastAPI

A simple Student Management REST API built using **FastAPI** and **Python**. This project demonstrates CRUD operations (Create, Read, Update, Delete), request validation using Pydantic, and HTTP exception handling.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Pydantic

## Project Features

- Retrieve all student records.
- Retrieve a student using their ID.
- Filter students based on their branch.
- Add new student records.
- Update existing student details.
- Delete student records.
- Validate request data using Pydantic models.
- Handle errors using HTTP exceptions.

## Project Structure

```text
student-management-api/
│
├── main.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd student-management-api
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 3. Activate the Virtual Environment

**Mac/Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install fastapi uvicorn
```

### 5. Run the Application

```bash
python main.py
```

The server will start at:

`http://127.0.0.1:5000`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/students` | Retrieve all students |
| GET | `/students?branch=CSE` | Filter students by branch |
| GET | `/students/{student_id}` | Retrieve a student by ID |
| POST | `/students` | Create a new student |
| PUT | `/students/{student_id}` | Update student details |
| DELETE | `/students/{student_id}` | Delete a student |

## Sample Student Data

The application initially contains three student records:

```json
[
  {
    "id": 1,
    "name": "Aarav",
    "branch": "CSE"
  },
  {
    "id": 2,
    "name": "Diya",
    "branch": "ECE"
  },
  {
    "id": 3,
    "name": "Rohan",
    "branch": "IT"
  }
]
```

## Testing the API

FastAPI provides interactive API documentation.

Open the following URL in your browser:

`http://127.0.0.1:5000/docs`

You can test all available endpoints using Swagger UI.

### Example: Create a Student

**POST** `/students`

Request Body:

```json
{
  "name": "Rahul",
  "branch": "CSE"
}
```

### Example: Filter Students

**GET** `/students?branch=CSE`

This returns students belonging to the CSE branch.

### Example: Update a Student

**PUT** `/students/1`

Request Body:

```json
{
  "name": "Aarav Sharma",
  "branch": "ECE"
}
```

### Example: Delete a Student

**DELETE** `/students/1`

Deletes the student with ID 1.

## Data Validation and Error Handling

- **Pydantic:** Validates incoming student data through `Student` and `StudentCreate` models.
- **HTTPException:** Returns a 404 error when a student ID does not exist.
- **Status Codes:**
  - `200 OK` – Successful retrieval or update.
  - `201 Created` – Student successfully created.
  - `204 No Content` – Student successfully deleted.
  - `404 Not Found` – Student does not exist.

## Important Note

This project uses an in-memory Python list to store student records. Therefore, changes made through POST, PUT, and DELETE operations are temporary and will be lost when the application restarts. No permanent database is connected.

## Learning Outcomes

- Understanding REST API architecture.
- Implementing CRUD operations using FastAPI.
- Working with HTTP methods and status codes.
- Using Pydantic for data validation.
- Handling API errors and exceptions.
- Testing APIs using Swagger UI.

---

**Project:** Student Management API  
**Framework:** FastAPI  
**Language:** Python  
**Version:** 1.0.0