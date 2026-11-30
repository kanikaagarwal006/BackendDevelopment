# Day 6: Server-Side Rendering (SSR) Demo

A small Express.js app that demonstrates **server-side rendering** using the **EJS** template engine. The server fills HTML templates with data and sends the finished page to the browser.

## What This Demonstrates

- Setting up EJS as the view engine in Express
- Passing data from routes to templates with `res.render()`
- Printing values with `<%= %>` and looping with `<% %>`
- Conditional CSS classes (zebra-striped table rows)
- Serving static assets (CSS) from the `public` folder

## Tech Stack

- Node.js
- Express 5
- EJS
- nodemon (development only)

## Project Structure

```
ssr-demo/
├── app.js               # Express server and routes
├── package.json
├── views/
│   ├── home.ejs         # Home page
│   ├── students.ejs     # Student table
│   └── about.ejs        # Course info
└── public/
    └── css/
        └── style.css    # Styles used by the students page
```

> `views/` is the default folder Express looks in for templates, and `public/` is served as static files.

## Getting Started

### Prerequisites

- [Node.js](https://nodejs.org/) and npm

### Install

```bash
cd ssr-demo
npm install
```

### Run

```bash
npm start        # runs: node app.js
```

For auto-restart on file changes during development:

```bash
npm run dev      # runs: nodemon app.js
```

Open **http://localhost:3000** in your browser.

## Routes

| Route       | Template        | Data passed                                   | Description                          |
|-------------|-----------------|-----------------------------------------------|--------------------------------------|
| `/`         | `home.ejs`      | `name`, `students`                            | Greeting page ("Hello, Aarav!")      |
| `/students` | `students.ejs`  | `students`                                    | Table of students with alternating row colors |
| `/about`    | `about.ejs`     | `course`, `lecturer`                          | Course and lecturer details          |

## Sample Data

The student list is an in-memory array defined in `app.js`:

| Name  | Branch |
|-------|--------|
| Aarav | CSE    |
| Diya  | ECE    |
| Rohan | IT     |

## How It Works

1. The browser requests a URL such as `/students`.
2. Express matches the route and calls `res.render('students', { students })`.
3. EJS runs the template on the server, looping over the data and generating plain HTML.
4. The finished HTML page is sent to the browser.

Key EJS syntax used:

| Syntax        | Purpose                                  | Example                          |
|---------------|------------------------------------------|----------------------------------|
| `<%= value %>`| Output an HTML-escaped value             | `<%= student.name %>`            |
| `<% code %>`  | Run JavaScript (loops, conditions)       | `<% students.forEach(...) { %>`  |

### Alternating row styling

In `students.ejs`, each row's class depends on its index:

```ejs
<tr class="<%= index % 2 === 0 ? 'row-even' : 'row-odd' %>">
```

`style.css` then colors `.row-even` white and `.row-odd` light gray, on a light blue page background.

## Notes

- `students.ejs` links the stylesheet at `/css/style.css`, so the CSS file must be saved as `public/css/style.css`. The other pages do not load any stylesheet.
- Data is hard-coded; there is no database.
- The port (3000) is fixed in `app.js`.

## Course Info

- **Course:** Backend Development
- **Lecturer:** Dr Prateek Raj Gautam
- **Topic:** Day 6, Server-Side Rendering with EJS

## License

ISC