from app.schemas.version import VersionResponse


def get_version() -> VersionResponse:
    return VersionResponse(
        service="factory-m1-test-app",
        version="0.1.0",
        environment="test",
    )
