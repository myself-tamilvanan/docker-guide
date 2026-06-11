# Chapter 09 — Docker Compose: Multi-Container Apps
Timestamp: 3:04:07 – 3:40:00

## Learning Objectives
- Write a docker-compose.yml from scratch
- Start, stop, and manage multi-container applications
- Build a Python Flask + Redis counter app

## Docker Compose File Structure
```yaml
version: "3.9"

services:
  web:                    # Service name = DNS hostname
    image: nginx          # Use existing image OR
    build: .              # Build from Dockerfile
    ports: ["8080:80"]    # Port mappings
    environment: {}       # Env vars
    volumes: []           # Mounts
    depends_on: []        # Startup order

networks: {}              # Custom networks
volumes: {}               # Named volumes
```

## Key Commands
```bash
docker compose up              # Start (foreground)
docker compose up -d           # Start (background)
docker compose down            # Stop + remove containers
docker compose down -v         # Also remove volumes
docker compose ps              # Service status
docker compose logs            # All logs
docker compose logs -f web     # Follow one service
docker compose build           # Build images
docker compose exec web sh     # Shell into service
docker compose restart web     # Restart one service
docker compose pull            # Pull latest images
```

## Exercise 9.1 — Run Flask + Redis App
```bash
cd chapter-09-docker-compose

# Build and start
docker compose up --build

# Open browser: http://localhost:5000
# Refresh — counter increments!
# Visit http://localhost:5000/reset to reset

# Run in background
docker compose up -d --build

# View logs
docker compose logs -f

# Stop
docker compose down
```

## Exercise 9.2 — Scale Services
```bash
docker compose up -d --scale web=3
docker compose ps
docker compose down
```

## Key Terms
| Term | Definition |
|------|-----------|
| Service | A container definition in docker-compose.yml |
| depends_on | Controls startup order |
| networks | Isolated communication channels |
| volumes | Persistent storage declarations |
