import hmac

from fastapi import Header, HTTPException

from . import config


def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    """Защита изменяющих эндпоинтов. Сравнение за константное время."""
    if not x_api_key or not hmac.compare_digest(x_api_key.encode(), config.API_KEY.encode()):
        raise HTTPException(401, "invalid api key")
