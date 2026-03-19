from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.logging import configure_logging, get_logger
from app.db.session import init_db

configure_logging()
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Auto runs on start up and shutdown"""
    logger.info("Starting Address Book API")
    init_db()
    yield
    logger.info("Shutting down Address Book API")


app = FastAPI(
    title="Address Book API",
    description="A REST API for managing addresses with proximity search.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(api_router)


@app.get("/health", tags=["Health"])
def health_check():
    """Check if the API is running."""
    return {"status": "ok"}