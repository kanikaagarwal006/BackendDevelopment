# Experiment 12a – Node.js, Express.js and EJS Templating

Build a web server with **Node.js** and **Express.js** that handles different response types, URL and query parameters, POST data, and server-rendered pages using **EJS** templates, with **Nodemon** for automatic restarts during development.

## Objective

To understand and implement server-side JavaScript using Node.js, build routes and APIs with Express.js, handle HTTP requests and responses, work with URL parameters and POST data, use EJS templating, and use development tools like Nodemon.

## Project Structure

```
nodejs-express-lab/
├── app.js             # Express server with all routes
├── script.js          # Basic Node.js script
├── package.json
├── nodemon.json       # Optional Nodemon configuration
└── views/
    ├── home.ejs       # Home page template
    ├── users.ejs      # Users table template
    └── profile.ejs    # User profile template
```

## Requirements

- Node.js (LTS version) and npm
- Packages: `express`, `ejs`, and `nodemon` (dev dependency)

Check your installation:

```bash
node --version
npm --version
```

## Setup

```bash
mkdir nodejs-express-lab
cd nodejs-express-lab
npm init -y
npm install express ejs
npm install nodemon -D
mkdir views
```

`npm init -y` creates a `package.json` with default values. Without `-y`, `npm init` asks you questions about the project.

### `package.json`

```json
{
  "name": "nodejs-express-lab",
  "version": "1.0.0",
  "description": "Node.js, Express.js, and EJS Lab",
  "main": "app.js",
  "scripts": {
    "start": "node app.js",
    "dev": "nodemon app.js"
  },
  "keywords": ["nodejs", "express", "ejs"],
  "author": "Your Name",
  "license": "ISC",
  "dependencies": {
    "ejs": "^3.1.9",
    "express": "^4.18.2"
  },
  "devDependencies": {
    "nodemon": "^3.0.1"
  }
}
```

## How to Run

```bash
npm start       # runs: node app.js
npm run dev     # runs: nodemon app.js (restarts on file changes)
```

The server runs at <http://localhost:3000>.

---

## Part A – Node.js and Express Basics

### Basic Node.js script (`script.js`)

Uses a template literal and `reduce()` to show that Node.js runs plain JavaScript outside the browser.

```bash
node script.js
```

```
Hello from Node.js!
Welcome Student to Backend Development
Sum of numbers: 15
```

### Minimal Express server

```js
const express = require('express');
const app = express();
const PORT = 3000;

app.get('/', (req, res) => res.send('Hello from Express!'));

app.listen(PORT, () => console.log(`Server is running on http://localhost:${PORT}`));
```

### Response methods

| Method | Purpose | Example route |
|--------|---------|---------------|
| `res.send()` | Sends text, HTML, objects or buffers | `/text`, `/html` |
| `res.json()` | Sends a JSON response with the right headers | `/json` |
| `res.status()` | Sets the HTTP status code | `res.status(201).json({...})` |
| `res.render()` | Renders a view template | `/home`, `/users`, `/profile/:id` |
| `res.redirect()` | Redirects to another URL | – |
| `res.sendFile()` | Sends a file | – |

---

## Part B – URL Parameters, Query Strings and POST Data

### Route parameters (`req.params`)

```js
app.get('/user/:id', (req, res) => {
  res.json({ message: 'User details', userId: req.params.id });
});

app.get('/product/:category/:id', (req, res) => {
  const { category, id } = req.params;
  res.json({ category, productId: id });
});
```

| Test URL | Result |
|----------|--------|
| `/user/123` | `userId: "123"` |
| `/product/electronics/456` | `category: "electronics"`, `productId: "456"` |

### Query parameters (`req.query`)

| Route | Test URL |
|-------|----------|
| `/search` | `/search?q=nodejs&page=2&limit=20` (defaults: page 1, limit 10) |
| `/calculate` | `/calculate?num1=10&num2=5&operation=add` |

`/calculate` supports `add`, `subtract`, `multiply` and `divide` (with a divide-by-zero check), and returns `"Invalid operation"` for anything else.

### POST data

```js
app.use(express.json());                          // parses JSON bodies
app.use(express.urlencoded({ extended: true }));  // parses form bodies
```

| Route | Behaviour |
|-------|-----------|
| `POST /register` | Reads `username`, `email`, `password` and returns a success message with the username and email |
| `POST /login` | Returns `success: true` and a sample token for `test@example.com` / `password123`; otherwise `401 Invalid credentials` |

Test with curl:

```bash
curl -X POST http://localhost:3000/register \
  -H "Content-Type: application/json" \
  -d '{"username":"john","email":"john@example.com","password":"pass123"}'
```

### `req.params` vs `req.query`

| | `req.params` | `req.query` |
|---|--------------|-------------|
| Source | URL path (`/user/:id`) | Query string (`?page=1`) |
| Typical use | Identify a resource | Filter, search, paginate |

---

## Part C – EJS Templating

### Configuration

```js
app.set('view engine', 'ejs');
app.set('views', './views');
```

### EJS syntax

| Tag | Purpose |
|-----|---------|
| `<%= value %>` | Outputs the value, **HTML-escaped** |
| `<%- value %>` | Outputs **raw** HTML (use with care) |
| `<% code %>` | Runs JavaScript (loops, conditions) with no output |

### Templates and routes

| Route | Template | Data passed | What it shows |
|-------|----------|-------------|---------------|
| `/home` | `home.ejs` | `title`, `heading`, `message` | Heading, message and the current time |
| `/users` | `users.ejs` | `users` array | Table of users built with `forEach`, plus "No users found." if empty |
| `/profile/:id` | `profile.ejs` | `user` object | Profile card with name, email, age and city |

Example loop in `users.ejs`:

```ejs
<% users.forEach(function(user) { %>
  <tr>
    <td><%= user.id %></td>
    <td><%= user.name %></td>
    <td><%= user.email %></td>
  </tr>
<% }); %>
```

Rendering from a route:

```js
res.render('users', { users });
```

---

## Part D – Nodemon

Nodemon restarts the server automatically whenever a watched file changes, so you don't have to stop and start it manually.

| Install | Command | Use when |
|---------|---------|----------|
| Local (recommended) | `npm install nodemon -D` | Project-specific, listed in `devDependencies` |
| Global | `npm install nodemon -g` | Available as a command-line tool everywhere |

Optional `nodemon.json`:

```json
{
  "watch": ["*.js", "views"],
  "ext": "js,json,ejs",
  "ignore": ["node_modules"],
  "delay": "2500"
}
```

---

## All Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/` | Welcome message |
| GET | `/text` | Plain text response |
| GET | `/html` | HTML response |
| GET | `/json` | JSON response |
| GET | `/user/:id` | User by ID (route parameter) |
| GET | `/search?q=term` | Search with query parameters |
| GET | `/calculate?num1=10&num2=5&operation=add` | Calculator |
| POST | `/register` | Register a user |
| POST | `/login` | Log in a user |
| GET | `/home` | EJS home page |
| GET | `/users` | EJS users list |
| GET | `/profile/:id` | EJS user profile |

---

## Lab Tasks

| # | Task |
|---|------|
| 1 | **Basic server** – routes that return your name, roll number and branch as text, HTML and JSON |
| 2 | **Calculator API** – add, subtract, multiply, divide, modulus and power using query parameters |
| 3 | **Student management** – `GET /students`, `GET /students/:id`, `POST /students/add` |
| 4 | **EJS timetable** – template showing day, time, subject and faculty, with data passed from a route |
| 5 | **Form handling** – EJS registration form (name, email, course, semester) with a POST handler that shows the submitted data on a results page |

## Key Concepts

| Concept | Summary |
|---------|---------|
| Node.js | JavaScript runtime built on the V8 engine; event-driven, non-blocking I/O |
| NPM | Package manager; manages dependencies and scripts through `package.json` |
| Express | Minimal web framework with routing and middleware |
| Middleware | Functions with access to `req`, `res` and `next` (e.g. `express.json()`) |
| `dependencies` vs `devDependencies` | Needed in production vs only during development |
| HTTP status codes | 200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 404 Not Found, 500 Server Error |
| EJS | Template engine that embeds JavaScript in HTML |
| Nodemon | Restarts the app on file changes |

## Notes

- **Express version:** the lab's `package.json` pins Express `^4.18.2`. Running `npm install express` today installs a newer major version (Express 5), but the routes in this experiment work with both.
- **Login is a demo only:** `/login` compares a plain-text password with a hard-coded value and returns a fake token. Real applications should hash passwords and issue real tokens (e.g. JWT).
- **Port conflicts:** if you get `EADDRINUSE`, another process is already using port 3000.
- **Validation:** `/calculate` does not check that `num1` and `num2` are valid numbers (non-numeric input produces `NaN`).

## Learning Outcomes

- Install Node.js and npm, and manage a project with `package.json`.
- Create an Express server with GET and POST routes.
- Use route parameters, query strings and request bodies.
- Return text, HTML, JSON and custom status codes.
- Render dynamic pages with EJS templates.
- Speed up development with Nodemon.