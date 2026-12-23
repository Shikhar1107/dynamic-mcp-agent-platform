from fastapi import FastAPI

from dynamic_mcp_platform.api.routes.health import router as health_router
from dynamic_mcp_platform.core.config import get_settings


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""

    settings = get_settings()
    app = FastAPI(
        title=settings.name,
        debug=settings.debug,
        version="0.1.0",
    )
    app.include_router(health_router)
    return app


app = create_app()
