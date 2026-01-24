# Stage 1: Build Frontend
FROM node:20-alpine as frontend_build
WORKDIR /frontend
COPY dashboard-v2/package.json dashboard-v2/package-lock.json ./
RUN npm ci
COPY dashboard-v2/ ./
# Build for production
RUN npm run build

# Stage 2: Backend Server
FROM python:3.11-slim

WORKDIR /app
ENV PYTHONPATH=/app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend code
COPY server/ ./server/
COPY 记忆系统/ ./记忆系统/

# Set Docker Env
ENV DOCKER_ENV=true

# Copy deployment assets (Global Skills/Workflows prepared by script)
# Note: They are copied into /app/skills and /app/workflows
COPY _deploy_assets/skills/ ./skills/
COPY _deploy_assets/workflows/ ./workflows/

# Copy local project skills/workflows if they exist (merging)
COPY skills/ ./skills/
COPY workflows/ ./workflows/

# Copy built frontend static files from Stage 1
COPY --from=frontend_build /frontend/dist ./static

# Cloud Run injects PORT environment variable
CMD ["sh", "-c", "uvicorn server.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
