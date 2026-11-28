# Day 11 – Portable Student API: Containerizing FastAPI and Express with Docker

The same **Student API** is implemented twice, once in **FastAPI** (Python) and once in **Express** (Node.js). Each is packaged into its own **Docker image** so that it runs the same way on any machine with Docker, without installing Python or Node.js locally.

## Aim

To understand containerization by writing a `Dockerfile` for two different technology stacks, building images, running containers with port mapping, and verifying the services from the host machine.

## Project Structure

```
student-docker-api/
├── README.md
├── fastapi-app/
│   ├── Dockerfile          # Python 3.12 image
│   ├── main.py             # FastAPI application
│   └── requirements.txt    # Pinned Python dependencies
└── express-app/
    ├── Dockerfile          # Node 22 image
    ├── server.js           # Express application
    └── package.json
```

## Requirements

- Docker Desktop (macOS / Windows) or Docker Engine (Linux)
- `curl` (optional; a browser or API client also works)

---

## The API

Both implementations expose the same three endpoints and return the same data.

| Method | Route | Response |
|--------|-------|----------|
| GET | `/` | `{"application": "Student API", "framework": "FastAPI" or "Express", "status": "running"}` |
| GET | `/health` | `{"status": "healthy"}` |
| GET | `/students` | List of students (below) |

```json
[
  { "id": 1, "name": "Aarav", "course": "Backend Development" },
  { "id": 2, "name": "Diya",  "course": "Backend Development" }
]
```

Students are kept in an in-memory list, so there is no database. The `/health` endpoint is a common pattern that monitoring tools and orchestrators use to check that a service is alive.

| | FastAPI | Express |
|---|---------|---------|
| Language | Python 3.12 | Node.js 22 |
| Server | Uvicorn | Node's built-in HTTP server via Express |
| Port | 8000 | 3000 (or the `PORT` environment variable) |
| Dependencies | `fastapi==0.115.6`, `uvicorn[standard]==0.34.0` | `express ^4.21.2` |
| Extra | Automatic docs at `/docs` | – |

---

## Dockerfiles

### FastAPI (`fastapi-app/Dockerfile`)

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Express (`express-app/Dockerfile`)

```dockerfile
FROM node:22-alpine

WORKDIR /app

COPY package*.json ./
RUN npm install --omit=dev

COPY server.js .

EXPOSE 3000

CMD ["npm", "start"]
```

### What each instruction does

| Instruction | Purpose |
|-------------|---------|
| `FROM` | Base image: `python:3.12-slim` (small Debian-based Python) or `node:22-alpine` (very small Alpine-based Node) |
| `WORKDIR /app` | Sets the working directory inside the container |
| `COPY requirements.txt .` / `COPY package*.json ./` | Copies only the dependency list first |
| `RUN pip install ...` / `RUN npm install --omit=dev` | Installs dependencies at build time (`--no-cache-dir` and `--omit=dev` keep the image small) |
| `COPY main.py .` / `COPY server.js .` | Copies the application code |
| `EXPOSE` | Documents which port the app listens on (it does not publish the port by itself) |
| `CMD` | The command that runs when the container starts |

### Why copy dependencies before the code?

Docker builds an image in **layers** and caches each one. Dependencies change rarely and code changes often, so installing them in an earlier layer means that editing `main.py` or `server.js` does not trigger a slow reinstall; Docker reuses the cached dependency layer.

---

## Build and Run

### FastAPI

```bash
cd fastapi-app
docker build -t student-api-fastapi:1.0 .
docker run -d --name student-fastapi -p 8000:8000 student-api-fastapi:1.0
```

### Express

```bash
cd express-app
docker build -t student-api-express:1.0 .
docker run -d --name student-express -p 3000:3000 student-api-express:1.0
```

### Command options

| Option | Meaning |
|--------|---------|
| `-t name:tag` | Names and tags the image (e.g. `student-api-fastapi:1.0`) |
| `.` | Build context: the current folder, containing the Dockerfile |
| `-d` | Run in the background (detached) |
| `--name` | Gives the container a readable name |
| `-p host:container` | Publishes a container port on the host (e.g. `8000:8000`) |

---

## Testing

### FastAPI (port 8000)

```bash
curl http://localhost:8000/
curl http://localhost:8000/health
curl http://localhost:8000/students
```

Interactive docs (Swagger UI): <http://localhost:8000/docs>

### Express (port 3000)

```bash
curl http://localhost:3000/
curl http://localhost:3000/health
curl http://localhost:3000/students
```

Terminal output:

```
{"application":"Student API","framework":"Express","status":"running"}
{"status":"healthy"}
[{"id":1,"name":"Aarav","course":"Backend Development"},{"id":2,"name":"Diya","course":"Backend Development"}]
```

### Results from the screenshots

| What was tested | Result |
|-----------------|--------|
| `http://localhost:8000/` | `{"application": "Student API", "framework": "FastAPI", "status": "running"}` |
| `http://localhost:8000/health` | `{"status":"healthy"}` |
| `http://localhost:8000/students` | JSON list with Aarav (id 1) and Diya (id 2) |
| Swagger UI at `/docs` | "Student API - FastAPI" page listing `GET /`, `GET /health` and `GET /students` |
| `GET /students` executed in Swagger | Status **200**, the generated `curl` command, the JSON body, and headers showing `content-type: application/json` and `server: uvicorn` |
| Express `curl` commands | All three endpoints return the expected JSON from port 3000 |

The same data coming back from both containers confirms the two implementations behave identically.

---

## Check and Clean Up

```bash
docker ps                                       # running containers
docker logs student-fastapi                     # view logs
docker logs student-express
docker stop student-fastapi student-express     # stop
docker rm student-fastapi student-express       # remove
```

Useful extras:

```bash
docker images                                   # list images
docker ps -a                                    # include stopped containers
docker rmi student-api-fastapi:1.0 student-api-express:1.0   # remove images
```

---

## Troubleshooting

**Problem:** The API cannot be reached from the host machine.

**Cause:** The application may be listening only on `127.0.0.1` inside the container. That address is local to the container, so published ports cannot reach it.

**Solution:** Bind the server to `0.0.0.0` and publish the container port with `-p`. Both applications here already do this:

- FastAPI: `uvicorn main:app --host 0.0.0.0 --port 8000`
- Express: `app.listen(port, "0.0.0.0", ...)`

Other common issues:

| Problem | Fix |
|---------|-----|
| `port is already allocated` | Another process or container uses the port. Stop it or map a different host port, e.g. `-p 8001:8000` |
| `container name is already in use` | Run `docker rm <name>` first |
| Code change not visible | Rebuild the image with `docker build` and start a new container |

---

## Key Concepts

| Concept | Meaning |
|---------|---------|
| Image | A read-only template containing the app and everything it needs |
| Container | A running instance of an image |
| Dockerfile | Step-by-step instructions to build an image |
| Layer caching | Unchanged steps are reused, making rebuilds faster |
| Port mapping | `-p host:container` makes a container port reachable from the host |
| Binding to `0.0.0.0` | Lets a server accept connections from outside the container |
| Tags | Version labels such as `:1.0` |
| Portability | The same image runs identically on any machine with Docker |

## Notes and Possible Improvements

- **Add a `.dockerignore`:** exclude `node_modules`, `__pycache__`, `.git` and similar files from the build context to speed up builds and keep images clean.
- **Run as a non-root user:** the containers run as root by default. Add a `USER` instruction for better security.
- **Add a `HEALTHCHECK`:** Docker can use the `/health` endpoint to mark a container as healthy or unhealthy.
- **Use `docker compose`:** one `compose.yaml` can start both services with a single command.
- **Swagger response example:** in the `/docs` page, `/health` shows an example response of `"string"` because the function has no declared response model. Adding a Pydantic `response_model` makes the docs show the real shape.
- **Lockfile for Express:** copy `package-lock.json` too (the `package*.json` pattern does this if the file exists) and use `npm ci` for reproducible installs.
- **In-memory data:** the student list resets whenever the container restarts. Use a database and a volume for persistent data.

## Learning Outcomes

- Write Dockerfiles for Python and Node.js applications.
- Build images, tag them and run containers with port publishing.
- Verify containerized services with `curl`, the browser and Swagger UI.
- Inspect logs and manage the container lifecycle.
- Diagnose the common "cannot reach the container" problem caused by binding to `127.0.0.1`.