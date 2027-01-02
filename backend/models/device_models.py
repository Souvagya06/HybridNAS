from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field, model_validator


class DeviceRegister(BaseModel):
    device_name: str = Field(
        min_length=2,
        max_length=100
    )


class DeviceUpdate(BaseModel):
    device_name: str = Field(
        min_length=2,
        max_length=100
    )


class DeviceHeartbeat(BaseModel):
    hdd_available: bool

    hdd_total_bytes: int = Field(
        default=0,
        ge=0
    )

    hdd_free_bytes: int = Field(
        default=0,
        ge=0
    )

    @model_validator(mode="after")
    def validate_storage(self):
        if self.hdd_free_bytes > self.hdd_total_bytes:
            raise ValueError(
                "Free storage cannot exceed total storage"
            )

        if not self.hdd_available and (
            self.hdd_total_bytes or self.hdd_free_bytes
        ):
            raise ValueError(
                "Disconnected HDD must report zero capacity"
            )

        return self


class DeviceResponse(BaseModel):
    id: UUID
    user_id: UUID
    device_name: str
    hdd_available: bool
    hdd_total_bytes: int
    hdd_free_bytes: int
    last_seen: datetime | None = None
    created_at: datetime


class DeviceRegisterResponse(DeviceResponse):
    device_token: str