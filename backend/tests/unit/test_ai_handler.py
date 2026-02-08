import pytest
from unittest.mock import Mock, patch
from src.services.ai_handler import AIHandler
from src.models.user import User


def test_ai_handler_initialization():
    """Test AIHandler initialization."""
    # Mock session and user
    mock_session = Mock()
    mock_user = Mock(spec=User)
    mock_user.id = 1
    mock_user.email = "test@example.com"
    
    # Mock the cohere client
    with patch('src.services.ai_handler.cohere.Client') as mock_cohere:
        # Create AIHandler instance
        ai_handler = AIHandler(mock_session, mock_user)
        
        # Assertions
        assert ai_handler.session == mock_session
        assert ai_handler.current_user == mock_user
        assert ai_handler.tools is not None
        assert callable(ai_handler.tools.get('get_current_user'))


def test_extract_task_info():
    """Test the extract_task_info helper method."""
    # Mock session and user
    mock_session = Mock()
    mock_user = Mock(spec=User)
    mock_user.id = 1
    mock_user.email = "test@example.com"
    
    # Mock the cohere client
    with patch('src.services.ai_handler.cohere.Client'):
        # Create AIHandler instance
        ai_handler = AIHandler(mock_session, mock_user)
        
        # Test adding a task
        result = ai_handler.extract_task_info("Add a task to buy groceries")
        assert result["intent"] == "add_task"
        assert "buy groceries" in result["title"].lower()
        
        # Test listing tasks
        result = ai_handler.extract_task_info("Show me my tasks")
        assert result["intent"] == "list_tasks"
        
        # Test listing completed tasks
        result = ai_handler.extract_task_info("Show me completed tasks")
        assert result["intent"] == "list_tasks"
        assert result["completed"] is True
        
        # Test unknown intent
        result = ai_handler.extract_task_info("This is an unknown request")
        assert result["intent"] == "unknown"