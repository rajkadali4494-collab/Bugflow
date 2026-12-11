# auth.py
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/auth", tags=["Authentication"])

class LoginSchema(BaseModel):
    email: str
    password: str

@router.post("/login-check")
def verify_login(credentials: LoginSchema):
    email = credentials.email.lower()
    
    # రోల్ డిటెక్షన్ లాజిక్
    if "manager" in email or "pm" in email:
        role = "Project Manager"
    elif "dev" in email:
        role = "Developer"
    elif "tester" in email or "test" in email:
        role = "Tester"
    else:
        role = "Admin"
        
    return {
        "status": "success",
        "email": email,
        "role": role
    }
