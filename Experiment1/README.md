# Experiment 1 – HTML5 Elements Demonstration

A single-page website that demonstrates the core HTML5 elements: semantic layout, text formatting, lists, images, tables, forms and multimedia (audio and video). Basic CSS is included in a `<style>` block for layout and appearance.

## Aim

To create a web page using HTML5 elements and understand how structure (HTML) and presentation (CSS) work together.

## Project Structure

```
Experiment1/
├── index.html                                  # The web page (HTML + CSS)
├── WhatsApp Image 2026-02-19 at 21.42.41.jpeg  # Image used in the Image section
├── Frozen_-_Let_It_Go_(mp3.pm).mp3             # Audio file
├── WhatsApp Video 2026-08-09 at 10.02.45.mp4   # Video file
└── README.md
```

> The image, audio and video files must be in the **same folder** as `index.html` with exactly these names, otherwise they will not load.

## How to Run

1. Put `index.html` and the media files in the same folder.
2. Double-click `index.html`, or right-click and open it with a browser (Chrome, Edge, Firefox, Safari).

No installation or server is needed.

---

## Page Sections and Elements Used

### Semantic layout

| Element | Purpose in this page |
|---------|----------------------|
| `<header>` | Page title and experiment name |
| `<nav>` | Links that jump to each section (`#about`, `#lists`, `#table`, `#form`, `#media`) |
| `<main>` | Holds the main content of the page |
| `<section>` | Groups related content (About, Lists, Image, Table, Form, Multimedia) |
| `<footer>` | Closing bar at the bottom of the page |

### 1. About HTML5 – text formatting

| Tag | Result |
|-----|--------|
| `<b>` | Bold text |
| `<strong>` | Important text (bold, with meaning) |
| `<i>` | Italic text |
| `<em>` | Emphasized text (italic, with meaning) |
| `<u>` | Underlined text |
| `<small>` | Small text |
| `<br>` | Line break |

### 2. Lists

- `<ul>` with `<li>` – unordered (bulleted) list: HTML, CSS, JavaScript
- `<ol>` with `<li>` – ordered (numbered) list: Learn HTML, Learn CSS, Learn JavaScript

### 3. Image

```html
<img src="WhatsApp Image 2026-02-19 at 21.42.41.jpeg" alt="Sample Image" width="300">
```

The `alt` attribute describes the image for screen readers and when the image fails to load.

### 4. Table

A `<table>` with a header row (`<th>`) and three data rows (`<tr>` / `<td>`):

| ID | Name | Course |
|----|------|--------|
| 1 | Aarav | CSE |
| 2 | Diya | ECE |
| 3 | Rohan | IT |

### 5. Form

| Control | Element / type |
|---------|----------------|
| Name | `<input type="text">` with `placeholder` |
| Email | `<input type="email">` (browser checks the email format) |
| Password | `<input type="password">` (hides the characters) |
| Date of birth | `<input type="date">` (date picker) |
| Gender | `<input type="radio">` (choose one; both share `name="gender"`) |
| Skills | `<input type="checkbox">` (choose several) |
| Course | `<select>` with `<option>` (drop-down list) |
| Message | `<textarea>` (multi-line text) |
| Buttons | `<input type="submit">` and `<input type="reset">` |

Each control has a `<label for="...">` linked to the input's `id`, so clicking the label focuses the field. This also improves accessibility.

### 6. Multimedia

```html
<audio controls>
    <source src="Frozen_-_Let_It_Go_(mp3.pm).mp3" type="audio/mpeg">
</audio>

<video width="400" controls>
    <source src="WhatsApp Video 2026-08-09 at 10.02.45.mp4" type="video/mp4">
</video>
```

- `controls` shows the built-in play, pause and volume controls.
- The text inside `<audio>` and `<video>` is shown only if the browser does not support the element.

---

## CSS Summary

| Selector | Styling |
|----------|---------|
| `body` | Arial font, light grey background |
| `header`, `footer` | Dark blue background, white text, rounded corners |
| `nav` | Darker blue bar with white, centered links |
| `section` | White card with padding and rounded corners |
| `table`, `th`, `td` | Full-width table with collapsed borders and a shaded header |
| `input`, `select`, `textarea` | Block layout, padded, up to 400px wide |
| `input[type="radio"]`, `input[type="checkbox"]` | Kept inline so they sit next to their labels |
| `input[type="submit"]`, `input[type="reset"]` | Blue buttons with white text |

## Notes and Possible Improvements

- **Form doesn't send data:** The form has no `action` and its inputs have no `name` attributes (apart from the radio buttons), so submitting it would not send any values. Add `name` attributes and an `action` URL when connecting it to a backend.
- **Label mismatch:** The header says "Web Technology Lab - Experiment 1" while the footer says "Backend Development - Experiment 1". Make them match.
- **Relative paths:** The media file names contain spaces and parentheses. Renaming them to simple names such as `image.jpeg`, `audio.mp3` and `video.mp4` avoids path problems.
- **Semantic tags:** `<b>`, `<i>` and `<u>` only change appearance; prefer `<strong>` and `<em>` when the text has meaning.

## Learning Outcomes

- Structure a page with semantic HTML5 elements.
- Format text and create ordered and unordered lists.
- Insert images, tables, audio and video.
- Build a form using different input types, labels, drop-downs and text areas.
- Use internal links (`href="#id"`) for in-page navigation.
- Style a page using embedded CSS.