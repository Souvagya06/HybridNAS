from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from backend.models.auth_models import (
    UserRegister,
    UserLogin,
    UserResponse,
    TokenResponse
)

from backend.services.auth_service import (
    register_user,
    login_user
)

from backend.dependencies.auth_dependency import (
    get_current_user
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=201
)
def register(user: UserRegister):
    return register_user(user)


@router.post(
    "/login",
    response_model=TokenResponse
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends()
):
    user = UserLogin(
        email=form_data.username,
        password=form_data.password
    )

    return login_user(user)


@router.get(
    "/me",
    response_model=UserResponse
)
def get_profile(
    current_user: dict = Depends(get_current_user)
):
    return current_user