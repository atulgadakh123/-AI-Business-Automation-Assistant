
from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.autoflow.email_service import send_lead_notification
from jose import jwt, JWTError

from app.database.lead import (
    add_lead,
    get_all_leads,
    get_lead_by_id,
    update_lead,
    get_total_leads,
    delete_lead
)

from app.schema.leadschema import LeadCreate, LeadUpdate


lead = APIRouter(
    prefix="/leads",
    tags=["Lead Management"]
)

SECRET_KEY = "CHANGE_THIS_TO_A_LONG_RANDOM_SECRET_KEY"
ALGORITHM = "HS256"

security = HTTPBearer()


# Verify Admin Token
def get_current_admin(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        if payload.get("role") != "admin":
            raise HTTPException(
                status_code=403,
                detail="Admin access only"
            )

        return payload

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )


# Create Lead - Public
@lead.post("/create")
def create_lead(data: LeadCreate):
    lead_id = add_lead(
        data.full_name,
        data.email,
        data.phone,
        data.company_name,
        data.requirement
    )
    send_lead_notification(data)
    return {
        "message": "Lead created successfully",
        "lead_id": lead_id
    }


# Get All Leads - Admin Only
@lead.get("/")
def read_all_leads(
    admin: dict = Depends(get_current_admin)
):
    return get_all_leads()


# Get Total Leads - Admin Only
@lead.get("/count")
def total_lead(
    admin: dict = Depends(get_current_admin)
):
    return get_total_leads()


# Get Lead By ID - Admin Only
@lead.get("/{lead_id}")
def read_lead(
    lead_id: int,
    admin: dict = Depends(get_current_admin)
):
    result = get_lead_by_id(lead_id)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    return result


# Update Lead - Admin Only
@lead.put("/update/{lead_id}")
def edit_lead(
    lead_id: int,
    data: LeadUpdate,
    admin: dict = Depends(get_current_admin)
):
    updated = update_lead(
        lead_id,
        data.full_name,
        data.email,
        data.phone,
        data.company_name,
        data.requirement
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    return {"message": "Lead updated successfully"}


# Delete Lead - Admin Only
@lead.delete("/delete/{lead_id}")
def remove_lead(
    lead_id: int,
    admin: dict = Depends(get_current_admin)
):
    deleted = delete_lead(lead_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    return {"message": "Lead deleted successfully"}
