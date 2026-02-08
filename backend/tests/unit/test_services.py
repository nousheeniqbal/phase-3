"""Unit tests for services."""
import pytest
from unittest.mock import Mock, MagicMock
from sqlmodel import Session
from src.models.user import User
from src.services.auth import AuthService


def test_auth_service_register_user():
    """Test user registration in auth service."""
    # Create mock session
    mock_session = Mock(spec=Session)

    # Setup the mock to return None when add, commit, refresh are called
    mock_session.add.return_value = None
    mock_session.commit.return_value = None
    mock_session.refresh.return_value = None

    # Mock exec method to return None (no existing user)
    mock_result = Mock()
    mock_result.first.return_value = None
    mock_session.exec.return_value = mock_result

    # Create auth service instance
    auth_service = AuthService(mock_session)

    # Create a user to register
    from src.models.user import UserCreate
    user_create = UserCreate(
        email="test@example.com",
        password="securepassword123"
    )

    # Call register_user method
    token_data, db_user = auth_service.register_user(user_create)

    # Assertions
    assert "access_token" in token_data
    assert token_data["token_type"] == "bearer"
    assert db_user.email == "test@example.com"


def test_auth_service_authenticate_user():
    """Test user authentication in auth service."""
    # Create mock session
    mock_session = Mock(spec=Session)

    # Create a mock user
    mock_user = User(
        id=1,
        email="test@example.com",
        hashed_password="$2b$12$LzlFL.nYWBUYY7jFB.jhEOxNIB1b.FyNP.JjJzL8KtaJ7lba3O72W",  # bcrypt hash for "securepassword123"
        is_active=True
    )

    # Setup mock exec to return the mock user
    mock_result = Mock()
    mock_result.first.return_value = mock_user
    mock_session.exec.return_value = mock_result

    # Mock get method
    mock_session.get.return_value = mock_user

    # Create auth service instance
    auth_service = AuthService(mock_session)

    # Call authenticate_user method
    token_data, authenticated_user = auth_service.authenticate_user("test@example.com", "securepassword123")

    # Assertions
    assert "access_token" in token_data
    assert token_data["token_type"] == "bearer"
    assert authenticated_user.email == "test@example.com"