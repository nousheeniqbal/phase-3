import pytest
from unittest.mock import Mock, MagicMock
from sqlmodel import Session
from src.services.tools import TaskManagementTools
from src.models.user import User
from src.models.task import Task


def test_add_task():
    """Test the add_task function."""
    # Mock session and user
    mock_session = Mock(spec=Session)
    mock_user = Mock(spec=User)
    mock_user.id = 1
    
    # Create tools instance
    tools = TaskManagementTools(mock_session, mock_user)
    
    # Mock the task creation process
    mock_task = Mock(spec=Task)
    mock_task.id = 1
    mock_task.title = "Test Task"
    mock_task.description = "Test Description"
    mock_task.is_completed = False
    
    # Mock session behavior
    mock_session.add = Mock()
    mock_session.commit = Mock()
    mock_session.refresh = Mock(return_value=mock_task)
    
    # Replace the from_orm method to return our mock task
    original_from_orm = Task.from_orm
    Task.from_orm = Mock(return_value=mock_task)
    
    try:
        # Call the function
        result = tools.add_task("Test Task", "Test Description")
        
        # Assertions
        assert result["success"] is True
        assert result["task_id"] == 1
        assert result["title"] == "Test Task"
        assert result["message"] == "Task 'Test Task' has been added successfully."
        
        # Verify session methods were called
        mock_session.add.assert_called_once()
        mock_session.commit.assert_called_once()
        mock_session.refresh.assert_called_once_with(mock_task)
    finally:
        # Restore original from_orm method
        Task.from_orm = original_from_orm


def test_get_current_user():
    """Test the get_current_user function."""
    # Mock session and user
    mock_session = Mock(spec=Session)
    mock_user = Mock(spec=User)
    mock_user.id = 1
    mock_user.email = "test@example.com"
    
    # Create tools instance
    tools = TaskManagementTools(mock_session, mock_user)
    
    # Call the function
    result = tools.get_current_user()
    
    # Assertions
    assert result["success"] is True
    assert result["user_id"] == 1
    assert result["email"] == "test@example.com"
    assert result["message"] == "You are logged in as test@example.com."


def test_list_tasks():
    """Test the list_tasks function."""
    # Mock session and user
    mock_session = Mock(spec=Session)
    mock_user = Mock(spec=User)
    mock_user.id = 1
    
    # Create mock tasks
    mock_task1 = Mock(spec=Task)
    mock_task1.id = 1
    mock_task1.title = "Task 1"
    mock_task1.description = "Description 1"
    mock_task1.is_completed = False
    mock_task1.created_at = "2023-01-01T00:00:00"
    mock_task1.updated_at = "2023-01-01T00:00:00"
    
    mock_task2 = Mock(spec=Task)
    mock_task2.id = 2
    mock_task2.title = "Task 2"
    mock_task2.description = "Description 2"
    mock_task2.is_completed = True
    mock_task2.created_at = "2023-01-01T00:00:00"
    mock_task2.updated_at = "2023-01-01T00:00:00"
    
    # Mock the query
    mock_query = Mock()
    mock_query.filter.return_value = mock_query
    mock_query.order_by.return_value = mock_query
    mock_query.all.return_value = [mock_task1, mock_task2]
    
    mock_session.query.return_value = mock_query
    
    # Create tools instance
    tools = TaskManagementTools(mock_session, mock_user)
    
    # Call the function
    result = tools.list_tasks()
    
    # Assertions
    assert result["success"] is True
    assert result["count"] == 2
    assert len(result["tasks"]) == 2
    assert result["message"] == "You have 2 tasks."


def test_delete_task():
    """Test the delete_task function."""
    # Mock session and user
    mock_session = Mock(spec=Session)
    mock_user = Mock(spec=User)
    mock_user.id = 1
    
    # Create mock task that belongs to the user
    mock_task = Mock(spec=Task)
    mock_task.id = 1
    mock_task.user_id = 1
    mock_task.title = "Test Task"
    
    # Mock session.get to return the task
    mock_session.get.return_value = mock_task
    
    # Create tools instance
    tools = TaskManagementTools(mock_session, mock_user)
    
    # Call the function
    result = tools.delete_task(1)
    
    # Assertions
    assert result["success"] is True
    assert result["task_id"] == 1
    assert result["message"] == "Task has been deleted successfully."
    
    # Verify session methods were called
    mock_session.delete.assert_called_once_with(mock_task)
    mock_session.commit.assert_called_once()


def test_delete_task_unauthorized():
    """Test the delete_task function with unauthorized access."""
    # Mock session and user
    mock_session = Mock(spec=Session)
    mock_user = Mock(spec=User)
    mock_user.id = 1  # User ID is 1
    
    # Create mock task that belongs to a different user
    mock_task = Mock(spec=Task)
    mock_task.id = 1
    mock_task.user_id = 2  # Task belongs to user ID 2
    
    # Mock session.get to return the task
    mock_session.get.return_value = mock_task
    
    # Create tools instance
    tools = TaskManagementTools(mock_session, mock_user)
    
    # Call the function
    result = tools.delete_task(1)
    
    # Assertions
    assert result["success"] is False
    assert "unauthorized" in result["message"].lower()