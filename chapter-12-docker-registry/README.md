# Chapter 12 — Docker Image Registry: Push, Pull & Tag
Timestamp: 4:54:00 – 5:12:00

## Learning Objectives
- Understand what a Docker registry is
- Push and pull images to/from Docker Hub
- Tag images correctly for versioning
- Use image lifecycle best practices

## Theory

### What is a Registry?
A registry is a storage and distribution system for Docker images.
- Docker Hub: hub.docker.com (public, free)
- AWS ECR: Amazon's private registry
- GCR: Google Container Registry
- GHCR: GitHub Container Registry
- Self-hosted: Harbor, Nexus, JFrog Artifactory

### Image Naming Convention
```
[registry/][username/]image-name[:tag]

Examples:
  nginx                          # Official image (implicit: docker.io/library/nginx:latest)
  nginx:1.25                     # Specific version
  myusername/myapp:1.0           # Your Docker Hub image
  myusername/myapp:latest        # Latest tag
  ghcr.io/org/app:sha-abc123     # GitHub Container Registry
```

## Exercise 12.1 — Login to Docker Hub
```bash
docker login
# Enter your Docker Hub username and password/token
# Or use access token: Settings -> Security -> Access Tokens
```

## Exercise 12.2 — Tag and Push an Image
```bash
cd chapter-12-docker-registry

# Build the image
docker build -t my-docker-app .

# Tag with your Docker Hub username and version
docker tag my-docker-app YOUR_USERNAME/my-docker-app:1.0
docker tag my-docker-app YOUR_USERNAME/my-docker-app:latest

# Verify tags
docker images YOUR_USERNAME/my-docker-app

# Push to Docker Hub
docker push YOUR_USERNAME/my-docker-app:1.0
docker push YOUR_USERNAME/my-docker-app:latest
```

## Exercise 12.3 — Pull Your Image on Another Machine
```bash
# Remove local copy
docker rmi YOUR_USERNAME/my-docker-app:1.0

# Pull from Docker Hub
docker pull YOUR_USERNAME/my-docker-app:1.0

# Run it
docker run --rm -p 8080:80 YOUR_USERNAME/my-docker-app:1.0
```

## Exercise 12.4 — Inspect Image on Docker Hub
```bash
# View image digest (unique hash)
docker inspect --format='{{index .RepoDigests 0}}' YOUR_USERNAME/my-docker-app:1.0

# View image info
docker image inspect YOUR_USERNAME/my-docker-app:1.0
```

## Tagging Strategy
```bash
# Semantic versioning
docker tag myapp:latest myuser/myapp:1.0.0
docker tag myapp:latest myuser/myapp:1.0
docker tag myapp:latest myuser/myapp:1
docker tag myapp:latest myuser/myapp:latest

# Git SHA tagging (CI/CD best practice)
GIT_SHA=$(git rev-parse --short HEAD)
docker tag myapp:latest myuser/myapp:$GIT_SHA
```

## Key Terms
| Term | Definition |
|------|-----------|
| Registry | Server that stores and distributes Docker images |
| Repository | Collection of related images (e.g., myapp with different tags) |
| Tag | Label identifying a specific image version |
| Push | Upload image to registry |
| Pull | Download image from registry |
| Digest | Immutable SHA256 identifier for an image |
