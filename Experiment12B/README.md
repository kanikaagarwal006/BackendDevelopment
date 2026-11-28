# Experiment 12b – Cookies and Sessions in Express.js

Demonstrates **state management in web applications** using **cookies** (`cookie-parser`) and **sessions** (`express-session`) in a Node.js / Express server. Three small servers are included: a cookie demo, a session demo, and a combined login example.

## Aim

To understand how HTTP, which is stateless, can remember users across requests by using cookies stored in the browser and sessions stored on the server.

## Project Structure

```
Experiment12b/
├── cookie-example.js     # Set, read and delete a cookie
├── session-example.js    # Visit counter using a session
├── server.js             # Login / logout with a session and a cookie
├── package.json
├── package-lock.json
└── README.md
```

## Requirements

- Node.js (a version that supports Express 5, i.e. Node 18+)
- npm

### Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `express` | ^5.2.1 | Web framework |
| `cookie-parser` | ^1.4.7 | Parses the `Cookie` header into `req.cookies` |
| `express-session` | ^1.19.0 | Server-side session management |

## Setup

```bash
cd Experiment12b
npm install
```

## How to Run

All three files listen on **port 3000**, so run **one at a time** (stop one with `Ctrl + C` before starting another).

```bash
node cookie-example.js
node session-example.js
node server.js
```

Then open <http://localhost:3000>.

---

## Cookies vs Sessions

| | Cookie | Session |
|---|--------|---------|
| Stored | In the browser | On the server (the browser holds only a session ID cookie) |
| Size | Small (about 4 KB) | Limited by server memory/storage |
| Security | Visible and editable by the user | Data hidden from the user |
| Typical use | Preferences, theme, "remember me" | Login state, carts, user data |
| Lifetime | Set by `maxAge` / `expires` | Ends on timeout or `destroy()` |

---

## 1. `cookie-example.js` – Cookies

| Route | Action | Code |
|-------|--------|------|
| `/set-cookie` | Creates a `username` cookie (15 minutes) | `res.cookie('username', 'JohnDoe', { maxAge: 900000 })` |
| `/get-cookie` | Reads the cookie | `req.cookies['username']` |
| `/delete-cookie` | Removes the cookie | `res.clearCookie('username')` |

`app.use(cookieParser())` is needed so that `req.cookies` is available.

### Try it

1. Visit `/set-cookie` → "Cookie has been set"
2. Visit `/get-cookie` → "Cookie Retrieved: JohnDoe"
3. Visit `/delete-cookie` → "Cookie deleted"
4. Visit `/get-cookie` again → "Cookie Retrieved: undefined"

`maxAge` is in milliseconds (900000 ms = 15 minutes). You can also check the cookie in DevTools → Application → Cookies.

---

## 2. `session-example.js` – Visit Counter

```js
app.use(session({
    secret: 'mysecretkey',
    resave: false,
    saveUninitialized: true
}));
```

| Option | Meaning |
|--------|---------|
| `secret` | Key used to sign the session ID cookie |
| `resave: false` | Don't save the session again if it wasn't changed |
| `saveUninitialized: true` | Save new sessions even if empty |

| Route | Behaviour |
|-------|-----------|
| `/` | First visit sets `req.session.views = 1`; each refresh increases it and shows "You visited N times." |
| `/destroy` | Calls `req.session.destroy()` and the counter starts over |

### Try it

1. Visit `/` → "Welcome to the session demo. Refresh to count visits."
2. Refresh → "Welcome back! You visited 2 times." (then 3, 4, ...)
3. Visit `/destroy` → "Session destroyed"
4. Visit `/` → counter restarts

---

## 3. `server.js` – Login with Session and Cookie

Combines both ideas into a simple login flow.

### Middleware

```js
app.use(cookieParser());
app.use(express.urlencoded({ extended: true }));   // reads HTML form data
app.use(session({
  secret: 'mysecretkey',
  resave: false,
  saveUninitialized: true,
  cookie: { maxAge: 60000 }                        // session lasts 1 minute
}));
```

### Routes

| Route | Method | Behaviour |
|-------|--------|-----------|
| `/` | GET | If `req.session.username` exists, shows "Welcome back, *name*!" with a Logout link; otherwise shows a login form |
| `/login` | POST | Saves the username in the session, sets a `theme=dark` cookie (`httpOnly`, 15 minutes), redirects to `/` |
| `/logout` | GET | Destroys the session, clears the `connect.sid` cookie, redirects to `/` |

### Flow

```
Browser                          Server
  |  GET /                          |
  |------------------------------->|  no username in session → send form
  |  POST /login (username)        |
  |------------------------------->|  session.username = username
  |                                |  Set-Cookie: theme=dark
  |  302 Redirect to /             |
  |<-------------------------------|
  |  GET / (with session cookie)   |
  |------------------------------->|  "Welcome back, username!"
  |  GET /logout                   |
  |------------------------------->|  destroy session, clear cookie
```

### Try it

1. Open <http://localhost:3000> and enter a username → "Welcome back, *name*!"
2. In DevTools → Application → Cookies, you will see `connect.sid` (session ID) and `theme` (set to `dark`).
3. Click **Logout** to return to the form.
4. Wait over 1 minute after logging in and refresh; the session expires and the form appears again.

---

## Key Concepts

| Concept | Where |
|---------|-------|
| Stateless HTTP | Why cookies and sessions are needed |
| `res.cookie()` / `res.clearCookie()` | Creating and removing cookies |
| `req.cookies` | Reading cookies (with `cookie-parser`) |
| `maxAge` | Cookie / session lifetime in milliseconds |
| `httpOnly` | Hides the cookie from client-side JavaScript |
| `req.session` | Per-user data stored on the server |
| `req.session.destroy()` | Ending a session (logout) |
| `connect.sid` | Default name of the session ID cookie |
| `express.urlencoded()` | Parses HTML form submissions |
| Redirect | `res.redirect('/')` after login and logout |

## Notes and Possible Improvements

- **Hard-coded secret:** `'mysecretkey'` is fine for a lab, but real apps should load it from an environment variable (e.g. `process.env.SESSION_SECRET`).
- **Memory store:** `express-session` stores sessions in server memory by default. They are lost when the server restarts and it is not meant for production; use a store such as Redis or MongoDB (`connect-mongo`).
- **No password check:** `/login` accepts any username, so it only demonstrates session handling and is not real authentication.
- **Unescaped username:** `server.js` puts the username directly into the HTML response, which is vulnerable to cross-site scripting (XSS). Escape user input before rendering it.
- **Cookie flags:** for production add `secure: true` (HTTPS only) and `sameSite` to the session cookie; the `theme` cookie in `server.js` already uses `httpOnly`.
- **Session fixation:** call `req.session.regenerate()` on login for better security.
- **Port conflict:** if you see `EADDRINUSE`, another example is still running on port 3000.

## Learning Outcomes

- Set, read and delete cookies in Express.
- Create and destroy server-side sessions.
- Explain the differences between cookies and sessions.
- Build a simple login / logout flow that remembers a user between requests.
- Recognize basic security considerations when handling cookies and sessions.