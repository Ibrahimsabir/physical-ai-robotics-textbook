from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import BaseModel
from typing import Optional, Dict, Any
from ..services.auth_service import AuthService
from ..utils.database import get_db
from sqlalchemy.orm import Session
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

# Pydantic models for request/response
class RegisterRequest(BaseModel):
    email: str
    password: str
    name: str
    profile: Dict[str, Any]

class LoginRequest(BaseModel):
    email: str
    password: str

class AuthResponse(BaseModel):
    user_id: str
    email: str
    name: str
    access_token: str
    refresh_token: str

class LoginResponse(BaseModel):
    user_id: str
    email: str
    name: str
    access_token: str
    refresh_token: str

@router.post("/register", response_model=AuthResponse)
async def register(
    request: RegisterRequest,
    db: Session = Depends(get_db)
):
    """
    Register a new user and collect profile information
    """
    try:
        logger.info(f"Registering new user: {request.email}")

        service = AuthService(db)
        result = service.register_user(
            email=request.email,
            password=request.password,
            name=request.name,
            profile_data=request.profile
        )

        logger.info(f"Successfully registered user: {request.email}")
        return AuthResponse(**result)
    except ValueError as e:
        logger.warning(f"Registration failed for {request.email}: {e}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.error(f"Error registering user {request.email}: {e}", exc_info=True)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Registration failed")

@router.post("/login", response_model=LoginResponse)
async def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):
    """
    Authenticate user
    """
    try:
        logger.info(f"Login attempt for user: {request.email}")

        service = AuthService(db)
        user = service.authenticate_user(request.email, request.password)

        if not user:
            logger.warning(f"Failed login attempt for user: {request.email}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password"
            )

        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Inactive user"
            )

        # Create access token
        access_token = service.create_access_token(data={"sub": user.id, "email": user.email})
        refresh_token = "refresh_token_placeholder"  # In a real implementation, generate and store this properly

        result = {
            "user_id": user.id,
            "email": user.email,
            "name": user.name,
            "access_token": access_token,
            "refresh_token": refresh_token
        }

        logger.info(f"Successfully logged in user: {request.email}")
        return LoginResponse(**result)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error logging in user {request.email}: {e}", exc_info=True)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Login failed")