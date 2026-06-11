# Chapter 06 — Basic Commands Demo Image
FROM ubuntu:22.04

LABEL maintainer="docker-guide"
LABEL chapter="06-basic-commands"

RUN apt-get update && \
    apt-get install -y curl && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

RUN printf '#!/bin/bash\necho "Container is running!"\necho "Hostname: $(hostname)"\necho "Date: $(date)"\n' > /app/info.sh && \
    chmod +x /app/info.sh

CMD ["/app/info.sh"]

# Usage:
# docker build -t ch06-demo .
# docker run --rm ch06-demo
