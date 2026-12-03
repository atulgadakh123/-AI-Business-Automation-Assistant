
from pydantic import BaseModel, EmailStr, Field
from typing import Literal

# Registration Schema
class RegisterSchema(BaseModel):
    full_name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=8)
    role: Literal["user", "admin"]


# Login Schema
class LoginSchema(BaseModel):
    email: EmailStr
    password: str
