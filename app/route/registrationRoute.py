
from fastapi import APIRouter, HTTPException
from app.schema.registrationSchema import RegisterSchema, LoginSchema
from app.database.registration import register_user, get_user
from jose import jwt
from datetime import datetime, timedelta, timezone
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

router = APIRouter(prefix="/auth", tags=["Authentication"])

SECRET_KEY = "CHANGE_THIS_TO_A_LONG_RANDOM_SECRET_KEY"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 120

ph = PasswordHasher()


# Hash Password
def hash_password(password: str):
    return ph.hash(password)


# Verify Password
def verify_password(password: str, hashed_password: str):
    try:
        return ph.verify(hashed_password, password)
    except VerifyMismatchError:
        return False


# Create JWT Access Token
def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


# Registration
@router.post("/register")
def register(data: RegisterSchema):

    hashed_password = hash_password(data.password)

    result = register_user(
        data.full_name,
        data.email,
        hashed_password,
        data.role
    )

    if not result:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    return {"message": "Registration successful"}


# Login
@router.post("/login")
def login(data: LoginSchema):

    user = get_user(data.email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not verify_password(data.password, user["password"]):
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    access_token = create_access_token({
        "sub": str(user["id"]),
        "email": user["email"],
        "role": user["role"]
    })

    return {
        "message": "Login successful",
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user["id"],
            "full_name": user["full_name"],
            "email": user["email"],
            "role": user["role"]
        }
    }
