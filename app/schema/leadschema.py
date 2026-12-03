
from pydantic import BaseModel, EmailStr, Field
from typing import Optional


# Create Lead Schema
class LeadCreate(BaseModel):
    full_name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=15)
    company_name: Optional[str] = None
    requirement: Optional[str] = None


# Update Lead Schema
class LeadUpdate(BaseModel):
    full_name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=15)
    company_name: Optional[str] = None
    requirement: Optional[str] = None


# Lead Response Schema
class LeadResponse(BaseModel):
    id: int
    full_name: str
    email: str
    phone: str
    company_name: Optional[str] = None
    requirement: Optional[str] = None
    status: str
    created_at: str

    class Config:
        from_attributes = True
