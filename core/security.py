from pwdlib import PasswordHash
from datetime import datetime,timedelta,timezone
import jwt
from fastapi.security import OAuth2PasswordBearer

from config import settings


oauth2_scheme=OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)
# create access tokens

def create_access_token(user_id: str):
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.access_token_expire_minutes
    )

    payload = {
        "sub": user_id,
        "exp": expire
    }

    token = jwt.encode(
        payload,
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm
    )

    return token

password_hash=PasswordHash.recommended()

#generates a secure password during registration
def hash_password(password:str)-> str:
    return password_hash.hash(password)


# checks whether stored and login password matches

def verify_password(
    plain_password:str,
    hashed_password:str
) -> bool:
 return password_hash.verify(
    plain_password,
    hashed_password
)