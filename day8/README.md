# Day 8 – Backend Development: ER Modeling & Relational Schema Design

Notes and terminal screenshots from designing an **ER diagram** for a library system and implementing it in **PostgreSQL** (`library_management` database). The session also covers a normalized **Orders / Products / Order_Details** schema using primary keys, composite keys and foreign keys.

Open `index.html` in a browser to view the screenshot gallery.

## Environment

| Tool | Version |
|------|---------|
| PostgreSQL (`psql`) | 18.6 (Homebrew) |
| OS | macOS |

## Project Structure

```
Day8/
├── index.html          # Gallery page showing all screenshots
├── image.png           # Terminal screenshots
├── image copy.png
├── image copy 2.png
├── DAY8_BE (1).png     # ER diagram
└── README.md
```

---

## Part 1 – ER Diagram: Library Management

The diagram models four entities and three relationships.

### Entities and attributes

| Entity | Attributes (PK underlined in diagram) |
|--------|----------------------------------------|
| **BOOK** | `book_id` (PK), `isbn`, `book_title`, `publisher`, `year` |
| **AUTHOR** | `author_id` (PK), `name`, `email_id` |
| **MEMBER** | `member_id` (PK), `name`, `email`, `phone_no`, `address` |
| **LOAN** | `loan_id` (PK), `loan_date`, `return_date`, `status` |

### Relationships

| Relationship | Between | Meaning |
|--------------|---------|---------|
| **WRITTEN** | Book ↔ Author | A book is written by authors; an author writes books |
| **HAS** | Book ↔ Loan | A book can appear in many loans |
| **BORROWS** | Member ↔ Loan | A member borrows books through loans |

> In a relational schema, `Loan` acts as the link between `Book` and `Member`, so it carries foreign keys to both.

---

## Part 2 – Implementing the Schema in PostgreSQL

### 1. Setup

```bash
psql postgres
```

```sql
CREATE DATABASE library_management;
\c library_management
```

### 2. Create tables

```sql
CREATE TABLE Author (
    author_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

CREATE TABLE Book (
    book_id INT PRIMARY KEY,
    title VARCHAR(200) NOT NULL
);

CREATE TABLE Member (
    member_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

CREATE TABLE Loan (
    loan_id INT PRIMARY KEY,
    book_id INT NOT NULL,
    member_id INT NOT NULL,
    loan_date DATE NOT NULL,
    return_date DATE,
    FOREIGN KEY (book_id) REFERENCES Book(book_id),
    FOREIGN KEY (member_id) REFERENCES Member(member_id)
);
```

### 3. Verify

```sql
\dt
```

| Schema | Name   | Type  |
|--------|--------|-------|
| public | author | table |
| public | book   | table |
| public | loan   | table |
| public | member | table |

(4 rows)

### Notes on the implementation

- `Loan` holds two foreign keys (`book_id`, `member_id`), which implements the **HAS** and **BORROWS** relationships.
- `return_date` is nullable, since a book that is still on loan has no return date yet.
- The tables are a simplified version of the ER diagram. Attributes such as `isbn`, `publisher`, `year`, `email`, `phone_no`, `address` and `status` are in the diagram but not yet in the tables.
- Because Book ↔ Author (**WRITTEN**) is many-to-many, a full implementation needs a junction table, for example `Book_Author(book_id, author_id)`.

---

## Part 3 – Normalized Orders Schema

A second example in the same database: splitting order data into three tables to avoid repeating customer and product information.

### 1. Create tables

```sql
CREATE TABLE Orders (
    order_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    customer_email VARCHAR(100)
);

CREATE TABLE Products (
    product_name VARCHAR(100) PRIMARY KEY,
    product_price INT
);

CREATE TABLE Order_Details (
    order_id INT,
    product_name VARCHAR(100),
    quantity INT,
    PRIMARY KEY (order_id, product_name),
    FOREIGN KEY (order_id) REFERENCES Orders(order_id),
    FOREIGN KEY (product_name) REFERENCES Products(product_name)
);
```

`Order_Details` uses a **composite primary key** `(order_id, product_name)`, so the same product can appear only once per order. Its two **foreign keys** keep it consistent with `Orders` and `Products`.

After this, `\dt` lists 7 tables: `author`, `book`, `loan`, `member`, `order_details`, `orders`, `products`.

### 2. Insert data

```sql
INSERT INTO Orders (order_id, customer_name, customer_email) VALUES
(1, 'Aarav', 'aarav@email'),
(2, 'Diya',  'diya@email');

INSERT INTO Products (product_name, product_price) VALUES
('Laptop', 65000),
('Mouse', 500),
('Keyboard', 1500);

INSERT INTO Order_Details (order_id, product_name, quantity) VALUES
(1, 'Laptop', 1),
(1, 'Mouse', 2),
(2, 'Keyboard', 1);
```

Results: `INSERT 0 2`, `INSERT 0 3`, `INSERT 0 3`.

### 3. Query results

**Orders**

| order_id | customer_name | customer_email |
|----------|---------------|----------------|
| 1 | Aarav | aarav@email |
| 2 | Diya  | diya@email  |

**Products**

| product_name | product_price |
|--------------|---------------|
| Laptop   | 65000 |
| Mouse    | 500   |
| Keyboard | 1500  |

**Order_Details**

| order_id | product_name | quantity |
|----------|--------------|----------|
| 1 | Laptop   | 1 |
| 1 | Mouse    | 2 |
| 2 | Keyboard | 1 |

### Why split into three tables?

- Customer details are stored once in `Orders`, not repeated for every product in the order.
- Product prices are stored once in `Products`, so a price change is made in one place.
- `Order_Details` resolves the many-to-many relationship between orders and products.

---

## Key Concepts

| Concept | Where it appears |
|---------|------------------|
| Primary key | `author_id`, `book_id`, `order_id`, etc. |
| Composite primary key | `Order_Details (order_id, product_name)` |
| Foreign key | `Loan → Book / Member`, `Order_Details → Orders / Products` |
| `NOT NULL` | Required fields such as `title`, `loan_date` |
| Nullable column | `return_date` (book not yet returned) |
| Junction table | `Order_Details` (and a needed `Book_Author`) |
| Normalization | Separating Orders, Products and Order_Details |

## Takeaways

- Start with an ER diagram, then translate entities into tables and relationships into foreign keys.
- One-to-many relationships use a foreign key on the "many" side; many-to-many relationships need a junction table.
- Normalizing removes duplicated data and keeps updates consistent.
- Using a natural key like `product_name` as a primary key works for practice, but a numeric `product_id` is safer in real projects, since names can change.

## How to Run

```bash
psql postgres
# then run the SQL commands above in order:
# Part 2 (library tables), then Part 3 (orders tables)
```