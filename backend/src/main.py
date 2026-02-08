from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from .api import auth_router, tasks_router, chat_router
from .core.config import settings
from .core.database import get_session, engine


from .core.db_init import create_db_and_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    create_db_and_tables()
    yield
    # Shutdown
    # Close database connections if needed
    # For SQLModel with asyncpg, we don't need to manually close the engine
    # The connection pooling will handle this appropriately


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="Todo API",
        description="Backend API for the Todo application",
        version="0.1.0",
        lifespan=lifespan
    )

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        # Expose headers for client access
        expose_headers=["Access-Control-Allow-Origin"]
    )

    # Include API routers
    app.include_router(auth_router)
    app.include_router(tasks_router)
    app.include_router(chat_router)

    @app.get("/")
    def read_root():
        """Root endpoint for health check."""
        return {"message": "Welcome to the Todo API"}

    @app.get("/health")
    def health_check():
        """Health check endpoint."""
        return {"status": "healthy", "version": "0.1.0"}

    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)