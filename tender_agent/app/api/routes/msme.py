from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import List

# --------------------------------------------------
# In-memory storage (hackathon mode)
# --------------------------------------------------
MSME_PROFILE_STORE = {}

# --------------------------------------------------
# Router
# --------------------------------------------------
router = APIRouter(prefix="/msme", tags=["MSME Profile"])


# --------------------------------------------------
# Request Schema (what frontend sends)
# --------------------------------------------------
class MSMEProfileRequest(BaseModel):
    sector: str = Field(..., example="Civil Works")
    products: List[str] = Field(..., example=["Road Construction", "RMC"])
    local_content_percent: int = Field(..., ge=0, le=100, example=65)
    woman_owned: bool = False
    scst_owned: bool = False
    udyam_registered: bool = True


# --------------------------------------------------
# Response Schema (human-friendly)
# --------------------------------------------------
class MSMEProfileResponse(BaseModel):
    message: str
    profile: dict


# --------------------------------------------------
# Create / Update MSME Profile
# --------------------------------------------------
@router.post("/profile", response_model=MSMEProfileResponse)
def create_or_update_msme_profile(profile: MSMEProfileRequest):
    """
    Stores MSME profile in memory for the current session.
    This profile will be used by all agents.
    """

    # Convert to dict that agents expect
    msme_profile = {
        "sector": profile.sector,
        "products": profile.products,
        "local_content_percent": profile.local_content_percent,
        "woman_owned": profile.woman_owned,
        "scst_owned": profile.scst_owned,
        "udyam_registered": profile.udyam_registered,
        "documents": {}  # will be filled later
    }

    # Store globally (hackathon-safe)
    MSME_PROFILE_STORE["active"] = msme_profile

    return {
        "message": "MSME profile saved successfully",
        "profile": msme_profile
    }


# --------------------------------------------------
# Get Current MSME Profile
# --------------------------------------------------
@router.get("/profile", response_model=MSMEProfileResponse)
def get_msme_profile():
    """
    Returns the currently active MSME profile.
    """

    if "active" not in MSME_PROFILE_STORE:
        raise HTTPException(
            status_code=404,
            detail="No MSME profile found. Please create one first."
        )

    return {
        "message": "Active MSME profile retrieved",
        "profile": MSME_PROFILE_STORE["active"]
    }
