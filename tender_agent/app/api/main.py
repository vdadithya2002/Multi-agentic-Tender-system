from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import msme
from app.api.routes import tenders
from app.api.routes import analyze
from app.api.routes import submission





#app.include_router(msme.router)


# --------------------------------------------------
# App Initialization
# --------------------------------------------------
app = FastAPI(
    title="India Tender Brain",
    description="Agentic AI system to help MSMEs analyze and submit government tenders",
    version="0.1.0"
)

# --------------------------------------------------
# CORS (for frontend integration later)
# --------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],  # For hackathon/demo only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(msme.router)
app.include_router(tenders.router)
app.include_router(analyze.router)
app.include_router(submission.router)


# --------------------------------------------------
# Health Check
# --------------------------------------------------
@app.get("/health")
def health_check():
    """
    Health check endpoint for deployment verification.
    """
    return {
        "status": "OK",
        "service": "India Tender Brain",
        "message": "FastAPI backend is running successfully"
    }

# --------------------------------------------------
# Root Endpoint (Optional)
# --------------------------------------------------
@app.get("/")
def root():
    return {
        "message": "Welcome to India Tender Brain API",
        "docs": "/docs",
        "health": "/health"
    }
