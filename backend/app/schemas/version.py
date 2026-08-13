from typing import Literal

from pydantic import BaseModel


class VersionResponse(BaseModel):
    service: Literal["factory-m1-test-app"]
    version: Literal["0.1.0"]
    environment: Literal["test"]
