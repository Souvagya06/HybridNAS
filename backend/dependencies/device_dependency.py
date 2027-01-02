from uuid import UUID
from fastapi import Header, HTTPException

from backend.database import supabase
from backend.services.device_service import hash_device_token


def get_current_device(
    device_id: UUID,
    x_device_token: str = Header(...)
):
    token_hash = hash_device_token(x_device_token)

    response = (
        supabase.table("devices")
        .select("id, user_id, device_name")
        .eq("id", str(device_id))
        .eq("device_token_hash", token_hash)
        .limit(1)
        .execute()
    )

    if not response.data:
        raise HTTPException(
            status_code=401,
            detail="Invalid device credentials"
        )

    device = response.data[0]
    device["device_token_hash"] = token_hash

    return device