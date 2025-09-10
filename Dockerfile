# Dockerfile (root)
FROM python:3.10-slim

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=8080 \
    WEB_CONCURRENCY=2 \
    THREADS=4

# xgboost needs libgomp1
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgomp1 build-essential \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# deps
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

# code + data + model
COPY app/ /app/app/
COPY data/ /app/data/
COPY models/ /app/models/
COPY wsgi.py /app/

EXPOSE 8080

# NOTE: wsgi.py is at repo root → module is "wsgi:server"
CMD exec gunicorn \
  --bind :${PORT} \
  --workers ${WEB_CONCURRENCY} \
  --threads ${THREADS} \
  --timeout 120 \
  wsgi:server
