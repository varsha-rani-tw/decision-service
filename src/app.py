from fastapi import FastAPI
from src.container import Container
from src.router import decision_router


def create_app():

    container = Container()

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

    print(f"Decision Service initialized successfully")

    return app


def get_app_info():
    return {
        "name": "Decision Service",
        "version": "0.1.0",
        "description": "A service for making decisions"
    }
