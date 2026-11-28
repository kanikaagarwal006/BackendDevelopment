# Day 7 – Backend Development: PostgreSQL & MongoDB CRUD

Notes and terminal screenshots from practicing basic database operations on a `student_management` database, first with **PostgreSQL** (relational / SQL) and then with **MongoDB** (document / NoSQL).

Open `index.html` in a browser to view the screenshot gallery.

## Environment

| Tool | Version |
|------|---------|
| PostgreSQL (`psql`) | 18.6 (Homebrew) |
| MongoDB | 8.2.7 |
| mongosh | 2.12.0 |
| OS | macOS |

## Project Structure

```
Day7/
├── index.html        # Gallery page showing all screenshots
├── image.png         # Screenshots of terminal output
├── image copy.png
├── image copy 2.png
├── image copy 3.png
├── image copy 4.png
├── image copy 5.png
└── README.md
```

---

## Part 1 – PostgreSQL

### 1. Setup

```bash
psql --version
psql postgres
```

```sql
CREATE DATABASE student_management;
\c student_management
```

### 2. Create table

```sql
CREATE TABLE students (
    id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    branch VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    enrollment_date DATE
);
```

Constraints used: `PRIMARY KEY`, `NOT NULL`, `UNIQUE`.

### 3. Insert (Create)

```sql
INSERT INTO students (id, name, branch, email, enrollment_date) VALUES
(1, 'Kanika', 'CSE', 'kanika@upes.ac.in', '2023-08-15'),
(2, 'Diya',   'ECE', 'diya@upes.ac.in',   '2024-01-20'),
(3, 'Rohan',  'IT',  'rohan@upes.ac.in',  '2024-02-10'),
(4, 'Priya',  'CSE', 'priya@upes.ac.in',  '2024-03-05'),
(5, 'Kabir',  'CSE', 'kabir@upes.ac.in',  '2023-09-12');
```

Result: `INSERT 0 5`

### 4. Read

Filter by branch:

```sql
SELECT * FROM students WHERE branch = 'CSE';
```

Returns Kanika, Priya, Kabir (3 rows).

Filter by date:

```sql
SELECT * FROM students
WHERE enrollment_date > '2024-01-01';
```

Returns Diya, Rohan, Priya (3 rows).

### 5. Update

```sql
UPDATE students
SET branch = 'ECE'
WHERE id = 1;
```

Result: `UPDATE 1` – Kanika moved from CSE to ECE.

### 6. Delete

```sql
DELETE FROM students
WHERE id = 5;
```

Result: `DELETE 1` – Kabir removed.

### 7. Final state

```sql
SELECT * FROM students;
```

| id | name   | branch | email             | enrollment_date |
|----|--------|--------|-------------------|-----------------|
| 2  | Diya   | ECE    | diya@upes.ac.in   | 2024-01-20      |
| 3  | Rohan  | IT     | rohan@upes.ac.in  | 2024-02-10      |
| 4  | Priya  | CSE    | priya@upes.ac.in  | 2024-03-05      |
| 1  | Kanika | ECE    | kanika@upes.ac.in | 2023-08-15      |

(4 rows) – note that the updated row (id 1) appears last, since PostgreSQL does not guarantee row order without `ORDER BY`.

> **Tip:** `UPDATE` and `DELETE` without a `WHERE` clause affect **every** row. Always include one.

---

## Part 2 – MongoDB

### 1. Connect and select database

```bash
mongosh
```

```js
use student_management
db
```

> The startup warning *"Access control is not enabled for the database"* is expected on a local dev setup. Enable authentication before using MongoDB in production.

### 2. Insert (Create)

```js
db.students.insertMany([
  { name: "Aarav", branch: "CSE", email: "aarav@upes.ac.in", courses: ["CS301", "CS302"] },
  { name: "Diya",  branch: "ECE", email: "diya@upes.ac.in",  courses: ["EC201", "EC202"] },
  { name: "Rohan", branch: "IT",  email: "rohan@upes.ac.in", courses: ["IT301", "IT302"] }
])
```

Returns `acknowledged: true` and an auto-generated `ObjectId` for each document. The collection is created automatically on first insert.

### 3. Read

```js
db.students.find()                    // all documents
db.students.find({ branch: "CSE" })   // filter by field
db.students.find({ name: "Rohan" })   // filter by name
```

### 4. Update

```js
db.students.updateOne(
  { name: "Rohan" },
  { $set: { branch: "CSE" } }
)
```

Result: `matchedCount: 1, modifiedCount: 1, upsertedCount: 0` – Rohan's branch changed from IT to CSE. Note that his `courses` (`IT301`, `IT302`) were not changed, since `$set` only modifies the specified field.

### 5. Delete

```js
db.students.deleteOne({ name: "Rohan" })
```

Result: `deletedCount: 1`

### 6. Verify

```js
db.students.find()
db.students.countDocuments()   // 2
show collections               // students
```

Remaining documents: **Aarav** (CSE) and **Diya** (ECE).

---

## PostgreSQL vs MongoDB (what I observed)

| Concept | PostgreSQL | MongoDB |
|---------|-----------|---------|
| Data model | Tables with rows and fixed columns | Collections with flexible JSON-like documents |
| Schema | Must be defined up front (`CREATE TABLE`) | Schema-less; collection created on first insert |
| Primary key | `id INT PRIMARY KEY` (chosen by us) | `_id` as `ObjectId` (auto-generated) |
| Insert | `INSERT INTO ... VALUES` | `insertMany()` / `insertOne()` |
| Read | `SELECT ... WHERE` | `find({ ... })` |
| Update | `UPDATE ... SET ... WHERE` | `updateOne({ filter }, { $set: { ... } })` |
| Delete | `DELETE FROM ... WHERE` | `deleteOne({ filter })` |
| Arrays | Needs a separate table or array type | Native (`courses: [...]`) |
| Constraints | `NOT NULL`, `UNIQUE`, etc. built in | Optional (validation rules / unique indexes) |

## Key Takeaways

- CRUD maps directly between SQL and MongoDB: Create → Insert, Read → Select/Find, Update → Update/`$set`, Delete → Delete.
- SQL enforces structure; MongoDB offers flexibility (e.g., embedding a `courses` array in each document).
- Always use a filter/`WHERE` clause when updating or deleting.
- Use `ORDER BY` in SQL if row order matters.

## How to Run

```bash
# PostgreSQL
psql postgres
# then run the SQL commands above

# MongoDB
mongosh
# then run the JavaScript commands above
```