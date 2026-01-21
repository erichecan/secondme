#!/bin/bash
set -e

# Configuration
PROJECT_ID="secondme-484104"
SERVICE_NAME="vettlab-web"
REGION="us-central1"
IMAGE_NAME="gcr.io/$PROJECT_ID/$SERVICE_NAME"
ADSENSE_ID="ca-pub-9196470541090763"

echo "🚀 Deploying VettLab to GCP Project: $PROJECT_ID"

# 1. Build and Submit Container using Cloud Build
echo "📦 Building container..."
# Navigate to project dir to run build from there context
cd projects/vettlab

gcloud builds submit --quiet \
    --tag $IMAGE_NAME \
    --substitutions=_NEXT_PUBLIC_GOOGLE_ADSENSE_ID="$ADSENSE_ID" \
    --project $PROJECT_ID \
    .

# 2. Deploy to Cloud Run
echo "☁️ Deploying to Cloud Run..."
gcloud run deploy $SERVICE_NAME \
  --quiet \
  --image $IMAGE_NAME \
  --platform managed \
  --region $REGION \
  --allow-unauthenticated \
  --project $PROJECT_ID

echo "✅ Deployment Complete! Visit: https://vettlab-web-425164993883.us-central1.run.app (or your custom domain)"
