
from datetime import datetime, timezone

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="AWS Secure Cloud Platform API",
    description="A cloud infrastructure monitoring API built with Python.",
    version="1.0.0",
)


class PlatformInfo(BaseModel):
    project: str
    environment: str
    cloud_provider: str
    status: str


@app.get("/")
def home():
    return {
        "message": "Welcome to AWS Secure Cloud Platform",
        "application": "Cloud Monitoring API",
        "version": "1.0.0",
        "documentation": "/docs",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/ready")
def readiness():
    return {
        "status": "ready",
        "message": "Application is ready to receive traffic",
    }


@app.get("/api/v1/platform", response_model=PlatformInfo)
def platform_info():
    return PlatformInfo(
        project="AWS Secure Cloud Platform",
        environment="development",
        cloud_provider="AWS",
        status="operational",
    )


@app.get("/api/v1/info")
def application_info():
    return {
        "application": "Cloud Monitoring API",
        "language": "Python",
        "framework": "FastAPI",
        "deployment_target": "AWS ECS Fargate",
        "database": "PostgreSQL (integration planned)",
    }
