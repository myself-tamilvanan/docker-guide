# Chapter 10 — Writing Custom Dockerfiles
Timestamp: 3:40:00 – 4:36:56

## Learning Objectives
- Write a Dockerfile from scratch
- Understand all major Dockerfile instructions
- Apply CMD vs RUN vs ENTRYPOINT correctly
- Use EXPOSE and COPY correctly

## Dockerfile Instructions Reference
| Instruction | Purpose | Example |
|-------------|---------|---------|
| FROM | Base image | FROM node:20-alpine |
| WORKDIR | Set working directory | WORKDIR /app |
| COPY | Copy files into image | COPY . . |
| ADD | Like COPY + extract archives | ADD app.tar.gz /app |
| RUN | Execute command at build time | RUN npm install |
| CMD | Default run command (overridable) | CMD ["node","server.js"] |
| ENTRYPOINT | Fixed executable | ENTRYPOINT ["nginx","-g","daemon off;"] |
| EXPOSE | Document port (informational) | EXPOSE 3000 |
| ENV | Set environment variable | ENV NODE_ENV=production |
| ARG | Build-time variable | ARG VERSION=1.0 |
| LABEL | Add metadata | LABEL version="1.0" |
| USER | Run as non-root user | USER node |
| VOLUME | Declare mount point | VOLUME /data |
| HEALTHCHECK | Container health probe | HEALTHCHECK CMD curl -f http://localhost/ |

## RUN vs CMD vs ENTRYPOINT
- RUN: Executes during BUILD, creates a new layer
- CMD: Executes at RUNTIME, can be overridden by docker run args
- ENTRYPOINT: Executes at RUNTIME, NOT overridden by docker run args

## Exercise 10.1 — Build Basic Node.js Image
```bash
cd chapter-10-writing-dockerfiles
docker build -f Dockerfile.basic -t ch10-basic .
docker run --rm -p 3000:3000 ch10-basic
curl http://localhost:3000
```

## Exercise 10.2 — Build Optimized Image
```bash
docker build -f Dockerfile.optimized -t ch10-optimized .
docker images ch10-basic ch10-optimized   # Compare sizes!
docker run --rm -p 3000:3000 ch10-optimized
```

## Exercise 10.3 — CMD vs ENTRYPOINT Demo
```bash
# CMD can be overridden:
docker run --rm ch10-basic echo "overriding CMD"

# Build with ENTRYPOINT and try to override:
# docker run --rm ch10-entrypoint echo "tries to override"
# The ENTRYPOINT stays; "echo..." becomes an argument to it
```

## Key Terms
| Term | Definition |
|------|-----------|
| Layer | Each instruction creates an immutable filesystem layer |
| Build context | Directory sent to Docker daemon when building |
| .dockerignore | File listing paths to exclude from build context |
| Multi-stage build | Using multiple FROM statements to minimize final image size |
