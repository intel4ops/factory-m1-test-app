from fastapi import FastAPI

from app.routes.health import router as health_router
from app.routes.version import router as version_router

app = FastAPI(title="AI Factory M1 Test App", version="0.1.0")
app.include_router(health_router)
app.include_router(version_router)
