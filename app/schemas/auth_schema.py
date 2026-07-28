from enum import Enum
from pydantic import BaseModel, EmailStr


class UserRole(str, Enum):
    ADMIN = "Admin"
    ORG_ADMIN = "Organization Admin"
    SALES_MANAGER = "Sales Manager"
    SALES_EXECUTIVE = "Sales Executive"
    CUSTOMER = "Customer"


class RegisterRequest(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: UserRole = UserRole.ORG_ADMIN


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"