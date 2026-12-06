# Python CI/CD Demo (FastAPI + Docker + GitHub Actions)

## Run locally
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements-dev.txt
    pytest
    uvicorn app.main:app --reload      # http://localhost:8000/docs

## Run with Docker
    docker build -t python-cicd-demo .
    docker run -p 8000:8000 python-cicd-demo

## Pipeline (.github/workflows/ci-cd.yml)
1. test           - ruff + pytest on every push/PR
2. build-and-push - builds image, pushes to ghcr.io (main branch only)
3. deploy         - SSH to server, pulls and restarts container

## Secrets for the deploy job (Settings > Secrets and variables > Actions)
SERVER_HOST, SERVER_USER, SERVER_SSH_KEY, GHCR_PAT (PAT with read:packages)
