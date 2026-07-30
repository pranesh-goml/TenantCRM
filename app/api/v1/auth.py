from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_db
from app.models.user_model import User
from app.schemas.auth_schema import RegisterRequest, LoginRequest, TokenResponse
from app.service.auth_service import register_user, authenticate_user
from app.utils.security import create_access_token, get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register")
async def register(user: RegisterRequest, db: AsyncSession = Depends(get_db)):
    try:
        await register_user(user, db)
        return {"message": "User registered successfully"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login", response_model=TokenResponse)
async def login(
    request: Request,
    credentials: Optional[LoginRequest] = None,
    db: AsyncSession = Depends(get_db),
):
    email = None
    password = None

    content_type = request.headers.get("content-type", "")
    if "application/json" in content_type:
        if credentials:
            email = credentials.email
            password = credentials.password
        else:
            try:
                body = await request.json()
                email = body.get("email") or body.get("username")
                password = body.get("password")
            except Exception:
                pass
    else:
        try:
            form = await request.form()
            email = form.get("email") or form.get("username")
            password = form.get("password")
        except Exception:
            pass

    if not email or not password:
        raise HTTPException(
            status_code=400,
            detail="Email and password are required"
        )

    db_user = await authenticate_user(email, password, db)

    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = await create_access_token(
        {
            "sub": db_user.email,
            "user_id": db_user.id,
            "role": db_user.role,
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


@router.get("/me")
async def me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role,
    }