# Session Control: Cookies and Sessions

A simple Node.js and Express application that demonstrates **session
management, cookie handling, and query-string parameters**.

The application runs on port `3000` and provides routes to start, view,
and destroy a session; set, read, and delete a cookie; and display
values passed through a URL query string.

## Technologies Used

-   Node.js
-   Express.js
-   express-session
-   cookie-parser

## Project Structure

``` text
session-control/
├── app.js
├── package.json
└── package-lock.json
```

## Installation and Setup

1.  Make sure Node.js and npm are installed.

2.  Open a terminal in the project directory.

3.  Install the dependencies:

    ``` bash
    npm install
    ```

4.  Start the server:

    ``` bash
    node app.js
    ```

5.  Open `http://localhost:3000` in your browser and visit one of the
    routes below.

The terminal should display:

``` text
Server running on port 3000
```

## Application Routes

### 1. Session Management

  -----------------------------------------------------------------------
  Method                  Route                   Description
  ----------------------- ----------------------- -----------------------
  GET                     `/login`                Starts a session and
                                                  stores `JohnDoe` as the
                                                  username.

  GET                     `/profile`              Displays the username
                                                  if a session exists;
                                                  otherwise asks the user
                                                  to log in.

  GET                     `/logout`               Destroys the current
                                                  session.
  -----------------------------------------------------------------------

**Try these routes in order:**

1.  `http://localhost:3000/login`
2.  `http://localhost:3000/profile`
3.  `http://localhost:3000/logout`
4.  Visit `/profile` again to check that the session has been destroyed.

The session cookie is configured with a maximum age of 60,000
milliseconds (1 minute).

### 2. Cookie Management

  -----------------------------------------------------------------------
  Method                  Route                   Description
  ----------------------- ----------------------- -----------------------
  GET                     `/setcookie`            Sets a `username`
                                                  cookie with the value
                                                  `JohnDoe`.

  GET                     `/getcookie`            Reads the `username`
                                                  cookie and displays its
                                                  value if present.

  GET                     `/deletecookie`         Deletes the `username`
                                                  cookie.
  -----------------------------------------------------------------------

**Try these routes in order:**

1.  `http://localhost:3000/setcookie`
2.  `http://localhost:3000/getcookie`
3.  `http://localhost:3000/deletecookie`
4.  Visit `/getcookie` again to check that the cookie has been deleted.

The `username` cookie is configured with a one-hour maximum age,
`httpOnly: true`, `secure: false`, and `sameSite: 'strict'`.

### 3. Query String

  ----------------------------------------------------------------------------------
  Method                  Route                              Description
  ----------------------- ---------------------------------- -----------------------
  GET                     `/welcome?user=Alice&role=admin`   Reads the `user` and
                                                             `role` query parameters
                                                             and displays them in
                                                             the response.

  ----------------------------------------------------------------------------------

Example URL:

``` text
http://localhost:3000/welcome?user=Alice&role=admin
```

Expected output:

``` text
Welcome Alice, your role is admin
```

The values are accessed in Express using `req.query.user` and
`req.query.role`.

## Concepts Demonstrated

-   **Session:** Stores user-related data on the server between
    requests, associated with a session ID held by the client.
-   **Cookie:** Stores small pieces of data in the browser and sends
    them with matching requests.
-   **Query string:** Passes data through URL parameters, which Express
    makes available through `req.query`.
-   **Middleware:** `express-session` and `cookie-parser` are added to
    the Express application to support session and cookie handling.

## Dependencies

The project uses the following npm packages:

-   `express`
-   `express-session`
-   `cookie-parser`

Install them with `npm install`.

## Note

This is a learning/demo application. The session secret is hard-coded,
the default in-memory session store is used, and the cookie is
configured with `secure: false`. For production, use a strong secret
stored in an environment variable, a persistent session store, and HTTPS
with secure cookie settings. The example routes also use fixed
demonstration values rather than a real authentication system.
