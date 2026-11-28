# Experiment 7–8 – ES6 To-Do List App

A browser-based to-do list built with modern **ES6 JavaScript** and **DOM manipulation**. You can add tasks, mark them complete by clicking them, and delete them. It uses `class`, arrow functions, destructuring, the spread operator, template-free DOM creation and event delegation.

## Aim

To apply ES6 features (classes, arrow functions, destructuring, spread syntax, `let` / `const`) and DOM event handling to build a small interactive application.

## Project Structure

```
Experiment7-8/
├── index.html    # Page layout and CSS
├── app.js        # Application logic
└── README.md
```

## How to Run

1. Keep `index.html` and `app.js` in the same folder.
2. Open `index.html` in any modern browser.

No installation or server is needed.

## Features

| Feature | How to use it |
|---------|---------------|
| Add a task | Type in the box and click **Add**, or press **Enter** |
| Mark as done | Click a task; it gets a strikethrough and turns grey |
| Undo done | Click the task again to toggle it back |
| Delete a task | Click the red **Delete** button next to it |
| Empty input | Blank or whitespace-only input is ignored |

---

## Code Walkthrough

### State

```js
let tasks = [];
```

All tasks are kept in one array. The UI is re-rendered from this array whenever it changes.

### `Task` class

```js
class Task {
    constructor(title) {
        this.id = Date.now();
        this.title = title;
        this.completed = false;
    }
}
```

Each task has a unique `id` (from the current timestamp), a `title` and a `completed` flag.

### `renderTasks()`

```js
const renderTasks = () => {
    list.innerHTML = "";
    tasks.forEach(({ id, title, completed }) => { ... });
};
```

- Clears the list, then rebuilds one `<li>` per task.
- **Object destructuring** pulls `id`, `title` and `completed` out of each task.
- Uses `textContent` (not `innerHTML`) to insert the title, so user input is not interpreted as HTML.
- Stores the task's id in `li.dataset.id` (a `data-id` attribute) so clicks can be matched to a task.
- Adds the `done` CSS class to completed tasks.

### `addTask()`

```js
const addTask = () => {
    const title = input.value.trim();
    if (!title) return;
    tasks = [...tasks, new Task(title)];
    input.value = "";
    renderTasks();
};
```

- `trim()` removes spaces; an empty title stops the function.
- The **spread operator** creates a new array with the new task, rather than modifying the old one.

### Event handling

| Event | Handler |
|-------|---------|
| Click on **Add** | `addTask()` |
| `keydown` on the input, key is `Enter` | `addTask()` |
| Click anywhere in the list | Single delegated handler (below) |

**Event delegation:** instead of attaching a listener to every task, one listener on the `<ul>` handles all clicks. `event.target.closest("li")` finds the task that was clicked.

```js
if (event.target.classList.contains("delete-btn")) {
    tasks = tasks.filter(t => t.id !== id);          // delete
} else {
    tasks = tasks.map(t =>
        t.id === id ? { ...t, completed: !t.completed } : t   // toggle
    );
}
renderTasks();
```

- **Delete:** `filter()` returns a new array without the selected task.
- **Toggle:** `map()` returns a new array where the selected task is copied with `{ ...t }` and its `completed` value flipped.

---

## ES6 Features Used

| Feature | Where |
|---------|-------|
| `let` / `const` | Throughout |
| Arrow functions | `renderTasks`, `addTask`, event handlers, `filter` / `map` callbacks |
| Classes | `Task` |
| Destructuring | `({ id, title, completed })` in `renderTasks` |
| Spread operator | `[...tasks, new Task(title)]`, `{ ...t, completed: ... }` |
| Array methods | `forEach`, `filter`, `map` |
| Event delegation | One click listener on the list |
| `dataset` | `li.dataset.id` |
| Immutable updates | New arrays and objects rather than changing existing ones |

## Styling (in `index.html`)

- Centered layout, 500px wide, Arial font.
- Tasks are flex rows with a bottom border, with the Delete button pushed to the right.
- `.done` adds a line-through and grey colour.
- `.delete-btn` is a red button with white text.

## Notes and Possible Improvements

- **No persistence:** tasks are lost when the page is refreshed. Use `localStorage` to save them.
- **Click anywhere to toggle:** clicking anywhere on a task row (not just the text) toggles it, because the handler is on the whole `<li>`.
- **IDs from `Date.now()`:** two tasks created in the same millisecond would share an id. This is unlikely when typing by hand, but `crypto.randomUUID()` or a counter is safer.
- **Script loading:** `app.js` is loaded at the end of `<body>` so the elements exist when the script runs. Alternatively use `defer` in the `<head>`.
- **Accessibility:** adding a `<label>` for the input and making tasks keyboard-focusable would improve usability.

## Learning Outcomes

- Build an interactive page with the DOM API.
- Use ES6 syntax to write shorter, clearer code.
- Update state with `map`, `filter` and spread rather than mutating data.
- Handle many elements with a single delegated event listener.