# Chapter 02 — Why Learn Docker?
Timestamp: 0:10:21 – 0:15:30

## Learning Objectives
- Articulate the business and technical case for Docker
- Explain Docker's 4 core benefits

## Theory

### Market Demand
Docker is required or preferred in: Backend Dev, DevOps, Cloud Engineer,
SRE, ML/AI Engineering roles. Used by Netflix, Spotify, Airbnb, Google.

### 4 Core Benefits

1. Reproducibility — Same image runs identically everywhere. No drift.
2. Dependency Management — All deps baked in. No version conflicts.
3. Portability — Runs on any OS, any cloud, any CI/CD pipeline.
4. Version Control — Images are tagged. Roll back environments like code.

## Exercise 2.1 — Demonstrate Portability
```bash
docker pull python:3.9-slim
docker run -it --rm python:3.9-slim python --version

docker pull python:3.11-slim
docker run -it --rm python:3.11-slim python --version
# Both versions coexist with zero conflict!
```

## Exercise 2.2 — Image Version Control
```bash
docker pull nginx:1.24
docker pull nginx:1.25
docker images nginx
```

## Key Terms
| Term | Definition |
|------|-----------|
| Reproducibility | Same environment every time, everywhere |
| Image tag | Label like v1.0, latest, 3.11-slim |
| Docker Hub | Public registry at hub.docker.com |
