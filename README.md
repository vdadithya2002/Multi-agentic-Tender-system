# Multi-agentic Tender System

AI-powered multi-agent platform designed to help MSMEs discover, analyze and submit bids for government tenders.

This repository contains the full project including backend agents, API server, frontend interface and supporting data.

## Repository Structure

```
frontend/                     # React/Vite frontend
  tender-frontend/            # web UI project
    src/                      # React components & pages
    public/                   # static assets
    package.json, tsconfig, etc.

tender_agent/                 # Python backend and agents
  app/                        # core application code and tests
    agents/                   # individual multi-agent modules
    api/                      # FastAPI server routes and formatters
    data/                     # sample catalogs & reserved items
    utils/                    # helpers (GCS loader, PDF loader, etc.)
  requirements.txt            # Python dependencies
  README.md                   # brief project description (original)

local_storage/                # stores downloaded tenders and user data
output/                       # generated submission packages
```

## Getting Started

### Prerequisites
- Python 3.10+ (tested on Windows)
- Node.js 18+ / npm or yarn for frontend

### Backend Setup

```powershell
cd tender_agent
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in `tender_agent/` to store any API keys or configuration. **Do not commit this file**. Example:

```
OPENAI_API_KEY=your_key_here
GEMINI_API_KEY=your_key_here
```

Before pushing to GitHub, ensure you remove or reset any real API keys from this file.

#### Running the API

```powershell
uvicorn app.api.main:app --reload
```

The server exposes endpoints under `/tenders`, `/analyze`, `/submission`, etc.

### Frontend Setup

```bash
cd frontend/tender-frontend
npm install           # or yarn
npm run dev           # starts Vite dev server
```

Visit `http://localhost:5173` to view the dashboard.

### Testing

Backend unit tests can be run with:

```bash
cd tender_agent
pytest
```

### Packaging & Deployment

- The `output/submission_package` directory holds generated documents for fees, technical, and financial proposals.
- Adjust agent logic in `app/agents` as needed for new tender formats.

## Security & Secrets

- **Never commit API keys or credentials.** They belong in `.env` or a secret manager.
- The provided `.gitignore` excludes `venv/`, `.env`, and other build artifacts.

## Contributing

1. Create a feature branch.
2. Add tests for new logic.
3. Submit a pull request with clear description.

## License

This project is released under the MIT License.
