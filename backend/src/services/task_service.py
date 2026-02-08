from sqlmodel import Session, select, and_
from typing import List, Optional
from fastapi import HTTPException, status
from ..models.task import Task, TaskCreate, TaskUpdate, TaskPatch
from ..models.user import User


class TaskService:
    """Service for handling task operations with user isolation."""

    def __init__(self, session: Session, current_user: User):
        self.session = session
        self.current_user = current_user

    def create_task(self, task_create: TaskCreate) -> Task:
        """
        Create a new task for the current user.

        Args:
            task_create: Task creation data

        Returns:
            Created task object
        """
        db_task = Task(**task_create.model_dump())  # Use model_dump() instead of dict() for Pydantic v2
        db_task.user_id = self.current_user.id

        self.session.add(db_task)
        self.session.commit()
        self.session.refresh(db_task)

        return db_task

    def get_tasks(self, completed: Optional[bool] = None, limit: int = 50, offset: int = 0) -> List[Task]:
        """
        Get tasks for the current user.

        Args:
            completed: Filter by completion status (None = all, True = completed, False = incomplete)
            limit: Maximum number of results
            offset: Number of records to skip

        Returns:
            List of tasks
        """
        query = select(Task).where(Task.user_id == self.current_user.id)

        if completed is not None:
            query = query.where(Task.is_completed == completed)

        query = query.offset(offset).limit(limit)

        return self.session.exec(query).all()

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Get a specific task by ID for the current user.

        Args:
            task_id: Task ID

        Returns:
            Task object
        """
        task = self.session.get(Task, task_id)

        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        # Check if task belongs to current user
        if task.user_id != self.current_user.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        return task

    def update_task(self, task_id: int, task_update: TaskUpdate) -> Task:
        """
        Update a specific task for the current user.

        Args:
            task_id: Task ID to update
            task_update: Task update data

        Returns:
            Updated task object
        """
        task = self.get_task_by_id(task_id)

        # Update fields only if they are provided in the update
        for field, value in task_update.model_dump(exclude_unset=True).items():
            if value is not None:
                setattr(task, field, value)

        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)

        return task

    def patch_task_completion(self, task_id: int, task_patch: TaskPatch) -> Task:
        """
        Toggle completion status of a specific task for the current user.

        Args:
            task_id: Task ID to update
            task_patch: Task patch data (contains completion status)

        Returns:
            Updated task object
        """
        task = self.get_task_by_id(task_id)

        if task_patch.is_completed is not None:
            task.is_completed = task_patch.is_completed

        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)

        return task

    def delete_task(self, task_id: int) -> None:
        """
        Delete a specific task for the current user.

        Args:
            task_id: Task ID to delete
        """
        task = self.get_task_by_id(task_id)

        self.session.delete(task)
        self.session.commit()