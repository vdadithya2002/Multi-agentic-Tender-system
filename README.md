# Multi-agentic Tender System

AI-powered multi-agent platform that helps MSMEs discover relevant government tenders, analyze eligibility and risk, and prepare submission-ready document packs.

## What is in this repository

This repository contains the complete project:
- Python/FastAPI backend with tender-analysis agents
- React + Vite frontend dashboard
- Tender catalog and reserved-item datasets
- End-to-end orchestration logic for strategy, compliance, and submission packaging

## Architecture Overview

### Backend (`tender_agent/`)
- FastAPI server in `app/api/main.py`
- Multi-agent logic in `app/agents/`
- Pipeline orchestration in `app/orchestrator.py`
- Data files in `app/data/`
- Utilities (PDF loading, Gemini client, storage helpers) in `app/utils/`

### Frontend (`frontend/tender-frontend/`)
- React + TypeScript + Vite application
- Dashboard UI for profile input, tender listing, analysis, and submission flows
- API integration under `src/api/`

## Repository Structure

```text
.
|-- frontend/
|   `-- tender-frontend/
|-- tender_agent/
|   |-- app/
|   |   |-- agents/
|   |   |-- api/
|   |   |-- data/
|   |   `-- utils/
|   |-- requirements.txt
|   `-- README.md
|-- .gitignore
`-- README.md
```

## Prerequisites

- Python 3.10+
- Node.js 18+
- npm 9+

## Backend Setup and Run

```powershell
cd tender_agent
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Update `.env` with your own credentials.

Run API server:

```powershell
uvicorn app.api.main:app --reload --port 8000
```

API docs:
- Swagger UI: `http://127.0.0.1:8000/docs`
- Health: `http://127.0.0.1:8000/health`

## Frontend Setup and Run

```powershell
cd frontend\tender-frontend
npm install
npm run dev
```

Frontend runs by default at `http://localhost:5173`.

## Core API Endpoints

- `POST /msme/profile` Create/update MSME profile
- `GET /msme/profile` Get active MSME profile
- `GET /tenders/` List tenders from catalog
- `POST /tenders/{tender_id}/analyze` Analyze selected tender
- `POST /submission/` Run full submission pipeline
- `GET /health` Service health check

## Testing

Backend tests:

```powershell
cd tender_agent
pytest
```

## Security and Secrets

- Do not commit `.env`, API keys, tokens, or service-account credentials.
- Keep secrets in local environment variables or a secret manager.
- `.gitignore` is configured to ignore `.env` and `*.env` files.

## Development Notes

- `local_storage/` and `output/` are runtime artifacts and should not be committed.
- If you add new agents, wire them through `app/orchestrator.py` and relevant API routes.

## License

MIT (or your preferred license, if updated later).
