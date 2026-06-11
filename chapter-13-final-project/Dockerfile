# Chapter 13 — Production Website Dockerfile
# Multi-stage: build stage (if needed) + serve stage

FROM nginx:alpine

LABEL maintainer="docker-guide"
LABEL version="1.0"
LABEL description="Final project: containerized website"

# Remove default nginx page
RUN rm -rf /usr/share/nginx/html/*

# Copy custom nginx configuration
COPY app/nginx.conf /etc/nginx/conf.d/default.conf

# Copy website files
COPY app/index.html /usr/share/nginx/html/index.html
COPY app/style.css /usr/share/nginx/html/style.css

# Expose HTTP port
EXPOSE 80

# Start Nginx in foreground (required for Docker)
CMD ["nginx", "-g", "daemon off;"]

# Build:   docker build -t my-website .
# Run:     docker run -d -p 8080:80 --name website my-website
# Test:    curl http://localhost:8080
# Deploy:  docker push YOUR_USERNAME/my-website:1.0
