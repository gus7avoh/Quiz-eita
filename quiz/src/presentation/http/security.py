import hashlib
import logging
import secrets
from os import getenv

from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader

logger = logging.getLogger(__name__)

admin_token_header = APIKeyHeader(
    name="X-Admin-Token",
    description="Hash SHA-256 (hexadecimal) do valor de ADMIN_TOKEN.",
    auto_error=False,
)


async def require_admin(
    token_hash: str | None = Security(admin_token_header),
) -> None:
    """Libera a rota somente para quem envia o hash do token de administrador."""
    admin_token = getenv("ADMIN_TOKEN", "").strip()
    if not admin_token:
        logger.error("ADMIN_TOKEN não foi configurado; acesso negado")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Operação administrativa indisponível.",
        )

    expected_hash = hashlib.sha256(admin_token.encode()).hexdigest()
    received_hash = (token_hash or "").strip().lower()
    if not secrets.compare_digest(received_hash.encode(), expected_hash.encode()):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token de administrador inválido ou ausente.",
        )
