# Chapter 07 — Docker Networking
Timestamp: 2:08:38 – 2:38:00

## Learning Objectives
- Understand Docker networking modes
- Use bridge, host, and none networks
- Connect containers for inter-container communication

## Networking Modes
| Driver | Description | Use Case |
|--------|-------------|----------|
| bridge | Default isolated virtual network | Single-host apps |
| host | Container shares host network | High performance |
| none | No network access | Maximum isolation |
| overlay | Multi-host networking | Docker Swarm |
| macvlan | Container gets own MAC | Legacy LAN apps |

## Exercise 7.1 — Default Bridge Network
```bash
docker network ls
docker network inspect bridge

docker run -d --name c1 alpine sleep 300
docker run -d --name c2 alpine sleep 300

# Ping by IP works on default bridge
IP=$(docker inspect -f '{{.NetworkSettings.IPAddress}}' c1)
docker exec c2 ping -c 3 $IP

# Ping by NAME fails on default bridge
docker exec c2 ping -c 3 c1   # Will fail

docker stop c1 c2 && docker rm c1 c2
```

## Exercise 7.2 — Custom Bridge Network (DNS enabled)
```bash
docker network create my-network

docker run -d --name app1 --network my-network alpine sleep 300
docker run -d --name app2 --network my-network alpine sleep 300

# DNS by name WORKS on custom networks!
docker exec app2 ping -c 3 app1

docker stop app1 app2 && docker rm app1 app2
docker network rm my-network
```

## Exercise 7.3 — Port Mapping
```bash
docker run -d --name web -p 8080:80 nginx
docker port web
curl http://localhost:8080
docker stop web && docker rm web
```

## Exercise 7.4 — Compose Networking Lab
```bash
docker compose up -d
docker exec ch07-web ping -c 2 ch07-api    # Works (same network)
docker exec ch07-web ping -c 2 ch07-db     # Fails (different network)
docker compose down
```

## Key Terms
| Term | Definition |
|------|-----------|
| Bridge network | Default virtual network for containers on same host |
| Port mapping | -p hostPort:containerPort exposes container to host |
| Custom network | User-defined bridge with automatic DNS |
| Network driver | Plugin implementing network behavior |
