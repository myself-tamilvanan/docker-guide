# Chapter 05 — Setting Up Docker
Timestamp: 0:53:07 – 1:42:24

## Learning Objectives
- Install Docker on Ubuntu (AWS EC2 or local)
- Connect to EC2 via SSH / Session Manager
- Use Docker Desktop as a local alternative

## Installation Options
| Option | Best For | Cost |
|--------|----------|------|
| Docker on Ubuntu EC2 | Production-like DevOps practice | AWS Free Tier |
| Docker Desktop | macOS/Windows local dev | Free |
| Docker on local Ubuntu | Linux users | Free |

## Exercise 5.1 — Install Docker on Ubuntu
```bash
sudo apt-get update
sudo apt-get install -y ca-certificates curl gnupg lsb-release

sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | \
  sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg

echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] \
  https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io \
  docker-buildx-plugin docker-compose-plugin

sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker $USER
newgrp docker

docker --version
docker run hello-world
```

## Exercise 5.2 — Docker Desktop (macOS/Windows)
1. Visit https://www.docker.com/products/docker-desktop
2. Download and install for your OS
3. Verify: docker --version && docker compose version

## Exercise 5.3 — Connect to AWS EC2
```bash
chmod 400 your-key.pem
ssh -i your-key.pem ubuntu@<YOUR-EC2-PUBLIC-IP>
# Or: AWS Console -> EC2 -> Connect -> Session Manager
```

## Key Terms
| Term | Definition |
|------|-----------|
| EC2 | Amazon Elastic Compute Cloud |
| Free Tier | t2.micro free for 12 months on AWS |
| Session Manager | Browser-based terminal, no SSH key needed |
| docker group | Grants Docker access without sudo |
