# Chapter 08 — Data Persistence: Volumes & Bind Mounts
Timestamp: 2:38:00 – 3:04:07

## Learning Objectives
- Understand why container data is ephemeral by default
- Use Docker volumes for persistent storage
- Use bind mounts for development workflows

## Storage Types
| Type | Description | Best For |
|------|-------------|----------|
| Volume | Docker-managed at /var/lib/docker/volumes/ | Production data |
| Bind Mount | Maps a host directory into container | Development |
| tmpfs | In-memory, not persisted | Sensitive temp data |

## Exercise 8.1 — Demonstrate Ephemeral Storage
```bash
docker run --name ephemeral alpine sh -c "echo hello > /data/test.txt"
docker rm ephemeral
# Data is GONE
```

## Exercise 8.2 — Named Volumes (data survives container deletion)
```bash
docker volume create mydata
docker volume ls
docker volume inspect mydata

docker run --name writer -v mydata:/data alpine \
  sh -c "echo 'Persistent!' > /data/test.txt"
docker rm writer

# New container, same volume — data survives!
docker run --rm -v mydata:/data alpine cat /data/test.txt

docker volume rm mydata
```

## Exercise 8.3 — Bind Mounts (live dev reload)
```bash
mkdir -p /tmp/html-demo
echo "<h1>Live!</h1>" > /tmp/html-demo/index.html

docker run -d --name devweb -p 8080:80 \
  -v /tmp/html-demo:/usr/share/nginx/html nginx

curl http://localhost:8080

# Edit on HOST — container sees it immediately!
echo "<h1>Updated!</h1>" > /tmp/html-demo/index.html
curl http://localhost:8080

docker stop devweb && docker rm devweb
```

## Exercise 8.4 — Docker Compose with Volumes
```bash
cd chapter-08-volumes-and-persistence
docker compose up
docker compose down          # Data persists
docker compose up            # Data still there!
docker compose down -v       # This removes volumes too
```

## Key Terms
| Term | Definition |
|------|-----------|
| Volume | Docker-managed persistent storage |
| Bind mount | Host directory mapped into container |
| Ephemeral | Temporary — lost when container is removed |
| docker volume | CLI command to manage volumes |
