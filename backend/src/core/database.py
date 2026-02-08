from sqlmodel import create_engine, Session
from .config import settings
import urllib.parse

def create_db_engine():
    """Create database engine with appropriate settings based on database type."""
    # Parse the database URL to determine the database type
    parsed_url = urllib.parse.urlparse(settings.database_url)
    is_sqlite = parsed_url.scheme.lower().startswith('sqlite')

    if is_sqlite:
        # SQLite doesn't support connection pooling, so use NullPool
        return create_engine(
            settings.database_url,
            echo=True if settings.environment == "development" else False,
        )
    else:
        # PostgreSQL supports connection pooling
        return create_engine(
            settings.database_url,
            echo=True if settings.environment == "development" else False,
            pool_size=settings.db_pool_size,
            max_overflow=settings.db_pool_max_overflow,
            pool_pre_ping=True,  # Verify connections before use
            pool_recycle=300,    # Recycle connections every 5 minutes
        )

# Create the database engine
engine = create_db_engine()


def get_session():
    """Dependency to get database session."""
    with Session(engine) as session:
        yield session