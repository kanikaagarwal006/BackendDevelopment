# Experiment 13a – User Management System with Express.js and Mongoose

A small web application that connects an **Express.js** server to **MongoDB** using **Mongoose**. Users can sign up, log in, and view all registered users. It demonstrates connecting to a database, defining a schema and model, and performing create and read operations from route handlers.

## Aim

To connect a Node.js / Express application to MongoDB with Mongoose, define a schema and model, and use them to store and retrieve data through HTML forms.

## Project Structure

```
mongoose-demo/
├── server.js           # Express app, Mongoose schema/model and all routes
├── package.json
├── package-lock.json
└── README.md
```

## Requirements

- Node.js and npm
- MongoDB running locally on port `27017` (or a MongoDB Atlas connection string)

### Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `express` | ^5.2.1 | Web server and routing |
| `mongoose` | ^9.10.2 | MongoDB object modeling (schemas, models, queries) |

## Setup

```bash
cd mongoose-demo
npm install
```

Make sure MongoDB is running (for example, `brew services start mongodb-community` on macOS), then start the server:

```bash
node server.js
```

Open <http://localhost:3000>. The terminal should print:

```
Server running on http://localhost:3000
Connected to MongoDB successfully
```

> `package.json` has `"start": "node index.js"` and `"main": "index.js"`, but the file is named `server.js`. Either rename the file to `index.js` or change both entries to `server.js` so that `npm start` works.

---

## How It Works

### Step 1 – Connect to MongoDB

```js
const DB_URL = 'mongodb://localhost:27017/userdb';

mongoose.connect(DB_URL)
  .then(() => console.log('Connected to MongoDB successfully'))
  .catch(err => console.error('MongoDB connection error:', err));
```

The database `userdb` is created automatically on the first write. To use MongoDB Atlas instead, replace `DB_URL` with your `mongodb+srv://...` connection string.

### Step 2 – Define the schema

| Field | Type | Rules |
|-------|------|-------|
| `username` | String | required, unique |
| `email` | String | required, unique |
| `password` | String | required |
| `createdAt` | Date | defaults to `Date.now` |

`unique: true` creates a unique index in MongoDB, so duplicate usernames or emails are rejected with error code `11000`.

### Step 3 – Create the model

```js
const User = mongoose.model('User', userSchema);
```

The model is the interface to the database. `User` maps to the `users` collection.

### Step 4 – Routes

| Method | Route | Description | Mongoose operation |
|--------|-------|-------------|--------------------|
| GET | `/` | Home page with the sign-up form, login form and a "Show All Registered Users" button | – |
| POST | `/signup` | Registers a new user from the form data | `new User({...}).save()` |
| POST | `/login` | Checks the username and password | `User.findOne({ username })` |
| GET | `/users` | Lists all registered users | `User.find()` |

Middleware used:

```js
app.use(express.json());                          // parses JSON bodies
app.use(express.urlencoded({ extended: true }));  // parses HTML form data
```

### Route behaviour

**`/signup`**
- Saves the new user and shows "User registered successfully!" with the username and email.
- If the username or email already exists (`error.code === 11000`), shows "Username or email already exists".
- Any other error shows the error message.

**`/login`**
- No user found → "User not found"
- Password doesn't match → "Incorrect password"
- Success → "Login successful!" with a welcome message, the email and the account creation date

**`/users`**
- No users → "No users registered yet"
- Otherwise lists each user's username, email and join date

---

## Screenshots / Output

| Page | What it shows |
|------|---------------|
| Home page (`/`) | "User Management System" with three cards: Register New User, Login, View All Users |
| After sign-up | "User registered successfully!" with the username and email |
| After login | "Login successful!" with a welcome message, email and account creation date |
| Users list (`/users`) | "Registered Users" with one entry showing username, email and the joined date |

## Try It

1. Open <http://localhost:3000>.
2. Fill in **Register New User** and click **Sign Up**.
3. Try signing up again with the same username to see the duplicate error.
4. Go back and use the **Login** form with the same credentials.
5. Click **Show All Registered Users** to see the stored data.

To check the data directly in MongoDB:

```bash
mongosh
use userdb
db.users.find()
```

---

## Key Concepts

| Concept | Where |
|---------|-------|
| Mongoose connection | `mongoose.connect()` |
| Schema | `new mongoose.Schema({...})` |
| Model | `mongoose.model('User', userSchema)` |
| Validation / constraints | `required`, `unique`, `default` |
| Create | `new User(...).save()` |
| Read | `User.find()`, `User.findOne()` |
| `async` / `await` | Handlers wait for database operations |
| `try` / `catch` | Handles errors such as duplicate keys (code `11000`) |
| Form handling | `express.urlencoded()` and `req.body` |

## Notes and Possible Improvements

- **Passwords are stored in plain text.** This is acceptable for a lab demo, but a real application must hash passwords (for example with `bcrypt`) and compare hashes at login.
- **Cross-site scripting (XSS):** values such as `username` are inserted directly into the HTML response. Escape user input before rendering, or use a template engine like EJS.
- **`/users` is public:** it lists every user to anyone. Real apps should protect this route with authentication.
- **No persistent login:** the login route only shows a message. Use sessions or JWT to keep a user logged in.
- **Case-sensitive usernames:** `Kanika` and `kanika` count as different usernames.
- **Hard-coded settings:** move `DB_URL` and `PORT` into environment variables (`process.env`), and never commit Atlas credentials.
- **Connection check:** the server starts accepting requests even if MongoDB is not connected yet. Start MongoDB first, or start the server only after `mongoose.connect()` succeeds.

## Learning Outcomes

- Connect an Express application to MongoDB using Mongoose.
- Define schemas with types, required fields, unique constraints and defaults.
- Use a model to create and query documents.
- Handle form submissions and database errors in route handlers.
- Recognize basic security problems in a simple login system.