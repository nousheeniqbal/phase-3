import pytest
from sqlmodel import create_engine
from sqlmodel.pool import StaticPool
from fastapi.testclient import TestClient
from src.main import create_app
from src.database import get_session
from src.models import User, Task


@pytest.fixture(name="engine")
def fixture_engine():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    yield engine


@pytest.fixture(name="app")
def fixture_app(engine):
    from src.core.database import engine as global_engine
    # Temporarily replace the global engine for testing
    original_engine = global_engine
    import src.core.database
    src.core.database.engine = engine

    app = create_app()

    # Restore the original engine
    src.core.database.engine = original_engine

    yield app


@pytest.fixture(name="client")
def fixture_client(app):
    with TestClient(app) as client:
        yield client