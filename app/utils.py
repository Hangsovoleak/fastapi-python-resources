

from datetime import datetime, timedelta, timezone
from uuid import uuid4 # generate unique identifier for the token

import jwt

from app.config import security_settings


def generate_access_token(
    data: dict,
    expiry: timedelta = timedelta(days=7)
) -> str:
    return jwt.encode(
            payload= {
                **data,
                "jti": str(uuid4()),
                "exp": datetime.now(timezone.utc) + expiry,
            },
            key = security_settings.JWT_SECRET,
            algorithm=security_settings.JWT_ALGORITHM,
        )

def decode_access_token(token: str) -> dict | None:
    try:
        return jwt.decode(
            jwt=token,
            key = security_settings.JWT_SECRET,
            algorithms=[security_settings.JWT_ALGORITHM]
        )
    except jwt.PyJWKError:
        return None