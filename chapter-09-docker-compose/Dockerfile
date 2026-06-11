# Chapter 09 — Flask Application Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Copy requirements first (layer caching optimization)
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app/ .

EXPOSE 5000

CMD ["python", "app.py"]

# Build: docker build -t ch09-flask .
# Run:   docker compose up --build
