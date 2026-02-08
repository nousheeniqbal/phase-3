from datetime import datetime, timedelta
from typing import Optional
import jwt
from passlib.context import CryptContext
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlmodel import Session
from .config import settings
from ..models.user import User
from ..services.auth import AuthService
from .database import get_session


# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT authentication scheme
security = HTTPBearer()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Hash a password."""
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Create a JWT access token."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.access_token_expire_minutes)

    # JWT expects expiration as a timestamp (numeric)
    to_encode.update({"exp": expire.timestamp()})
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


def decode_better_auth_token(token: str) -> dict:
    """Decode and verify a Better Auth JWT token."""
    try:
        # Try to verify the token signature using BETTER_AUTH_SECRET first
        # If that fails, fall back to local SECRET_KEY
        secrets_to_try = []
        if settings.better_auth_secret:
            secrets_to_try.append(settings.better_auth_secret)
        secrets_to_try.append(settings.secret_key)  # Always try the local secret as fallback
        
        payload = None
        for secret in secrets_to_try:
            try:
                payload = jwt.decode(token, secret, algorithms=["HS256"])
                break  # If successful, break out of loop
            except jwt.InvalidSignatureError:
                continue  # Try the next secret
        
        if payload is None:
            # If none of the secrets worked, raise an exception
            raise jwt.InvalidSignatureError("Signature verification failed with all available secrets")
        
        # Additional validation checks
        if "exp" in payload:
            exp_timestamp = payload["exp"]
            # exp_timestamp is already a Unix timestamp (float)
            if exp_timestamp < datetime.utcnow().timestamp():
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Token has expired",
                    headers={"WWW-Authenticate": "Bearer"},
                )

        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except (jwt.JWTError, jwt.PyJWTError, jwt.InvalidSignatureError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )


async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), session: Session = Depends(get_session)) -> User:
    """Get the current user from the Better Auth JWT token."""
    token = credentials.credentials

    # Verify token using Better Auth method
    payload = decode_better_auth_token(token)

    # Extract user information from Better Auth token
    user_id: str = payload.get("sub")  # subject (usually user ID)
    user_email: str = payload.get("email", payload.get("user_email", "unknown@example.com"))  # email if available in token

    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Convert user_id to integer if it's a string representation of a number
    try:
        user_id_int = int(user_id)
    except (ValueError, TypeError):
        # If user_id is not numeric, we'll create a consistent identifier
        user_id_int = abs(hash(user_id)) % (10**8)  # Create a deterministic ID from the string

    # Ensure user exists in our application database
    auth_service = AuthService(session)
    user = auth_service.ensure_user_exists({"sub": user_id_int, "email": user_email})
    return user