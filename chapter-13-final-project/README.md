# Chapter 13 — Final Project: Containerize & Deploy a Website
Timestamp: 5:12:00 – 6:20:00

## Learning Objectives
- Containerize a complete static website with Nginx
- Write a production-ready Dockerfile
- Deploy to AWS EC2 using Docker
- Push to Docker Hub and pull on remote server

## Project Overview
We will containerize a multi-page website (HTML/CSS) using Nginx,
push it to Docker Hub, and deploy it on an AWS EC2 instance.

## Project Structure
```
chapter-13-final-project/
├── Dockerfile
├── docker-compose.yml
├── app/
│   ├── index.html
│   ├── style.css
│   └── nginx.conf
└── README.md
```

## Exercise 13.1 — Build the Website Image
```bash
cd chapter-13-final-project

# Build the image
docker build -t my-website .

# Test locally
docker run -d --name website-test -p 8080:80 my-website

# Visit http://localhost:8080
curl http://localhost:8080

# Stop test
docker stop website-test && docker rm website-test
```

## Exercise 13.2 — Run with Docker Compose
```bash
docker compose up -d
docker compose ps
curl http://localhost:80
docker compose logs -f
docker compose down
```

## Exercise 13.3 — Push to Docker Hub
```bash
# Tag the image
docker tag my-website YOUR_USERNAME/my-website:1.0
docker tag my-website YOUR_USERNAME/my-website:latest

# Login and push
docker login
docker push YOUR_USERNAME/my-website:1.0
docker push YOUR_USERNAME/my-website:latest

# Verify on hub.docker.com
```

## Exercise 13.4 — Deploy to AWS EC2
```bash
# SSH into your EC2 instance
ssh -i your-key.pem ubuntu@YOUR-EC2-IP

# Install Docker on EC2 (if not done — see Chapter 05)

# Pull your image
docker pull YOUR_USERNAME/my-website:latest

# Run on EC2
docker run -d --name website -p 80:80 \
  --restart unless-stopped \
  YOUR_USERNAME/my-website:latest

# Visit: http://YOUR-EC2-PUBLIC-IP
```

## Exercise 13.5 — Update and Redeploy
```bash
# 1. Edit app/index.html locally
# 2. Rebuild
docker build -t my-website .

# 3. Tag with new version
docker tag my-website YOUR_USERNAME/my-website:1.1
docker tag my-website YOUR_USERNAME/my-website:latest

# 4. Push
docker push YOUR_USERNAME/my-website:1.1
docker push YOUR_USERNAME/my-website:latest

# 5. On EC2: pull and restart
docker pull YOUR_USERNAME/my-website:latest
docker stop website && docker rm website
docker run -d --name website -p 80:80 \
  --restart unless-stopped \
  YOUR_USERNAME/my-website:latest
```

## Full Deployment Checklist
- [ ] Dockerfile written and tested locally
- [ ] Image builds without errors
- [ ] Container runs and serves correct content
- [ ] Image tagged with semantic version
- [ ] Image pushed to Docker Hub
- [ ] EC2 instance running and accessible
- [ ] Docker installed on EC2
- [ ] Image pulled on EC2
- [ ] Container running with --restart unless-stopped
- [ ] Security group allows port 80/443
- [ ] Website accessible via public IP

## Key Terms
| Term | Definition |
|------|-----------|
| Deployment | Making an application available in a target environment |
| Nginx | High-performance web server and reverse proxy |
| --restart unless-stopped | Auto-restart container unless manually stopped |
| Security Group | AWS firewall rules for EC2 instances |
| Public IP | Externally reachable IP address of EC2 instance |
