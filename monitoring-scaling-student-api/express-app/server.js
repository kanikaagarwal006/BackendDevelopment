const express = require("express");

const app = express();
const port = process.env.PORT || 3000;

const students = [
  { id: 1, name: "Aarav", course: "Backend Development" },
  { id: 2, name: "Diya", course: "Backend Development" }
];

// Request logging middleware
app.use((req, res, next) => {
  const start = process.hrtime.bigint();

  res.on("finish", () => {
    const durationMs =
      Number(process.hrtime.bigint() - start) / 1_000_000;

    console.log(JSON.stringify({
      time: new Date().toISOString(),
      level: "info",
      method: req.method,
      path: req.originalUrl,
      status: res.statusCode,
      duration_ms: Number(durationMs.toFixed(2))
    }));
  });

  next();
});

app.get("/", (req, res) => {
  res.json({
    application: "Student API",
    framework: "Express",
    status: "running"
  });
});

app.get("/health", (req, res) => {
  res.json({ status: "healthy" });
});

app.get("/students", (req, res) => {
  res.json(students);
});

// Central error handler
app.use((error, req, res, next) => {
  console.error(JSON.stringify({
    time: new Date().toISOString(),
    level: "error",
    message: error.message,
    path: req.originalUrl
  }));

  res.status(500).json({ error: "Internal server error" });
});

app.listen(port, "0.0.0.0", () => {
  console.log(`Express API listening on port ${port}`);
});
