from fastapi import APIRouter

from app.schemas.version import VersionResponse
from app.services.version import get_version

router = APIRouter()


@router.get("/version", response_model=VersionResponse)
def version() -> VersionResponse:
    return get_version()
