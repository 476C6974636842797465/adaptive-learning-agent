#!/usr/bin/env bash
set -euo pipefail

echo "🚢 Deploying adaptive-learning-agent to Cloud Run..."

PROJECT_ID="${GCP_PROJECT_ID:?Set GCP_PROJECT_ID}"
REGION="${GCP_REGION:-us-central1}"
IMAGE="gcr.io/$PROJECT_ID/adaptive-learning-agent"

echo "📦 Building Docker image..."
docker build -t "$IMAGE" ./backend

echo "📤 Pushing to GCR..."
docker push "$IMAGE"

echo "🌐 Deploying to Cloud Run..."
gcloud run deploy adaptive-learning-agent \
    --image "$IMAGE" \
    --region "$REGION" \
    --platform managed \
    --allow-unauthenticated \
    --set-env-vars "ENV=production"

echo "✅ Deployed successfully!"
gcloud run services describe adaptive-learning-agent --region "$REGION" --format='value(status.url)'
