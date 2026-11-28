# Day 12 – Monitoring and Scaling Student APIs

Two small Student APIs, one in **FastAPI** and one in **Express**, extended with **request logging** and **health checks**, then **scaled horizontally** by running several containers. An **Nginx load balancer** with **Docker Compose** spreads requests across two FastAPI instances.

## Aim

To understand how to monitor a containerized service through structured logs and health checks, and how to scale it by running multiple instances behind a load balancer.

## Project Structure

```
monitoring-scaling-student-api/
├── docker-compose.yml        # 2 x FastAPI + Nginx
├── README.md
├── fastapi-app/
│   ├── Dockerfile
│   ├── main.py               # FastAPI app with logging middleware
│   └── requirements.txt
├── express-app/
│   ├── Dockerfile
│   ├── server.js             # Express app with logging middleware
│   └── package.json
└── nginx/
    └── nginx.conf            # Load balancer configuration (see below)
```

## Requirements

- Docker Desktop
- `curl`
- Optional: ApacheBench (`ab`) for a basic benchmark

---

## The APIs

Both APIs provide the same endpoints and sample data (an in-memory list with Aarav and Diya).

| Method | Route | Response |
|--------|-------|----------|
| GET | `/` | `{"application": "Student API", "framework": "...", "status": "running"}` |
| GET | `/health` | `{"status": "healthy"}` |
| GET | `/students` | List of students |

| | FastAPI | Express |
|---|---------|---------|
| Container port | 8000 | 3000 |
| Dependencies | `fastapi==0.115.12`, `uvicorn[standard]==0.34.0` | `express ^5.1.0` |
| Base image | `python:3.12-slim` | `node:22-alpine` |

---

## Monitoring

### Request logging

Each API logs the **HTTP method, path, status code and request duration** for every request.

**FastAPI** uses a middleware (`@app.middleware("http")`) that times each request with `time.perf_counter()` and logs it with Python's `logging` module. If an exception occurs, it logs the error with status 500 (`logger.exception`) and re-raises it.

```
2026-11-28 08:16:57,276 INFO method=GET path=/health status=200 duration_ms=0.95
```

**Express** uses a middleware that records `process.hrtime.bigint()` at the start and logs a **JSON line** when the response finishes (`res.on("finish", ...)`):

```json
{"time":"2026-11-28T08:16:57.276Z","level":"info","method":"GET","path":"/health","status":200,"duration_ms":0.95}
```

Express also has a **central error handler** that logs the error as JSON and returns `{"error": "Internal server error"}` with status 500, so internal details are not leaked to clients.

> The structured, one-line-per-request format is easy to search and to feed into log tools. Never log passwords, tokens or other sensitive data.

### Health check

`GET /health` is a lightweight **liveness check**. Load balancers and orchestrators call it to see if an instance is alive. It does not check database connectivity, so a fuller version would also test its dependencies.

### Viewing logs

```bash
docker logs student-fastapi
docker logs -f student-express      # -f follows the log live
```

---

## 1. Build the images

```bash
docker build -t student-api-fastapi:1.0 ./fastapi-app
docker build -t student-api-express:1.0 ./express-app
```

## 2. Run one instance of each API

```bash
docker run -d --name student-fastapi -p 8000:8000 student-api-fastapi:1.0
docker run -d --name student-express -p 3000:3000 student-api-express:1.0
```

```bash
curl http://localhost:8000/health
curl http://localhost:3000/health
```

## 3. Scale: run two instances manually

Each instance needs its own host port because two containers cannot publish the same one.

```bash
docker rm -f student-fastapi
docker run -d --name fastapi-1 -p 8001:8000 student-api-fastapi:1.0
docker run -d --name fastapi-2 -p 8002:8000 student-api-fastapi:1.0

docker rm -f student-express
docker run -d --name express-1 -p 3001:3000 student-api-express:1.0
docker run -d --name express-2 -p 3002:3000 student-api-express:1.0
```

Generate requests against each instance and compare logs:

```bash
for i in {1..20}; do
  curl -s http://localhost:8001/health > /dev/null
  curl -s http://localhost:8002/health > /dev/null
done

docker logs fastapi-1
docker logs fastapi-2
```

This sends traffic to each instance **by hand**; it is not automatic load balancing.

---

## 4. Load balancing with Nginx and Docker Compose

### `docker-compose.yml`

```yaml
services:
  fastapi-1:
    build: ./fastapi-app
    image: student-api-fastapi:1.0
    container_name: fastapi-1
    expose:
      - "8000"

  fastapi-2:
    build: ./fastapi-app
    image: student-api-fastapi:1.0
    container_name: fastapi-2
    expose:
      - "8000"

  nginx:
    image: nginx:alpine
    container_name: student-lb
    ports:
      - "8080:8080"
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
    depends_on:
      - fastapi-1
      - fastapi-2
```

| Key | Meaning |
|-----|---------|
| `build` / `image` | Builds the FastAPI image from `./fastapi-app` and tags it |
| `expose: "8000"` | Opens port 8000 **only inside the Docker network**; the APIs are not reachable directly from the host |
| `ports: "8080:8080"` | Publishes only Nginx on the host, making it the single entry point |
| `volumes: ... :ro` | Mounts the Nginx config into the container as read-only |
| `depends_on` | Starts the two APIs before Nginx |

Compose puts all services on one network, so Nginx can reach the APIs by **service name** (`fastapi-1`, `fastapi-2`).

### `nginx/nginx.conf`

This file was not part of the uploaded files. A configuration that matches the Compose file looks like this:

```nginx
events {}

http {
    upstream fastapi_backend {
        server fastapi-1:8000;
        server fastapi-2:8000;
    }

    server {
        listen 8080;

        location / {
            proxy_pass http://fastapi_backend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
        }
    }
}
```

By default, Nginx distributes requests across the `upstream` servers using **round-robin**: first to `fastapi-1`, then `fastapi-2`, and so on.

### Run

```bash
docker compose up --build -d
curl http://localhost:8080/health
```

### Inspect

```bash
docker compose ps
docker compose logs -f fastapi-1
docker compose logs -f fastapi-2
docker compose logs -f nginx
```

### Stop

```bash
docker compose down
```

---

## Results from the Screenshots

### Browser: `http://localhost:8080/health`

```json
{ "status": "healthy" }
```

A request to Nginx on port 8080 returns the response from one of the FastAPI containers.

### `docker compose ps`

| Name | Image | Service | Status | Ports |
|------|-------|---------|--------|-------|
| `fastapi-1` | `student-api-fastapi:1.0` | `fastapi-1` | Up | `8000/tcp` (internal only) |
| `fastapi-2` | `student-api-fastapi:1.0` | `fastapi-2` | Up | `8000/tcp` (internal only) |
| `student-lb` | `nginx:alpine` | `nginx` | Up | `0.0.0.0:8080->8080/tcp` |

All three containers are running; only Nginx is published to the host.

### `docker logs fastapi-1` and `docker logs fastapi-2`

- Both instances show the Uvicorn startup messages and "Uvicorn running on http://0.0.0.0:8000".
- **Each request produces two lines:** the application's own log line (`method=GET path=/health status=200 duration_ms=...`) and Uvicorn's access line (`"GET /health HTTP/1.1" 200 OK`).
- Every request comes from the same client address, `172.19.0.4`, which is the **Nginx container**, not your browser. Requests pass through the load balancer.
- Both containers handled requests during the same burst at `08:16:57`, with their timestamps **interleaved** (a request on `fastapi-2`, then `fastapi-1`, and so on). This is what round-robin load balancing looks like.
- Request durations are around 0.6–1.6 ms.
- A `GET /favicon.ico` shows `status=404`: browsers request this icon automatically and the API has no such route. It is harmless, but it shows that the logs capture client errors too.

---

## 5. Basic Benchmark (optional)

```bash
ab -n 100 -c 5 http://localhost:8080/health
```

| Flag | Meaning |
|------|---------|
| `-n 100` | Total number of requests |
| `-c 5` | Number of concurrent requests |

Only run load tests against systems you own or are authorized to test. This is a learning exercise, not a production capacity test.

---

## Key Concepts

| Concept | Meaning |
|---------|---------|
| Monitoring | Observing a running service through logs and health checks |
| Structured logging | Consistent, machine-readable log lines (method, path, status, duration) |
| Middleware | Code that runs around every request, used here for logging |
| Health check | A lightweight endpoint showing that the service is alive |
| Horizontal scaling | Adding more instances rather than making one instance bigger |
| Load balancer | Distributes incoming requests across instances (Nginx here) |
| Round-robin | Requests are handed to each instance in turn |
| Reverse proxy | Nginx receives client requests and forwards them to the backends |
| Docker Compose | Defines and runs several containers with one file |
| `expose` vs `ports` | Internal-only port vs port published to the host |

## Notes and Limitations

- **Stateless services:** the APIs keep data in memory, so every instance has its own copy. A real horizontally scaled app needs a shared database, plus a shared session or cache store where needed.
- **Liveness only:** `/health` does not verify a database or other dependencies.
- **Single point of failure:** one Nginx container is itself a single point of failure. Production setups run redundant load balancers.
- **Nginx only fronts FastAPI:** the Compose setup balances the two FastAPI containers; the Express instances are run manually.
- **Express 5:** this project uses `express ^5.1.0`, while Day 11 used Express 4. The routes and middleware here work with both.
- **Logs only:** these logs show *what happened*. Real monitoring adds metrics (request rate, error rate, latency percentiles), dashboards and alerts, for example with Prometheus and Grafana.
- **Cleanup:** remove the manual containers with `docker rm -f fastapi-1 fastapi-2 express-1 express-2`. Because Compose also uses the names `fastapi-1` and `fastapi-2`, remove the manual containers first to avoid a "container name already in use" error.

## Learning Outcomes

- Add request logging and error handling middleware to FastAPI and Express.
- Use health endpoints and container logs to monitor services.
- Run multiple instances of the same image on different ports.
- Configure Nginx as a round-robin load balancer with Docker Compose.
- Read container logs to confirm that traffic is being shared between instances.