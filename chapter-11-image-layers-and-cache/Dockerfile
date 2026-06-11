# Chapter 11 — Image Layers & Cache Demo
# Demonstrates optimal layer ordering for cache efficiency

FROM python:3.11-slim

WORKDIR /app

# STEP 1: Copy only requirements (changes rarely)
# Cache hit on RUN pip install if requirements.txt unchanged
COPY requirements.txt .

# STEP 2: Install dependencies (cached when requirements unchanged)
RUN pip install --no-cache-dir -r requirements.txt

# STEP 3: Copy source code (changes often — put LAST)
COPY app.py .

EXPOSE 8000

CMD ["python", "app.py"]

# .dockerignore should contain:
# __pycache__/
# *.pyc
# .git
# .env
# venv/

# Build:  docker build -t ch11-demo .
# Layers: docker history ch11-demo
