import jwt

from uuid import UUID
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

from backend.database import supabase
from backend.services.auth_service import decode_access_token


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


def get_current_user(
    token: str = Depends(oauth2_scheme)
):

    credentials_exception = HTTPException(
        status_code=401,
        detail="Invalid or expired access token",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = decode_access_token(token)
        user_id = str(UUID(payload["sub"]))

    except (jwt.InvalidTokenError, ValueError, KeyError):
        raise credentials_exception

    response = (
        supabase.table("users")
        .select("id, name, email")
        .eq("id", user_id)
        .limit(1)
        .execute()
    )

    if not response.data:
        raise credentials_exception

    return response.data[0]