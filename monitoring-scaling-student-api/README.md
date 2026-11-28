# Monitoring and Scaling Student APIs (Lectures 40–41)

This project contains two small Student APIs with request logging and health checks:
- FastAPI on container port `8000`
- Express on container port `3000`

## Requirements
- Docker Desktop
- `curl`
- Optional: ApacheBench (`ab`) for a basic benchmark

## 1. Build the images

From this project directory:

```bash
docker build -t student-api-fastapi:1.0 ./fastapi-app
docker build -t student-api-express:1.0 ./express-app
```

## 2. Run one instance of each API

```bash
docker run -d --name student-fastapi -p 8000:8000 student-api-fastapi:1.0
docker run -d --name student-express -p 3000:3000 student-api-express:1.0
```

Test:

```bash
curl http://localhost:8000/
curl http://localhost:8000/health
curl http://localhost:8000/students

curl http://localhost:3000/
curl http://localhost:3000/health
curl http://localhost:3000/students
```

View logs:

```bash
docker logs -f student-fastapi
docker logs -f student-express
```

## 3. Run two FastAPI instances

Stop/remove the single FastAPI container first if it is running:

```bash
docker rm -f student-fastapi
```

Then run two instances:

```bash
docker run -d --name fastapi-1 -p 8001:8000 student-api-fastapi:1.0
docker run -d --name fastapi-2 -p 8002:8000 student-api-fastapi:1.0
```

Test each:

```bash
curl http://localhost:8001/health
curl http://localhost:8002/health
```

## 4. Run two Express instances

```bash
docker rm -f student-express
docker run -d --name express-1 -p 3001:3000 student-api-express:1.0
docker run -d --name express-2 -p 3002:3000 student-api-express:1.0
```

Test:

```bash
curl http://localhost:3001/health
curl http://localhost:3002/health
```

## 5. Generate controlled requests

macOS/Linux shell:

```bash
for i in {1..20}; do
  curl -s http://localhost:8001/health > /dev/null
  curl -s http://localhost:8002/health > /dev/null
done
```

Compare logs:

```bash
docker logs fastapi-1
docker logs fastapi-2
```

This manually targets each instance; it is not automatic load balancing.

## 6. Optional Nginx load balancer (Docker Compose)

The included `docker-compose.yml` starts two FastAPI instances and Nginx on port `8080`.

```bash
docker compose up --build -d
curl http://localhost:8080/health
```

Nginx distributes requests between the two FastAPI containers using round-robin upstream selection. Check:

```bash
docker compose ps
docker compose logs -f fastapi-1
docker compose logs -f fastapi-2
docker compose logs -f nginx
```

Stop the Compose setup:

```bash
docker compose down
```

## 7. Basic benchmark

If ApacheBench is installed:

```bash
ab -n 100 -c 5 http://localhost:8080/health
```

Use load tests only against systems you own or are authorized to test. This small example is for learning, not production capacity testing.

## Notes
- Each API logs HTTP method, path, status code, and request duration.
- The `/health` endpoint is a lightweight liveness check; it does not verify database connectivity.
- The example APIs use in-memory sample data. A real horizontally scaled application should use a shared database for persistent data and a shared session/cache store where required.
- Do not log passwords, access tokens, or other sensitive information.
