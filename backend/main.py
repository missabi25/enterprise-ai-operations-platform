"""main.py should only:

Create the FastAPI app
Load configuration
Register middleware
Register routes
Start the application

It should not contain business logic.

Think of it as the conductor of an orchestra—it coordinates components rather than implementing them."""

from fastapi import FastAPI

from app.api.v1.health import router as health_router
from app.core.config import settings
from app.db.init_db import init_db

init_db()

app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
)

app.include_router(
    health_router,
    prefix=settings.API_V1_PREFIX,
)