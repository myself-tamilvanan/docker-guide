# Chapter 03 — From Servers to VMs to Containers
Timestamp: 0:15:30 – 0:42:07

## Learning Objectives
- Explain the history: physical servers to VMs to containers
- Compare VMs vs containers
- Define a software process

## Theory

### Era 1: Physical Servers
One app per server. Expensive, wasteful, ~15% hardware utilization.

### Era 2: Virtual Machines
Multiple VMs on one host. Each has full OS kernel. Better utilization
but heavy (GBs overhead), slow to start (minutes).

### Era 3: Containers
Share host OS kernel. Lightweight (MBs), start in milliseconds.
Isolated via Linux namespaces and cgroups.

### Comparison
| Feature | Virtual Machine | Container |
|---------|----------------|-----------|
| OS overhead | Full OS per VM | Shared host kernel |
| Startup time | Minutes | Milliseconds |
| Image size | GBs | MBs |
| Isolation | Strong (hypervisor) | Good (namespaces) |
| Portability | Moderate | Excellent |

## Exercise 3.1 — Weight Comparison
```bash
docker pull alpine && docker images alpine        # ~7 MB
docker pull ubuntu:22.04 && docker images ubuntu  # ~77 MB vs 20GB VM
```

## Exercise 3.2 — Startup Speed
```bash
time docker run --rm alpine echo "Started"  # Milliseconds!
```

## Exercise 3.3 — Inspect Process
```bash
docker run -d --name mycontainer alpine sleep 300
docker exec mycontainer ps aux
docker stop mycontainer && docker rm mycontainer
```

## Key Terms
| Term | Definition |
|------|-----------|
| Hypervisor | Software managing VMs (VMware, KVM, VirtualBox) |
| Namespace | Linux kernel feature for process isolation |
| cgroup | Linux kernel feature for resource limiting |
| Alpine | Minimal ~5MB Linux distro for containers |
