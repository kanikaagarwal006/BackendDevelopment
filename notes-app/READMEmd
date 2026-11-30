# 📝 Notes App

A simple full-stack notes application. Add, edit, complete, and delete notes through a clean browser UI, backed by an Express REST API and a SQLite database.

## Features

- Add new notes
- Edit existing notes
- Mark notes as complete / incomplete (✅ indicator)
- Delete notes
- Created and updated timestamps on every note
- Persistent storage with SQLite
- XSS-safe rendering of note text (HTML is escaped)

## Tech Stack

| Layer    | Technology                          |
|----------|-------------------------------------|
| Frontend | HTML, CSS, vanilla JavaScript       |
| Backend  | Node.js, Express 5, CORS            |
| Database | SQLite via `better-sqlite3`         |

## Project Structure

```
notes-app/
├── backend/
│   ├── server.js        # Express server + REST API
│   ├── package.json
│   ├── package-lock.json
│   └── database.db      # SQLite file (auto-created on first run)
└── frontend/
    ├── index.html       # Page markup
    ├── style.css        # Styling
    └── script.js        # UI logic
```

> The server serves the `frontend` folder as static files (`../frontend` relative to `server.js`), so the app and API run from a single address.

## Getting Started

### Prerequisites

- [Node.js](https://nodejs.org/) (v18 or newer recommended)
- npm

### Installation

```bash
cd notes-app/backend
npm install
```

### Run the server

```bash
npm start
# or
node server.js
```

Then open **http://localhost:5500** in your browser.

To use a different port:

```bash
PORT=3000 node server.js
```

The database file `database.db` and the `notes` table are created automatically on first launch.

## API Reference

Base URL: `http://localhost:5500/api`

| Method   | Endpoint      | Description                          | Body                                  |
|----------|---------------|--------------------------------------|---------------------------------------|
| `GET`    | `/notes`      | Get all notes (newest first)         | –                                     |
| `POST`   | `/notes`      | Create a note                        | `{ "text": "My note" }`               |
| `PUT`    | `/notes/:id`  | Edit text and/or toggle completion   | `{ "text": "...", "completed": true }` |
| `DELETE` | `/notes/:id`  | Delete a note                        | –                                     |

### Note object

```json
{
  "id": 1,
  "text": "Drink 3L water",
  "completed": false,
  "createdAt": "2026-09-04T06:57:20.000Z",
  "updatedAt": null
}
```

### Example requests

```bash
# Create
curl -X POST http://localhost:5500/api/notes \
  -H "Content-Type: application/json" \
  -d '{"text":"Buy groceries"}'

# List
curl http://localhost:5500/api/notes

# Mark complete
curl -X PUT http://localhost:5500/api/notes/1 \
  -H "Content-Type: application/json" \
  -d '{"completed":true}'

# Delete
curl -X DELETE http://localhost:5500/api/notes/1
```

### Error responses

| Status | Meaning                              |
|--------|--------------------------------------|
| `400`  | Note text is empty                   |
| `404`  | Note with the given id not found     |
| `500`  | Server / database error              |

## Storage Modes

The frontend `script.js` in this repo currently stores notes in the browser's **localStorage** (key: `notes_app_data`), so the UI works even when opened directly (e.g. with Live Server) without the backend. In that mode, notes live only in that browser.

To use the SQLite backend instead, have `script.js` call the `/api/notes` endpoints above using `fetch` rather than reading/writing localStorage.

## Scripts

| Command         | Description              |
|-----------------|--------------------------|
| `npm start`     | Start the Express server |

## License

ISC