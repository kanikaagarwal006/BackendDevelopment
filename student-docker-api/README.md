# Portable Student API: FastAPI and Express

This project contains the same Student API implemented in FastAPI and Express, with a separate Docker image for each.

## Requirements
- Docker Desktop (macOS/Windows) or Docker Engine (Linux)
- curl (optional; a browser or API client can also be used)

## FastAPI

Build from the `fastapi-app` directory:

```bash
cd fastapi-app
docker build -t student-api-fastapi:1.0 .
docker run -d --name student-fastapi -p 8000:8000 student-api-fastapi:1.0
```

Test:

```bash
curl http://localhost:8000/
curl http://localhost:8000/health
curl http://localhost:8000/students
```

Interactive API documentation: http://localhost:8000/docs

## Express

Build from the `express-app` directory:

```bash
cd express-app
docker build -t student-api-express:1.0 .
docker run -d --name student-express -p 3000:3000 student-api-express:1.0
```

Test:

```bash
curl http://localhost:3000/
curl http://localhost:3000/health
curl http://localhost:3000/students
```

## Check and clean up

```bash
docker ps
docker logs student-fastapi
docker logs student-express
docker stop student-fastapi student-express
docker rm student-fastapi student-express
```

Both implementations provide `GET /`, `GET /health`, and `GET /students`.

## Example troubleshooting
**Problem:** The API cannot be reached from the host machine.

**Cause:** The application may be listening only on `127.0.0.1` inside the container.

**Solution:** Bind the server to `0.0.0.0` and publish the container port with `-p`. Both applications in this project are configured this way.
