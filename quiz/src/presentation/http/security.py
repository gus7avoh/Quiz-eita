import logging
import secrets
from os import getenv

from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader

logger = logging.getLogger(__name__)

admin_token_header = APIKeyHeader(
    name="X-Admin-Token",
    description="Token de administrador definido em ADMIN_TOKEN.",
    auto_error=False,
)


async def require_admin(token: str | None = Security(admin_token_header)) -> None:
    """Libera a rota somente para quem envia o token de administrador."""
    expected = getenv("ADMIN_TOKEN", "").strip()
    if not expected:
        logger.error("ADMIN_TOKEN não foi configurado; acesso negado")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Operação administrativa indisponível.",
        )

    if not token or not secrets.compare_digest(token.encode(), expected.encode()):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token de administrador inválido ou ausente.",
        )
