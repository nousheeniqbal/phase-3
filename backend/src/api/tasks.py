from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List, Optional
from ..core.database import get_session
from ..models.task import Task, TaskCreate, TaskRead, TaskUpdate, TaskPatch
from ..models.user import User
from ..services.task_service import TaskService
from ..core.security import get_current_user


router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.get("/", response_model=List[TaskRead])
def get_tasks(
    completed: Optional[bool] = None,
    limit: int = 50,
    offset: int = 0,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    """
    Get all tasks for the current user.

    Args:
        completed: Filter by completion status
        limit: Maximum number of results
        offset: Number of records to skip
        session: Database session
        current_user: Current authenticated user

    Returns:
        List of user's tasks
    """
    task_service = TaskService(session, current_user)
    tasks = task_service.get_tasks(completed=completed, limit=limit, offset=offset)
    return tasks


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(
    task_create: TaskCreate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new task for the current user.

    Args:
        task_create: Task creation data
        session: Database session
        current_user: Current authenticated user

    Returns:
        Created task
    """
    task_service = TaskService(session, current_user)
    task = task_service.create_task(task_create)
    return task


@router.get("/{task_id}", response_model=TaskRead)
def get_task(
    task_id: int,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    """
    Get a specific task by ID for the current user.

    Args:
        task_id: Task ID
        session: Database session
        current_user: Current authenticated user

    Returns:
        Task details
    """
    task_service = TaskService(session, current_user)
    task = task_service.get_task_by_id(task_id)
    return task


@router.put("/{task_id}", response_model=TaskRead)
def update_task(
    task_id: int,
    task_update: TaskUpdate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    """
    Update a specific task for the current user.

    Args:
        task_id: Task ID to update
        task_update: Task update data
        session: Database session
        current_user: Current authenticated user

    Returns:
        Updated task
    """
    task_service = TaskService(session, current_user)
    task = task_service.update_task(task_id, task_update)
    return task


@router.patch("/{task_id}/complete", response_model=TaskRead)
def patch_task_complete(
    task_id: int,
    task_patch: TaskPatch,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    """
    Toggle completion status of a task for the current user.

    Args:
        task_id: Task ID to update
        task_patch: Task patch data (completion status)
        session: Database session
        current_user: Current authenticated user

    Returns:
        Updated task
    """
    task_service = TaskService(session, current_user)
    task = task_service.patch_task_completion(task_id, task_patch)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    """
    Delete a specific task for the current user.

    Args:
        task_id: Task ID to delete
        session: Database session
        current_user: Current authenticated user
    """
    task_service = TaskService(session, current_user)
    task_service.delete_task(task_id)