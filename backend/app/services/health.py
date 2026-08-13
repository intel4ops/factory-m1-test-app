from app.schemas.health import HealthResponse


def get_health() -> HealthResponse:
    return HealthResponse(status="healthy", service="factory-m1-test-app")
