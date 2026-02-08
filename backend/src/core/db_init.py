from sqlmodel import SQLModel
from .database import engine
from ..models.user import User  # Import all models to register them with SQLModel
from ..models.task import Task


def create_db_and_tables():
    """Create database tables on startup."""
    SQLModel.metadata.create_all(engine)