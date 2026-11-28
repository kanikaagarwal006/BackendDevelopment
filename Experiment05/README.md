# Experiment 05 – JavaScript Fundamentals

Practice with core JavaScript concepts: **arrays, objects, functions, string methods** and basic **add / read / update** operations. The code runs in the browser console (via `index.html`) and in the terminal with **Node.js**. A small library example ties these ideas together.

## Aim

To understand how JavaScript stores and manipulates data using arrays, objects, strings and functions, as a foundation for backend development with Node.js.

## Project Structure

```
Experiment05/
├── index.html     # Loads script.js; results appear in the browser console
├── script.js      # Arrays, objects and functions
├── script2.js     # String methods, array and object operations
├── library.js     # Mini library: add and find books
└── README.md
```

## How to Run

### Option 1 – Node.js (terminal)

```bash
cd Experiment05
node script.js
node script2.js
node library.js
```

### Option 2 – Browser console

1. Open `index.html` in a browser.
2. Open the developer console (`F12`, or `Cmd + Option + C` on Mac).
3. The output of `script.js` appears in the console.

> `index.html` only loads `script.js`. To see `script2.js` or `library.js` in the browser, add another `<script src="..."></script>` tag, or run them with Node.

---

## 1. `script.js` – Arrays, Objects, Functions

### Arrays

```js
const fruits = ['Apple', 'Banana', 'Mango'];
fruits.push('Orange');
```

`push()` adds an element to the end of the array.

### Objects

```js
const student = { name: 'John Doe', age: 20, course: 'Backend Development' };
console.log(student.name);
```

Objects store data as key–value pairs, accessed with dot notation.

### Functions

```js
function greet(name) {
    return `Hello, ${name}! Welcome to Backend Development Lab.`;
}
```

Uses a **template literal** (backticks and `${}`) to insert a value into a string.

### Output

```
--- Array Demonstration ---
Fruits array: [ 'Apple', 'Banana', 'Mango' ]
After push: [ 'Apple', 'Banana', 'Mango', 'Orange' ]

--- Object Demonstration ---
Student object: { name: 'John Doe', age: 20, course: 'Backend Development' }
Student Name: John Doe

--- Function Demonstration ---
Hello, Student! Welcome to Backend Development Lab.
```

---

## 2. `script2.js` – String, Array and Object Methods

### String methods

| Method | Purpose | Result |
|--------|---------|--------|
| `toUpperCase()` | Converts to uppercase | `BACKEND DEVELOPMENT` |
| `toLowerCase()` | Converts to lowercase | `backend development` |
| `split(" ")` | Splits into an array by a delimiter | `[ 'Backend', 'Development' ]` |

### Array operations

| Operation | Code | Result |
|-----------|------|--------|
| Add | `items.push('MongoDB')` | `[ 'Node', 'Express', 'MongoDB' ]` |
| Read | `items[0]` | `Node` |
| Update | `items[0] = 'Node.js'` | `[ 'Node.js', 'Express', 'MongoDB' ]` |

### Object operations

| Operation | Code | Result |
|-----------|------|--------|
| Add | `user.age = 25` | `{ name: 'John', role: 'Dev', age: 25 }` |
| Read | `user.name` | `John` |
| Update | `user.role = "Senior Dev"` | `{ name: 'John', role: 'Senior Dev', age: 25 }` |

These add / read / update steps correspond to the **C**reate, **R**ead and **U**pdate parts of CRUD.

---

## 3. `library.js` – Mini Library

An array of book objects with two functions.

```js
const library = [];

function addBook(title, author) {
    library.push({ title: title, author: author });
}

function findBook(title) {
    return library.find(book => book.title === title);
}
```

- `addBook()` creates an object and adds it to the `library` array.
- `findBook()` uses `Array.find()` with an **arrow function** to return the first book whose title matches, or `undefined` if there is none.

### Output

```
Library: [
  { title: 'The Alchemist', author: 'Paulo Coelho' },
  { title: 'Harry Potter', author: 'J.K. Rowling' }
]
Found Book: { title: 'The Alchemist', author: 'Paulo Coelho' }
Missing Book: undefined
```

Searching for a book that was never added ("The Hobbit") returns `undefined`.

---

## Console Output in the Browser

Opening `index.html` runs `script.js`, and the same output appears in the browser's console, with each line tagged with the file and line number (for example `script.js:3`). This is useful for debugging.

## Key Concepts

| Concept | Example |
|---------|---------|
| `const` / `let` | `const fruits`, `let items` |
| Array | `['Apple', 'Banana']`, `push()`, index access |
| Object | `{ name: 'John' }`, dot notation |
| Function | `function greet(name) {...}` |
| Template literal | `` `Hello, ${name}!` `` |
| Arrow function | `book => book.title === title` |
| Higher-order array method | `find()` |
| String methods | `toUpperCase()`, `toLowerCase()`, `split()` |
| Logging | `console.log()` |

## Notes

- `findBook()` uses strict equality (`===`), so the search is **case-sensitive** and needs the exact title: `"the alchemist"` would not match `"The Alchemist"`.
- `const` stops you reassigning a variable, but the contents of an array or object declared with `const` can still change (as `push()` does).
- `script2.js` uses `let` for `items` and `user`, though `const` would also work since they are never reassigned.

## Learning Outcomes

- Create and modify arrays and objects.
- Write functions, including arrow functions and template literals.
- Use common string and array methods.
- Run JavaScript both in the browser and with Node.js.
- Combine these basics into a small program (the library example).