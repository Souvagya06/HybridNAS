import secrets
import hashlib

from datetime import datetime, timezone
from fastapi import HTTPException

from backend.database import supabase
from backend.models.device_models import (
    DeviceRegister,
    DeviceUpdate,
    DeviceHeartbeat
)


DEVICE_FIELDS = (
    "id, user_id, device_name, hdd_available, "
    "hdd_total_bytes, hdd_free_bytes, "
    "last_seen, created_at"
)


def generate_device_token() -> str:
    return secrets.token_urlsafe(32)


def hash_device_token(token: str) -> str:
    return hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()

def register_device(
    user_id: str,
    device: DeviceRegister
):
    device_token = generate_device_token()

    device_data = {
        "user_id": user_id,
        "device_name": device.device_name.strip(),
        "device_token_hash": hash_device_token(device_token),
        "hdd_available": False,
        "hdd_total_bytes": 0,
        "hdd_free_bytes": 0
    }

    response = (
        supabase.table("devices")
        .insert(device_data)
        .execute()
    )

    if not response.data:
        raise HTTPException(
            status_code=500,
            detail="Device registration failed"
        )

    registered_device = response.data[0]

    registered_device.pop("device_token_hash", None)

    registered_device["device_token"] = device_token

    return registered_device

def get_user_devices(user_id: str):

    response = (
        supabase.table("devices")
        .select(DEVICE_FIELDS)
        .eq("user_id", user_id)
        .order("created_at", desc=True)
        .execute()
    )

    return response.data

def get_device(
    user_id: str,
    device_id: str
):
    response = (
        supabase.table("devices")
        .select(DEVICE_FIELDS)
        .eq("id", device_id)
        .eq("user_id", user_id)
        .limit(1)
        .execute()
    )

    if not response.data:
        raise HTTPException(
            status_code=404,
            detail="Device not found"
        )

    return response.data[0]

def update_device(
    user_id: str,
    device_id: str,
    device: DeviceUpdate
):
    response = (
        supabase.table("devices")
        .update({
            "device_name": device.device_name.strip()
        })
        .eq("id", device_id)
        .eq("user_id", user_id)
        .execute()
    )

    if not response.data:
        raise HTTPException(
            status_code=404,
            detail="Device not found"
        )

    updated_device = response.data[0]
    updated_device.pop("device_token_hash", None)

    return updated_device

def delete_device(
    user_id: str,
    device_id: str
):
    response = (
        supabase.table("devices")
        .delete()
        .eq("id", device_id)
        .eq("user_id", user_id)
        .execute()
    )

    if not response.data:
        raise HTTPException(
            status_code=404,
            detail="Device not found"
        )

    return {
        "message": "Device deleted successfully"
    }

def update_heartbeat(
    device_id: str,
    device_token_hash: str,
    heartbeat: DeviceHeartbeat
):
    heartbeat_data = {
        "hdd_available": heartbeat.hdd_available,
        "hdd_total_bytes": heartbeat.hdd_total_bytes,
        "hdd_free_bytes": heartbeat.hdd_free_bytes,
        "last_seen": datetime.now(
            timezone.utc
        ).isoformat()
    }

    response = (
        supabase.table("devices")
        .update(heartbeat_data)
        .eq("id", device_id)
        .eq("device_token_hash", device_token_hash)
        .execute()
    )

    if not response.data:
        raise HTTPException(
            status_code=401,
            detail="Invalid device credentials"
        )

    updated_device = response.data[0]
    updated_device.pop("device_token_hash", None)

    return updated_device