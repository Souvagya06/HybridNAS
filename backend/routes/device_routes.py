from uuid import UUID
from fastapi import APIRouter, Depends

from backend.models.device_models import (
    DeviceRegister,
    DeviceUpdate,
    DeviceHeartbeat
)

from backend.dependencies.auth_dependency import get_current_user
from backend.dependencies.device_dependency import get_current_device

from backend.services.device_service import (
    register_device,
    get_user_devices,
    get_device,
    update_device,
    delete_device,
    update_heartbeat
)

router = APIRouter(
    prefix="/devices",
    tags=["Device Management"]
)


@router.post("/register", status_code=201)
def register(
    device: DeviceRegister,
    user=Depends(get_current_user)
):
    return register_device(str(user["id"]), device)


@router.get("/")
def list_devices(user=Depends(get_current_user)):
    return get_user_devices(str(user["id"]))


@router.get("/{device_id}")
def retrieve(
    device_id: UUID,
    user=Depends(get_current_user)
):
    return get_device(str(user["id"]), str(device_id))


@router.patch("/{device_id}")
def update(
    device_id: UUID,
    device: DeviceUpdate,
    user=Depends(get_current_user)
):
    return update_device(
        str(user["id"]),
        str(device_id),
        device
    )


@router.delete("/{device_id}")
def remove(
    device_id: UUID,
    user=Depends(get_current_user)
):
    return delete_device(
        str(user["id"]),
        str(device_id)
    )


@router.post("/{device_id}/heartbeat")
def heartbeat(
    device_id: UUID,
    data: DeviceHeartbeat,
    device=Depends(get_current_device)
):
    return update_heartbeat(
        str(device_id),
        device["device_token_hash"],
        data
    )