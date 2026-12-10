import jwt

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError

from core.config import settings
from core.database import get_users_collection
from services import user_service
from schemas.roles import Role

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    collection=Depends(get_users_collection)
):
    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms=[settings.jwt_algorithm]
        )

        user_id = payload.get("sub")

        if not user_id:
            raise credentials_exception

    except InvalidTokenError:
        raise credentials_exception

    user = await user_service.get_user_by_id(
        collection, user_id
    )

    if not user:
        raise credentials_exception

    return user


def require_roles(*allowed_roles: Role):

    async def role_checker(
        current_user=Depends(get_current_user)
        ):

        if current_user["role"] not in [
            role.value for role in allowed_roles
        ]:
         raise HTTPException(
            status_code=403,
            detail="You do not have permission"
        )

        return current_user
    return role_checker

