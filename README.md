# Design Agent PNG

A simple design agent using Google ADK / Vertex AI that generates images, saves them locally and uploads to Google Cloud Storage (GCS).

## Features
- Generate PNG images from prompts using an Imagen model.
- Save locally and upload to a GCS bucket.
- Docker-ready.

## Setup

1. (Optional) Create & activate virtual env:
```bash
python -m venv .venv
source .venv/bin/activate
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Create a .env file (see .env.example) with:
```bash
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=global
GOOGLE_CLOUD_STORAGE_BUCKET=your-bucket-name
IMAGEN_MODEL_ID=imagen-3.0-generate-002
```
## Usage
Run directly:
```bash
python agent.py
```

Run with Docker:
```bash
docker build -t design-agent-png .
docker run --env-file .env design-agent-png
```







