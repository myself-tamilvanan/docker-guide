# Chapter 12 — Registry Push/Pull Demo Image
FROM nginx:alpine

LABEL maintainer="docker-guide"
LABEL version="1.0"
LABEL description="Chapter 12 Docker Registry demo"

# Remove default nginx content
RUN rm -rf /usr/share/nginx/html/*

# Copy our custom page
COPY index.html /usr/share/nginx/html/index.html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]

# Usage:
# 1. Build:  docker build -t my-docker-app .
# 2. Tag:    docker tag my-docker-app YOUR_USERNAME/my-docker-app:1.0
# 3. Login:  docker login
# 4. Push:   docker push YOUR_USERNAME/my-docker-app:1.0
# 5. Pull:   docker pull YOUR_USERNAME/my-docker-app:1.0
