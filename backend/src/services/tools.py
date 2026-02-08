from typing import Dict, Any, List
from sqlmodel import Session
from ..models.task import Task, TaskCreate, TaskUpdate
from ..models.user import User
from ..models.message import Message
from ..models.conversation import Conversation
from datetime import datetime


class TaskManagementTools:
    """
    MCP-style tools for task operations that can be called by the AI assistant.
    """
    
    def __init__(self, session: Session, current_user: User):
        self.session = session
        self.current_user = current_user

    def add_task(self, title: str, description: str = None) -> Dict[str, Any]:
        """
        Add a new task for the current user.
        
        Args:
            title: Title of the task
            description: Optional description of the task
            
        Returns:
            Dictionary with task details
        """
        try:
            # Create the task
            task_data = TaskCreate(title=title, description=description)
            task = Task.from_orm(task_data)
            task.user_id = self.current_user.id  # Associate with current user
            
            self.session.add(task)
            self.session.commit()
            self.session.refresh(task)
            
            return {
                "success": True,
                "task_id": task.id,
                "title": task.title,
                "description": task.description,
                "message": f"Task '{task.title}' has been added successfully."
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to add task."
            }

    def list_tasks(self, completed: bool = None) -> Dict[str, Any]:
        """
        List tasks for the current user.
        
        Args:
            completed: Optional filter for completion status (None for all, True for completed, False for incomplete)
            
        Returns:
            Dictionary with list of tasks
        """
        try:
            query = self.session.query(Task).filter(Task.user_id == self.current_user.id)
            
            if completed is not None:
                query = query.filter(Task.is_completed == completed)
                
            tasks = query.order_by(Task.created_at.desc()).all()
            
            task_list = []
            for task in tasks:
                task_list.append({
                    "id": task.id,
                    "title": task.title,
                    "description": task.description,
                    "is_completed": task.is_completed,
                    "created_at": task.created_at.isoformat(),
                    "updated_at": task.updated_at.isoformat()
                })
            
            status_desc = ""
            if completed is not None:
                status_desc = " completed" if completed else " incomplete"
                
            return {
                "success": True,
                "count": len(task_list),
                "tasks": task_list,
                "message": f"You have {len(task_list)}{status_desc} tasks."
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to list tasks."
            }

    def update_task(self, task_id: int, title: str = None, description: str = None, is_completed: bool = None) -> Dict[str, Any]:
        """
        Update an existing task for the current user.
        
        Args:
            task_id: ID of the task to update
            title: New title (optional)
            description: New description (optional)
            is_completed: New completion status (optional)
            
        Returns:
            Dictionary with updated task details
        """
        try:
            # Get the task and ensure it belongs to the current user
            task = self.session.get(Task, task_id)
            if not task or task.user_id != self.current_user.id:
                return {
                    "success": False,
                    "error": "Task not found or unauthorized",
                    "message": "Task not found or you don't have permission to update it."
                }
            
            # Prepare update data
            update_data = {}
            if title is not None:
                update_data["title"] = title
            if description is not None:
                update_data["description"] = description
            if is_completed is not None:
                update_data["is_completed"] = is_completed
            
            # Update the task
            for key, value in update_data.items():
                setattr(task, key, value)
            task.updated_at = datetime.utcnow()
            
            self.session.add(task)
            self.session.commit()
            self.session.refresh(task)
            
            return {
                "success": True,
                "task_id": task.id,
                "title": task.title,
                "description": task.description,
                "is_completed": task.is_completed,
                "message": f"Task '{task.title}' has been updated successfully."
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to update task."
            }

    def complete_task(self, task_id: int, is_completed: bool = True) -> Dict[str, Any]:
        """
        Mark a task as complete/incomplete for the current user.
        
        Args:
            task_id: ID of the task to update
            is_completed: Whether the task is completed (default True)
            
        Returns:
            Dictionary with updated task details
        """
        try:
            # Get the task and ensure it belongs to the current user
            task = self.session.get(Task, task_id)
            if not task or task.user_id != self.current_user.id:
                return {
                    "success": False,
                    "error": "Task not found or unauthorized",
                    "message": "Task not found or you don't have permission to update it."
                }
            
            # Update completion status
            task.is_completed = is_completed
            task.updated_at = datetime.utcnow()
            
            self.session.add(task)
            self.session.commit()
            self.session.refresh(task)
            
            status_str = "completed" if is_completed else "marked as incomplete"
            return {
                "success": True,
                "task_id": task.id,
                "title": task.title,
                "message": f"Task '{task.title}' has been {status_str}."
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to update task completion status."
            }

    def delete_task(self, task_id: int) -> Dict[str, Any]:
        """
        Delete a task for the current user.
        
        Args:
            task_id: ID of the task to delete
            
        Returns:
            Dictionary with deletion confirmation
        """
        try:
            # Get the task and ensure it belongs to the current user
            task = self.session.get(Task, task_id)
            if not task or task.user_id != self.current_user.id:
                return {
                    "success": False,
                    "error": "Task not found or unauthorized",
                    "message": "Task not found or you don't have permission to delete it."
                }
            
            # Delete the task
            self.session.delete(task)
            self.session.commit()
            
            return {
                "success": True,
                "task_id": task_id,
                "message": f"Task has been deleted successfully."
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to delete task."
            }

    def get_current_user(self) -> Dict[str, Any]:
        """
        Get information about the current user.
        
        Returns:
            Dictionary with user details
        """
        try:
            return {
                "success": True,
                "user_id": self.current_user.id,
                "email": self.current_user.email,
                "message": f"You are logged in as {self.current_user.email}."
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to get user information."
            }


def get_available_tools(session: Session, current_user: User):
    """
    Get a dictionary of available tools that can be used by the AI assistant.
    
    Args:
        session: Database session
        current_user: Current authenticated user
        
    Returns:
        Dictionary mapping tool names to their functions
    """
    tools_instance = TaskManagementTools(session, current_user)
    
    return {
        "add_task": tools_instance.add_task,
        "list_tasks": tools_instance.list_tasks,
        "update_task": tools_instance.update_task,
        "complete_task": tools_instance.complete_task,
        "delete_task": tools_instance.delete_task,
        "get_current_user": tools_instance.get_current_user
    }