
# Deploying to GCP (high-level)
1. Containerize the backend (use provided Dockerfile).
2. Push image to Google Container Registry or Artifact Registry.
3. Deploy to Cloud Run (recommended for serverless).
   - `gcloud run deploy potato-backend --image gcr.io/PROJECT_ID/IMAGE --platform managed --region REGION --allow-unauthenticated`
4. Host frontend on Firebase Hosting, Cloud Storage static site, or Vercel/Netlify.
