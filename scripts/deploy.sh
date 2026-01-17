#!/bin/bash
set -e

# Configuration
PROJECT_ID="secondme-484104"
SERVICE_NAME="secondme-brain"
REGION="us-central1"
IMAGE_NAME="gcr.io/$PROJECT_ID/$SERVICE_NAME"

# Load DATABASE_URL from .env
if [ -f .env ]; then
  export $(cat .env | xargs)
else
  echo "Error: .env file not found. Please create it with DATABASE_URL."
  exit 1
fi

echo "🚀 Deploying to GCP Project: $PROJECT_ID"

# 1. Build and Submit Container
echo "📦 Building container..."
gcloud builds submit --quiet --tag $IMAGE_NAME . --project $PROJECT_ID

# 2. Deploy to Cloud Run
echo "☁️ Deploying to Cloud Run..."
gcloud run deploy $SERVICE_NAME \
  --quiet \
  --image $IMAGE_NAME \
  --platform managed \
  --region $REGION \
  --allow-unauthenticated \
  --set-env-vars DATABASE_URL="$DATABASE_URL",GEMINI_API_KEY="$GEMINI_API_KEY" \
  --project $PROJECT_ID

echo "✅ Deployment Complete!"
