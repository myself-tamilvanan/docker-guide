# Chapter 06 — Basic Docker Commands
Timestamp: 1:42:24 – 2:08:38

## Learning Objectives
- Use core Docker CLI commands: pull, run, stop, rm, inspect
- Run interactive and detached containers
- Understand container lifecycle

## Commands Reference
```bash
docker pull <image>[:tag]          # Download image
docker run [options] <image>       # Create + start container
  -d                               # Detached / background
  -it                              # Interactive terminal
  --name <name>                    # Assign name
  -p <host>:<container>            # Port mapping
  --rm                             # Auto-remove on stop
  -e KEY=VALUE                     # Environment variable
  -v <host-path>:<container-path>  # Volume mount

docker ps                          # Running containers
docker ps -a                       # All containers
docker stop <name|id>              # Stop container
docker rm <name|id>                # Remove container
docker logs <name|id>              # View logs
docker logs -f <name|id>           # Follow logs live
docker exec -it <name> bash        # Shell into container
docker inspect <name|id>           # Full JSON metadata
docker images                      # List local images
docker rmi <image>:<tag>           # Remove image
docker system prune                # Remove dangling resources
docker system prune -a             # Remove all unused images
```

## Exercise 6.1 — Interactive Ubuntu Container
```bash
docker run -it --name myubuntu ubuntu:22.04 bash
# Inside:
cat /etc/os-release
apt-get update && apt-get install -y curl
curl https://example.com
exit

docker ps -a
docker rm myubuntu
```

## Exercise 6.2 — Nginx Web Server (Detached)
```bash
docker run -d --name webserver -p 8080:80 nginx
docker ps
curl http://localhost:8080
docker logs webserver
docker logs -f webserver
docker stop webserver && docker rm webserver
```

## Exercise 6.3 — Inspect Container Metadata
```bash
docker run -d --name inspect-demo nginx
docker inspect inspect-demo
docker inspect -f '{{.NetworkSettings.IPAddress}}' inspect-demo
docker inspect -f '{{.State.Status}}' inspect-demo
docker stop inspect-demo && docker rm inspect-demo
```

## Exercise 6.4 — Environment Variables
```bash
docker run --rm -e MY_NAME="Docker Learner" -e APP_ENV="dev" alpine env
```

## Key Terms
| Command | Description |
|---------|-------------|
| docker pull | Download image from registry |
| docker run | Create and start container |
| docker stop | Gracefully stop container |
| docker rm | Remove container |
| docker logs | View container stdout/stderr |
| docker exec | Run command in running container |
| docker inspect | Get full container metadata |
