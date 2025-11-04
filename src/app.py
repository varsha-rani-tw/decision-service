import os
import logging
from fastapi import FastAPI
from src.container import Container
from src.router import decision_router

logger = logging.getLogger(__name__)


def create_app():

    container = Container()

    # Configure API client settings
    container.config.api.base_url.from_env("API_BASE_URL", default="http://localhost:8000")
    container.config.api.timeout.from_env("API_TIMEOUT", default=10.0)

    app = FastAPI(
        title="Decision Service API",
        description="Loan application decision service using Rule Engine Pattern",
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc"
    )

    app.container = container

    container.wire(modules=[decision_router])

    app.include_router(decision_router.router, prefix="/api")

    logger.info("Decision Service initialized successfully")

    return app


def get_app_info():
    return {
        "name": "Decision Service",
        "version": "0.1.0",
        "description": "A service for making decisions"
    }
