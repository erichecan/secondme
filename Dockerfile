# Stage 1: Build Frontend
FROM node:20-alpine as frontend_build
WORKDIR /frontend
COPY dashboard-v2/package.json dashboard-v2/package-lock.json ./
RUN npm ci
COPY dashboard-v2/ ./
# Build for production
RUN npm run build

# Stage 2: Backend Server
FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend code
COPY server/ ./server/
COPY skills/ ./skills/
COPY workflows/ ./workflows/
COPY 记忆系统/ ./记忆系统/

# Copy built frontend static files from Stage 1
COPY --from=frontend_build /frontend/dist ./static

# Cloud Run injects PORT environment variable
CMD ["sh", "-c", "uvicorn server.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
