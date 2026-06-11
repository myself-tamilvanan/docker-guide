# Chapter 08 — Volume Demo: App that writes to a volume
FROM alpine:3.19

WORKDIR /app

RUN printf '#!/bin/sh\necho "Writing to /data/log.txt..."\nmkdir -p /data\necho "$(date): Container $(hostname) started" >> /data/log.txt\ncat /data/log.txt\n' > /app/write.sh && \
    chmod +x /app/write.sh

CMD ["/app/write.sh"]

# Usage:
# docker build -t ch08-writer .
# docker volume create ch08data
# docker run --rm -v ch08data:/data ch08-writer
# docker run --rm -v ch08data:/data ch08-writer   (appends another line)
