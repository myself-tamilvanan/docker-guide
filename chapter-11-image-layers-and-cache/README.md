# Chapter 11 — Image Layers & Build Cache
Timestamp: 3:55:00 – 4:10:40

## Learning Objectives
- Understand how Docker image layers work
- Leverage build cache to speed up builds
- Minimize image size using best practices

## Theory

### How Layers Work
Every instruction in a Dockerfile creates a READ-ONLY layer.
Layers stack on top of each other. When you run a container,
Docker adds a thin WRITABLE layer on top.

```
Layer 5 (WRITABLE): Container runtime data
Layer 4: COPY app/ .
Layer 3: RUN npm install
Layer 2: COPY package.json .
Layer 1: FROM node:20-alpine   <- Base layer (pulled from registry)
```

### Build Cache Rules
- If a layer has NOT changed, Docker REUSES the cached version (fast!)
- If a layer CHANGES, all layers BELOW it are invalidated and rebuilt
- This is why you COPY package.json BEFORE copying source code

### Bad Order (slow):
```dockerfile
COPY . .            # Copying ALL files first
RUN npm install     # Cache ALWAYS busts if any file changes
```

### Good Order (fast):
```dockerfile
COPY package*.json ./   # Only copy package files
RUN npm install         # Cache only busts when deps change
COPY . .                # Copy source code last
```

## Exercise 11.1 — Observe Build Cache in Action
```bash
cd chapter-11-image-layers-and-cache

# First build — no cache
time docker build -t ch11-demo .

# Second build — all cached (very fast!)
time docker build -t ch11-demo .

# Modify app.py and rebuild — only changed layers rebuild
echo "# comment" >> app.py
time docker build -t ch11-demo .
```

## Exercise 11.2 — Inspect Image Layers
```bash
docker build -t ch11-demo .

# View layer history
docker history ch11-demo

# Detailed layer info
docker inspect ch11-demo | grep -A 50 "Layers"
```

## Exercise 11.3 — Multi-Stage Build (minimize size)
```bash
docker build -f Dockerfile.multistage -t ch11-multistage .
docker images ch11-demo ch11-multistage   # Compare sizes!
```

## Best Practices
1. Order FROM least-changing to most-changing instructions
2. Combine RUN commands with && to reduce layers
3. Use .dockerignore to exclude unnecessary files
4. Use alpine or slim base images
5. Use multi-stage builds to exclude build tools from final image
6. Clean up package manager caches in same RUN command

## Key Terms
| Term | Definition |
|------|-----------|
| Layer | Immutable filesystem snapshot from one Dockerfile instruction |
| Build cache | Reused layers from previous builds |
| Layer invalidation | When a layer changes, all subsequent layers rebuild |
| Multi-stage build | Multiple FROM stages; only final stage goes to image |
| .dockerignore | Excludes files from build context |
