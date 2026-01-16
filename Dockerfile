FROM python:3.9-slim

WORKDIR /app

# Install system dependencies if needed (e.g. for postgres)
# RUN apt-get update && apt-get install -y gcc libpq-dev && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY server/ ./server/
COPY skills/ ./skills/
COPY workflows/ ./workflows/

# Cloud Run injects PORT environment variable
CMD ["sh", "-c", "uvicorn server.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
