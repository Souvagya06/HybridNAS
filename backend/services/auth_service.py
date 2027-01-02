import bcrypt
import jwt
from fastapi import HTTPException
from postgrest.exceptions import APIError
from backend.database import supabase
from backend.models.auth_models import UserRegister, UserLogin

from datetime import datetime, timedelta, timezone

from backend.config import (
    JWT_SECRET_KEY,
    JWT_ALGORITHM,
    ACCESS_TOKEN_EXPIRE_MINUTES
)


# Password hashing
def hash_password(password: str) -> str:
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


# Password verification
def verify_password(
    password: str,
    password_hash: str
) -> bool:

    if len(password.encode("utf-8")) > 72:
        return False

    return bcrypt.checkpw(
        password.encode("utf-8"),
        password_hash.encode("utf-8")
    )


# JWT generation
def create_access_token(user_id: str) -> str:

    now = datetime.now(timezone.utc)

    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": now + timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )
    }

    return jwt.encode(
        payload,
        JWT_SECRET_KEY,
        algorithm=JWT_ALGORITHM
    )


# JWT validation
def decode_access_token(token: str) -> dict:

    return jwt.decode(
        token,
        JWT_SECRET_KEY,
        algorithms=[JWT_ALGORITHM],
        options={
            "require": ["sub", "iat", "exp"]
        }
    )

# User Registration
def register_user(user: UserRegister):

    email = str(user.email).strip().lower()

    existing_user = (
        supabase.table("users")
        .select("id")
        .eq("email", email)
        .limit(1)
        .execute()
    )

    if existing_user.data:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    user_data = {
        "name": user.name.strip(),
        "email": email,
        "password_hash": hash_password(user.password)
    }

    try:
        response = (
            supabase.table("users")
            .insert(user_data)
            .execute()
        )
    except APIError as e:
        if e.code == "23505":
            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )
        raise

    if not response.data:
        raise HTTPException(
            status_code=500,
            detail="User registration failed"
        )

    created_user = response.data[0]

    return {
        "id": created_user["id"],
        "name": created_user["name"],
        "email": created_user["email"]
    }

# User Login
def login_user(user: UserLogin):

    email = str(user.email).strip().lower()

    response = (
        supabase.table("users")
        .select("id, password_hash")
        .eq("email", email)
        .limit(1)
        .execute()
    )

    if not response.data:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    db_user = response.data[0]

    if not verify_password(
        user.password,
        db_user["password_hash"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        db_user["id"]
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }