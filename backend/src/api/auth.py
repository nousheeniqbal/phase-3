from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from pydantic import BaseModel
from ..core.database import get_session
from ..core.security import get_current_user, get_password_hash, verify_password, create_access_token
from ..models.user import User
from ..services.auth import AuthService
from datetime import timedelta
from ..core.config import settings


router = APIRouter(prefix="/auth", tags=["Authentication"])


class UserLogin(BaseModel):
    email: str
    password: str


class UserRegister(BaseModel):
    email: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


@router.post("/register", response_model=Token)
def register(user_register: UserRegister, session: Session = Depends(get_session)):
    """
    Register a new user.

    Args:
        user_register: User registration data (email and password)
        session: Database session

    Returns:
        Access token
    """
    # Check if user already exists
    existing_user = session.query(User).filter(User.email == user_register.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Hash the password
    hashed_password = get_password_hash(user_register.password)

    # Create the user
    db_user = User(email=user_register.email, hashed_password=hashed_password)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    # Create access token
    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = create_access_token(
        data={"sub": str(db_user.id)}, expires_delta=access_token_expires
    )

    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/login", response_model=Token)
def login(user_login: UserLogin, session: Session = Depends(get_session)):
    """
    Authenticate user and return access token.

    Args:
        user_login: User login credentials (email and password)
        session: Database session

    Returns:
        Access token
    """
    # Find user by email
    user = session.query(User).filter(User.email == user_login.email).first()

    # Verify user exists and password is correct
    if not user or not verify_password(user_login.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )

    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/me")
def get_current_user_info(current_user: User = Depends(get_current_user)):
    """
    Get information about the currently authenticated user based on Better Auth JWT.

    Args:
        current_user: Currently authenticated user from Better Auth token

    Returns:
        User information
    """
    return {
        "id": current_user.id,
        "email": current_user.email,
        "is_active": current_user.is_active
    }