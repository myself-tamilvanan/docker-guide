# Chapter 01 — Introduction to Containerization & Docker
Timestamp: 0:00:00 – 0:10:21

## Learning Objectives
- Understand what containerization is
- Know what Docker is and why it was created
- Identify the problems Docker solves

## Theory

### What is Containerization?
Containerization packages an application and ALL its dependencies into a
single portable unit called a container. Containers run identically on any
machine that has a container runtime installed.

### What is Docker?
Docker is the world's most popular containerization platform providing:
- A standard format (Docker Image) for packaging software
- A runtime (Docker Engine) to run containers
- A registry (Docker Hub) to share images
- A CLI and API to manage everything

### The Problem Docker Solves
"It works on my machine!"
Before Docker: manual dependency installs, version conflicts, inconsistent
environments across dev/staging/production. Docker eliminates all of this.

## Exercise 1.1 — Run Hello World
```bash
docker run hello-world
```
Expected: "Hello from Docker!" message confirming installation works.

## Exercise 1.2 — Explore Docker System Info
```bash
docker version
docker info
docker images
docker ps
docker ps -a
```

## Key Terms
| Term | Definition |
|------|-----------|
| Image | Read-only template used to create containers |
| Container | A running instance of an image |
| Docker Hub | Cloud-based registry at hub.docker.com |
| Docker Engine | The daemon that runs and manages containers |
| Dockerfile | Script of instructions to build a custom image |
