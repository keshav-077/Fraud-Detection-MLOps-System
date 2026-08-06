# Deployment Guide

## Streamlit Deployment (Recommended)

This application is built with **Streamlit** and is best deployed on Streamlit Cloud or similar platforms.

### Option 1: Streamlit Cloud (Recommended)
1. Create a GitHub repository and push this code
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Deploy with `app.py` as the entry point

### Option 2: Render
1. Create account at [render.com](https://render.com)
2. Create new Web Service
3. Connect your repository
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`

### Option 3: Heroku
1. Install Heroku CLI
2. Create `setup.sh` and `Procfile` (provided below)
3. Deploy using:
```bash
heroku create your-app-name
git push heroku main
```

## Vercel Deployment - NOT RECOMMENDED

**Important:** Vercel is designed for serverless functions and Next.js apps. Streamlit apps require a **persistent server** and **WebSocket connections**, which Vercel does not support well.

### Why Vercel Won't Work:
- Streamlit requires a long-running server process
- Vercel has 10-second function execution limits
- Streamlit uses WebSockets for real-time updates
- Model files and MLflow artifacts need persistent storage

### If you must use Vercel:
You would need to:
1. Convert the entire app to FastAPI-only (remove Streamlit)
2. Create a static frontend (React/Vue) separately
3. Use Vercel's blob storage for model artifacts
4. Significantly restructure the codebase

## FastAPI Deployment on Vercel

The FastAPI backend (`API/main.py`) can be deployed on Vercel with modifications:

1. Create `api/index.py`:
```python
from API.main import app

# Vercel serverless function handler
def handler(request):
    return app(request)
```

2. Update `vercel.json`:
```json
{
  "builds": [
    {
      "src": "api/index.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/api/(.*)",
      "dest": "api/index.py"
    }
  ]
}
```

However, note that:
- Model files need to be under 50MB (Vercel limit)
- MLflow tracking won't work properly
- Cold starts will be slow for ML models

## Recommended Production Setup

For a production MLOps system like this, consider:

1. **Frontend (Streamlit):** Streamlit Cloud or Render
2. **API (FastAPI):** AWS Lambda, Google Cloud Run, or Railway
3. **Model Storage:** S3, GCS, or Azure Blob Storage
4. **MLflow Tracking:** Self-hosted or Databricks
5. **Monitoring:** Keep Prometheus + Grafana on Kubernetes

## Required Files for Heroku Deployment

### setup.sh
```bash
mkdir -p ~/.streamlit/

echo "\
[general]\n\
email = \"your-email@example.com\"\n\
" > ~/.streamlit/credentials.toml

echo "\
[server]\n\
headless = true\n\
enableCORS=false\n\
port = $PORT\n\
" > ~/.streamlit/config.toml
```

### Procfile
```
web: sh setup.sh && streamlit run app.py
```
