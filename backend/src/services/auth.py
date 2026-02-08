from sqlmodel import Session, select
from fastapi import HTTPException, status
from ..models.user import User, UserCreate
from ..core.config import settings


class AuthService:
    """Authentication service for handling user records in our application database.

    Note: Authentication is handled by Better Auth. This service only manages
    user records in our application database for data association purposes.
    """

    def __init__(self, session: Session):
        self.session = session

    def get_or_create_user_from_token(self, user_id: int, email: str) -> User:
        """
        Get existing user or create a new one based on Better Auth token information.

        Args:
            user_id: User ID from Better Auth token
            email: User email from Better Auth token

        Returns:
            User object from our database
        """
        # First, try to find user by ID (assuming we store Better Auth user IDs)
        # Since Better Auth user IDs might be different format, we'll search by email
        existing_user = self.session.exec(
            select(User).where(User.email == email)
        ).first()

        if existing_user:
            return existing_user

        # Create new user if not exists
        db_user = User(
            email=email,
            # We don't have a password since authentication is handled by Better Auth
            # We'll create a placeholder or omit the password hash for Better Auth users
            hashed_password="",  # Empty for Better Auth users
            is_active=True
        )

        self.session.add(db_user)
        self.session.commit()
        self.session.refresh(db_user)

        return db_user

    def ensure_user_exists(self, user_data: dict) -> User:
        """
        Ensure a user record exists in our database based on Better Auth token data.

        Args:
            user_data: User data extracted from Better Auth token (id, email, etc.)

        Returns:
            User object from our database
        """
        user_id = user_data.get("sub")  # Usually the user ID in JWT
        email = user_data.get("email", "unknown@example.com")

        return self.get_or_create_user_from_token(int(user_id) if isinstance(user_id, str) and user_id.isdigit() else abs(hash(str(user_id))) % (10**8), email)