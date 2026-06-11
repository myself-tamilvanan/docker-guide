# Chapter 04 — Docker Architecture Explained
Timestamp: 0:42:07 – 0:53:07

## Learning Objectives
- Describe Docker's layered architecture
- Explain: dockerd, containerd, runc, and the Docker CLI
- Understand the client-server model

## Theory

Architecture layers (top to bottom):
  Docker CLI  -->  REST API  -->  dockerd  -->  containerd  -->  runc

- Docker CLI: User-facing command-line interface
- dockerd: Main Docker daemon; receives API calls
- containerd: Container lifecycle manager (image pull, start, stop)
- runc: Low-level OCI runtime using Linux namespaces and cgroups
- Docker Hub: Remote registry for images

## Exercise 4.1 — Inspect the Daemon
```bash
sudo systemctl status docker                       # Linux
docker version --format '{{.Server.APIVersion}}'
docker info
```

## Exercise 4.2 — Trace a docker run
```bash
# CLI -> dockerd -> containerd -> runc -> container created
docker run --rm alpine echo "Architecture demo"

ps aux | grep containerd   # Confirm containerd is running
```

## Key Terms
| Term | Definition |
|------|-----------|
| dockerd | Docker daemon process |
| containerd | Industry-standard container runtime |
| runc | OCI reference implementation |
| OCI | Open Container Initiative standards body |
